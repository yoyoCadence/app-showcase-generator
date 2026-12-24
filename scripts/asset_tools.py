#!/usr/bin/env python3
"""Deterministic image QA and packaging helpers for marketing campaigns.

Image commands require Pillow. This tool intentionally does not perform or
claim to replace creative composition, positioning, copywriting, or vision QA.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import sys
import tempfile
from pathlib import Path, PurePosixPath

VERSION = "1.0.0"
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".bmp", ".tif", ".tiff"}
CAMPAIGN_FILES = {
    "campaign.json": "campaign.json",
    "product-model.json": "metadata/product-model.json",
    "storyboard.json": "metadata/storyboard.json",
    "claims.json": "metadata/claims.json",
    "art-direction.json": "metadata/art-direction.json",
    "marketing-review.json": "metadata/marketing-review.json",
    "marketing-opportunities.json": "metadata/marketing-opportunities.json",
}
VISUAL_SIGNATURE_KEYS = (
    "dominant_mood", "composition_language", "color_character",
    "graphic_motif", "typography_character", "device_usage", "generation_style",
)
CAMPAIGN_KEYS = (
    "schema_version", "project_name", "project_version", "generated_at", "language", "platform",
    "asset_count", "art_direction", "visual_signature", "brand_basis",
    "render_modes", "capture_mode", "target_audience", "story_summary", "source_commit",
    "style_version", "variant", "assets", "qa_summary",
)


class ToolError(Exception):
    def __init__(self, message, code="tool_error", details=None):
        super().__init__(message)
        self.code, self.details = code, details or {}


class JsonParser(argparse.ArgumentParser):
    def error(self, message):
        print(json.dumps({"status": "error", "command": "parse", "error": {"code": "invalid_arguments", "message": message}}), file=sys.stderr)
        self.print_usage(sys.stderr)
        raise SystemExit(2)


def get_pillow():
    try:
        from PIL import Image, ImageColor, ImageDraw, ImageFont, ImageOps, ImageStat
    except ImportError as exc:
        raise ToolError(
            "Pillow is required for image commands. Install it with: python -m pip install 'Pillow>=9.2'",
            "missing_dependency", {"dependency": "Pillow>=9.2"},
        ) from exc
    return Image, ImageColor, ImageDraw, ImageFont, ImageOps, ImageStat


def problem(code, message, path=None, severity="error", **details):
    value = {"severity": severity, "code": code, "message": message}
    if path is not None:
        value["path"] = str(path)
    if details:
        value["details"] = details
    return value


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            json.dump(value, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        os.replace(temporary, path)
    except Exception:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise


def emit(value, report=None, stderr=False):
    if report:
        write_json(report, value)
    print(json.dumps(value, ensure_ascii=False, indent=2), file=sys.stderr if stderr else sys.stdout)


def parse_size(text):
    match = re.fullmatch(r"\s*(\d+)\s*[xX]\s*(\d+)\s*", text)
    if not match or int(match.group(1)) < 1 or int(match.group(2)) < 1:
        raise argparse.ArgumentTypeError("size must be positive WIDTHxHEIGHT")
    return int(match.group(1)), int(match.group(2))


def safe_relative(value):
    if not isinstance(value, str) or not value.strip() or "\x00" in value:
        return False
    normalized = value.replace("\\", "/")
    return not PurePosixPath(normalized).is_absolute() and ".." not in PurePosixPath(normalized).parts and not re.match(r"^[A-Za-z]:", normalized)


def load_json(path):
    with Path(path).open("r", encoding="utf-8-sig") as stream:
        return json.load(stream)


def find_images(inputs, recursive=True, excluded=()):
    result, missing = [], []
    excluded = {Path(item).resolve() for item in excluded if item}
    for raw in inputs:
        path = Path(raw).expanduser()
        if not path.exists():
            missing.append(str(path))
            continue
        candidates = [path] if path.is_file() else (path.rglob("*") if recursive else path.glob("*"))
        for item in candidates:
            if item.is_file() and item.suffix.lower() in IMAGE_SUFFIXES and item.resolve() not in excluded:
                result.append(item.resolve())
    return sorted(set(result), key=lambda item: item.as_posix().casefold()), sorted(set(missing))


def save_image(image, output, quality=92):
    Image, _, _, _, _, _ = get_pillow()
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    formats = {".png": "PNG", ".jpg": "JPEG", ".jpeg": "JPEG", ".webp": "WEBP"}
    image_format = formats.get(output.suffix.lower())
    if not image_format:
        raise ToolError("output must use .png, .jpg, .jpeg, or .webp", "unsupported_output_format")
    rendered = image
    if image_format == "JPEG" and rendered.mode not in ("RGB", "L"):
        flattened = Image.new("RGB", rendered.size, "white")
        flattened.paste(rendered.convert("RGB"), mask=rendered.getchannel("A") if "A" in rendered.getbands() else None)
        rendered = flattened
    fd, temporary = tempfile.mkstemp(prefix=output.name + ".", suffix=".tmp", dir=str(output.parent))
    os.close(fd)
    try:
        options = {"format": image_format}
        if image_format in ("JPEG", "WEBP"):
            options["quality"] = quality
        rendered.save(temporary, **options)
        os.replace(temporary, output)
    except Exception:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise


def inspect_image(path, blank_limit):
    Image, _, _, _, ImageOps, ImageStat = get_pillow()
    with Image.open(path) as probe:
        probe.verify()
    with Image.open(path) as opened:
        source_format, source_mode, frames = opened.format, opened.mode, int(getattr(opened, "n_frames", 1))
        opened.seek(0)
        image = ImageOps.exif_transpose(opened).convert("RGBA")
    alpha = image.getchannel("A")
    alpha_min, alpha_max = alpha.getextrema()
    sample = image.copy()
    sample.thumbnail((256, 256))
    neutral = Image.new("RGB", sample.size, (127, 127, 127))
    neutral.paste(sample.convert("RGB"), mask=sample.getchannel("A"))
    variation = max(ImageStat.Stat(neutral).stddev) if sample.size[0] and sample.size[1] else 0.0
    digest = hashlib.sha256()
    digest.update((f"{image.width}x{image.height}:RGBA:").encode("ascii"))
    digest.update(image.tobytes())
    return {
        "path": str(path), "format": source_format, "mode": source_mode,
        "width": image.width, "height": image.height, "frames": frames,
        "has_alpha_channel": "A" in source_mode or source_mode in ("P", "PA"),
        "alpha_used": alpha_min < 255, "alpha_extrema": [alpha_min, alpha_max],
        "blank": alpha_max == 0 or variation <= blank_limit,
        "blank_stddev": round(variation, 4), "pixel_sha256": digest.hexdigest(),
    }


def qa_command(args):
    images, missing = find_images(args.inputs, not args.no_recursive, (args.report, args.manifest))
    issues = [problem("missing_input", "input path does not exist", path) for path in missing]
    results, digests = [], {}
    accepted_sizes = set(args.expected_size or [])
    name_pattern = re.compile(args.filename_pattern) if args.filename_pattern else None
    for path in images:
        try:
            result = inspect_image(path, args.blank_stddev)
            results.append(result)
        except Exception as exc:
            issues.append(problem("corrupt_image", "image cannot be decoded and verified", path, detail=str(exc)))
            continue
        size = result["width"], result["height"]
        if size[0] < args.min_width or size[1] < args.min_height:
            issues.append(problem("dimensions_too_small", "image is below minimum dimensions", path, actual=list(size), minimum=[args.min_width, args.min_height]))
        if accepted_sizes and size not in accepted_sizes:
            issues.append(problem("unexpected_dimensions", "image dimensions do not match an accepted size", path, actual=list(size), accepted=[list(item) for item in sorted(accepted_sizes)]))
        if result["blank"]:
            issues.append(problem("blank_image", "image appears blank or nearly uniform", path, measured_stddev=result["blank_stddev"]))
        if args.alpha == "require" and not result["alpha_used"]:
            issues.append(problem("alpha_required", "image must contain at least one non-opaque pixel", path))
        if args.alpha == "forbid" and result["alpha_used"]:
            issues.append(problem("alpha_forbidden", "image contains transparent or translucent pixels", path))
        if name_pattern and not name_pattern.fullmatch(path.name):
            issues.append(problem("incorrect_filename", "filename does not match the required pattern", path, pattern=args.filename_pattern))
        digests.setdefault(result["pixel_sha256"], []).append(path)
    manifest = None
    if args.manifest:
        manifest, manifest_issues = validate_manifest(args.manifest, True, not args.allow_unlisted)
        issues.extend(manifest_issues)
    hero = (Path(args.manifest).parent / manifest["hero"]).resolve() if manifest and safe_relative(manifest.get("hero")) else None
    hero_assets = {
        (Path(args.manifest).parent / item["file"]).resolve()
        for item in (manifest.get("assets", []) if manifest else [])
        if isinstance(item, dict) and safe_relative(item.get("file")) and (item.get("role") == "hero" or item.get("order") == 1)
    }
    duplicates = []
    for digest, group in sorted(digests.items()):
        if len(group) < 2:
            continue
        duplicates.append({"pixel_sha256": digest, "files": [str(item) for item in group]})
        alias = hero in group and bool(hero_assets.intersection(group))
        severity = "warning" if args.allow_duplicates or alias else "error"
        issues.append(problem("manifest_hero_alias_duplicate" if alias else "duplicate_image", "images have identical decoded pixels", severity=severity, files=[str(item) for item in group]))
    if not images:
        issues.append(problem("no_images", "no supported images were found"))
    errors = sum(item["severity"] == "error" for item in issues)
    warnings = sum(item["severity"] == "warning" for item in issues)
    passed = errors == 0 and (not args.fail_on_warning or warnings == 0)
    return {
        "status": "ok" if passed else "failed", "command": "qa",
        "summary": {"images_found": len(images), "images_decoded": len(results), "errors": errors, "warnings": warnings, "passed": passed},
        "images": results, "duplicate_groups": duplicates, "issues": issues,
        "manual_checks_required": ["safe-area/crop intent", "text clipping/readability", "privacy", "product and visual accuracy"],
    }, 0 if passed else 1


def color(text):
    _, ImageColor, _, _, _, _ = get_pillow()
    if text.lower() == "transparent":
        return 0, 0, 0, 0
    try:
        return ImageColor.getcolor(text, "RGBA")
    except ValueError as exc:
        raise ToolError("invalid color: " + text, "invalid_color") from exc


def thumbnail_command(args):
    Image, _, _, _, ImageOps, _ = get_pillow()
    source = Path(args.input).resolve()
    if not source.is_file():
        raise ToolError("thumbnail input does not exist", "missing_input", {"path": str(source)})
    with Image.open(source) as opened:
        opened.seek(0)
        image = ImageOps.exif_transpose(opened).convert("RGBA")
    resample = getattr(getattr(Image, "Resampling", Image), "LANCZOS")
    if args.mode == "center-crop":
        output = ImageOps.fit(image, args.size, method=resample, centering=(0.5, 0.5))
    else:
        output = Image.new("RGBA", args.size, color(args.background))
        fitted = ImageOps.contain(image, args.size, method=resample)
        output.alpha_composite(fitted, ((args.size[0] - fitted.width) // 2, (args.size[1] - fitted.height) // 2))
    save_image(output, args.output, args.quality)
    return {
        "status": "ok", "command": "thumbnail", "input": str(source),
        "output": str(Path(args.output).resolve()), "size": list(args.size), "mode": args.mode,
        "creative_recomposition": False,
        "review_note": "This is a mechanical center-crop/fit derivative; it does not replace creative thumbnail recomposition.",
    }, 0


def contact_sheet_command(args):
    Image, _, ImageDraw, ImageFont, ImageOps, _ = get_pillow()
    output_path = Path(args.output).resolve()
    images, missing = find_images(args.inputs, not args.no_recursive, (output_path, args.report))
    if missing:
        raise ToolError("one or more input paths do not exist", "missing_input", {"paths": missing})
    if not images:
        raise ToolError("no supported images were found", "no_images")
    rows = int(math.ceil(len(images) / args.columns))
    output_size = args.columns * args.cell_size[0], rows * args.cell_size[1]
    if output_size[0] * output_size[1] > args.max_pixels:
        raise ToolError("contact sheet exceeds --max-pixels", "canvas_too_large", {"size": list(output_size)})
    canvas = Image.new("RGBA", output_size, color(args.background))
    draw, font = ImageDraw.Draw(canvas), ImageFont.load_default()
    label_height = 22 if args.labels else 0
    resample = getattr(getattr(Image, "Resampling", Image), "LANCZOS")
    for index, path in enumerate(images):
        with Image.open(path) as opened:
            opened.seek(0)
            item = ImageOps.exif_transpose(opened).convert("RGBA")
        available = max(1, args.cell_size[0] - 2 * args.padding), max(1, args.cell_size[1] - 2 * args.padding - label_height)
        fitted = ImageOps.contain(item, available, method=resample)
        left, top = (index % args.columns) * args.cell_size[0], (index // args.columns) * args.cell_size[1]
        canvas.alpha_composite(fitted, (left + (args.cell_size[0] - fitted.width) // 2, top + args.padding + (available[1] - fitted.height) // 2))
        if args.labels:
            label = path.name if len(path.name) <= 48 else path.name[:45] + "..."
            position = (left + args.padding, top + args.cell_size[1] - label_height + 3)
            try:
                draw.text(position, label, fill=args.label_color, font=font)
            except UnicodeEncodeError:
                # Pillow's built-in bitmap font only covers Latin-1; non-Latin file names would abort the whole sheet
                draw.text(position, label.encode("latin-1", "replace").decode("latin-1"), fill=args.label_color, font=font)
    save_image(canvas, output_path, args.quality)
    return {"status": "ok", "command": "contact-sheet", "output": str(output_path), "image_count": len(images), "columns": args.columns, "rows": rows, "size": list(output_size), "sources": [str(item) for item in images]}, 0


# Stable campaign contract and manifest helpers.
COMPLETE_METADATA = {
    "product_model": "metadata/product-model.json",
    "storyboard": "metadata/storyboard.json",
    "claims": "metadata/claims.json",
    "art_direction": "metadata/art-direction.json",
    "marketing_review": "metadata/marketing-review.json",
    "marketing_opportunities": "metadata/marketing-opportunities.json",
}
CAMPAIGN_KEYS = tuple(dict.fromkeys(CAMPAIGN_KEYS + ("capture_provenance",)))
CAPTURE_MODES = {"live", "existing", "mixed", "not_applicable", "unavailable"}
APPROVED_CLAIM_STATUSES = {"verified", "qualified"}


def _relative(value):
    return value.replace("\\", "/") if safe_relative(value) else None


def _record_id(value):
    return value.strip() if isinstance(value, str) and value.strip() else None


def _slug_id(filename, used):
    stem = Path(filename).stem.casefold()
    stem = re.sub(r"^\d+[-_]+", "", stem)
    stem = re.sub(r"[^a-z0-9]+", "-", stem).strip("-") or "asset"
    candidate, suffix = stem, 2
    while candidate in used:
        candidate = f"{stem}-{suffix}"
        suffix += 1
    used.add(candidate)
    return candidate


def _add_manifest_pointer(data, field, path, issues, references, required=False, expected=None):
    value = data.get(field)
    if value is None and not required:
        return
    relative = _relative(value)
    if relative is None:
        issues.append(problem("invalid_asset_path", field + " must be a safe relative path", path))
        return
    if expected is not None and relative != expected:
        issues.append(problem("noncanonical_contract_pointer", field + " must use the canonical complete-package path", path, actual=relative, expected=expected))
    references.add(relative)


def validate_manifest(path, check_files=True, strict_orphans=False, require_complete=False):
    path, issues, references = Path(path), [], set()
    if not path.is_file():
        return None, [problem("missing_manifest", "showcase manifest is missing", path)]
    try:
        data = load_json(path)
    except (OSError, json.JSONDecodeError) as exc:
        return None, [problem("invalid_json", "manifest is not valid JSON", path, detail=str(exc))]
    if not isinstance(data, dict):
        return data, [problem("invalid_manifest", "manifest root must be an object", path)]
    if not isinstance(data.get("schema_version"), int) or data.get("schema_version", 0) < 1:
        issues.append(problem("invalid_schema_version", "schema_version must be a positive integer", path))
    if not isinstance(data.get("project"), str) or not data.get("project", "").strip():
        issues.append(problem("missing_project", "project must be a non-empty string", path))
    signature = data.get("visual_signature")
    if not isinstance(signature, dict):
        issues.append(problem("missing_visual_signature", "visual_signature must be an object", path))
    else:
        missing = [key for key in VISUAL_SIGNATURE_KEYS if not isinstance(signature.get(key), str) or not signature[key].strip()]
        if missing:
            issues.append(problem("incomplete_visual_signature", "visual_signature is missing required non-empty fields", path, fields=missing))

    _add_manifest_pointer(data, "hero", path, issues, references, required=True)
    _add_manifest_pointer(data, "thumbnail", path, issues, references, required=True)
    _add_manifest_pointer(data, "contact_sheet", path, issues, references, required=require_complete)
    _add_manifest_pointer(data, "campaign", path, issues, references, required=require_complete, expected="campaign.json" if require_complete else None)

    metadata = data.get("metadata")
    if require_complete and not isinstance(metadata, dict):
        issues.append(problem("missing_metadata_index", "complete manifest metadata must be an object", path))
        metadata = {}
    if metadata is not None and not isinstance(metadata, dict):
        issues.append(problem("invalid_metadata_index", "manifest metadata must be an object", path))
        metadata = {}
    for key, expected in COMPLETE_METADATA.items():
        value = metadata.get(key) if isinstance(metadata, dict) else None
        if value is None and not require_complete:
            continue
        relative = _relative(value)
        if relative is None:
            issues.append(problem("missing_metadata_pointer" if value is None else "invalid_metadata_pointer", "metadata pointer must be a safe relative path", path, key=key))
            continue
        if require_complete and relative != expected:
            issues.append(problem("noncanonical_metadata_pointer", "complete metadata pointer must use the canonical path", path, key=key, actual=relative, expected=expected))
        references.add(relative)

    assets = data.get("assets")
    if not isinstance(assets, list) or not assets:
        issues.append(problem("invalid_assets", "assets must be a non-empty array", path))
        assets = []
    orders, files, asset_ids, variant_ids = set(), set(), set(), set()
    for index, entry in enumerate(assets):
        if not isinstance(entry, dict):
            issues.append(problem("invalid_asset_entry", "asset entry must be an object", path, index=index))
            continue
        asset_id = _record_id(entry.get("id"))
        if asset_id is None:
            issues.append(problem("missing_asset_id", "asset id must be a non-empty string", path, index=index))
        elif asset_id in asset_ids:
            issues.append(problem("duplicate_asset_id", "asset ids must be unique", path, asset_id=asset_id))
        else:
            asset_ids.add(asset_id)
        order, filename, role = entry.get("order"), entry.get("file"), entry.get("role")
        if not isinstance(order, int) or isinstance(order, bool) or order < 1:
            issues.append(problem("invalid_asset_order", "asset order must be a positive integer", path, index=index))
        elif order in orders:
            issues.append(problem("duplicate_asset_order", "asset orders must be unique", path, order=order))
        else:
            orders.add(order)
        relative = _relative(filename)
        if relative is None:
            issues.append(problem("invalid_asset_path", "asset file must be a safe relative path", path, index=index))
        else:
            if relative in files:
                issues.append(problem("duplicate_manifest_file", "asset files must be unique", path, file=relative))
            files.add(relative)
            references.add(relative)
        if not isinstance(role, str) or not role.strip():
            issues.append(problem("missing_asset_role", "asset role must be a non-empty string", path, index=index))
        for dimension in ("width", "height"):
            if dimension in entry and (not isinstance(entry[dimension], int) or isinstance(entry[dimension], bool) or entry[dimension] < 1):
                issues.append(problem("invalid_asset_dimension", dimension + " must be a positive integer when present", path, index=index))
        variants = entry.get("variants", [])
        if not isinstance(variants, list):
            issues.append(problem("invalid_variants", "asset variants must be an array", path, index=index))
            continue
        for variant_index, variant in enumerate(variants):
            if not isinstance(variant, dict):
                issues.append(problem("invalid_variant_entry", "variant entry must be an object", path, index=index, variant_index=variant_index))
                continue
            variant_id = _record_id(variant.get("variant_id"))
            if variant_id is None:
                issues.append(problem("missing_variant_id", "variant_id must be a non-empty string", path, index=index, variant_index=variant_index))
            elif variant_id in variant_ids:
                issues.append(problem("duplicate_variant_id", "variant IDs must be unique across the manifest", path, variant_id=variant_id))
            else:
                variant_ids.add(variant_id)
            variant_file = _relative(variant.get("file"))
            if variant_file is None:
                issues.append(problem("invalid_variant_path", "variant file must be a safe relative path", path, index=index, variant_index=variant_index))
            else:
                if variant_file in files:
                    issues.append(problem("duplicate_manifest_file", "asset and variant files must be unique", path, file=variant_file))
                files.add(variant_file)
                references.add(variant_file)
            source_asset_id = variant.get("source_asset_id")
            if source_asset_id is not None and asset_id is not None and source_asset_id != asset_id:
                issues.append(problem("variant_source_mismatch", "variant source_asset_id must match its parent asset", path, variant_id=variant_id, expected=asset_id))
            for dimension in ("width", "height"):
                if dimension in variant and (not isinstance(variant[dimension], int) or isinstance(variant[dimension], bool) or variant[dimension] < 1):
                    issues.append(problem("invalid_variant_dimension", dimension + " must be a positive integer when present", path, variant_id=variant_id))

    if check_files:
        for relative in sorted(references):
            if not (path.parent / relative).is_file():
                issues.append(problem("missing_manifest_file", "manifest references a missing file", path.parent / relative))
        if strict_orphans and path.parent.is_dir():
            actual = {
                item.relative_to(path.parent).as_posix()
                for item in path.parent.rglob("*")
                if item.is_file() and item.suffix.lower() in IMAGE_SUFFIXES
            }
            for orphan in sorted(actual - references):
                issues.append(problem("manifest_unlisted_file", "showcase image is not listed in manifest", path.parent / orphan))
    return data, issues


def manifest_command(args):
    directory = Path(args.showcase_dir).resolve()
    if not directory.is_dir():
        raise ToolError("showcase directory does not exist", "missing_showcase")
    output = Path(args.output).resolve() if args.output else directory / "manifest.json"
    existing = load_json(output) if output.is_file() else {}
    if not isinstance(existing, dict):
        raise ToolError("existing manifest root must be an object", "invalid_manifest")
    campaign = load_json(args.campaign) if args.campaign else {}
    if not isinstance(campaign, dict):
        raise ToolError("campaign JSON root must be an object", "invalid_campaign")
    project = args.project or existing.get("project") or campaign.get("project_name")
    if not isinstance(project, str) or not project.strip():
        raise ToolError("--project is required when not available from existing data", "missing_project")

    pattern = re.compile(args.asset_pattern, re.IGNORECASE)
    discovered = [item.resolve() for item in directory.iterdir() if item.is_file() and pattern.fullmatch(item.name)]
    for raw in args.asset:
        candidate = (directory / raw).resolve()
        try:
            candidate.relative_to(directory)
        except ValueError as exc:
            raise ToolError("manifest assets must be inside showcase directory", "external_asset") from exc
        if not candidate.is_file():
            raise ToolError("explicit manifest asset does not exist", "missing_manifest_asset", {"path": str(candidate)})
        discovered.append(candidate)
    discovered = sorted(set(discovered), key=lambda item: item.relative_to(directory).as_posix().casefold())

    previous_entries = existing.get("assets", [])
    if previous_entries is None:
        previous_entries = []
    if not isinstance(previous_entries, list):
        raise ToolError("existing manifest assets must be an array", "invalid_assets")
    entries, seen_files, used_ids, used_orders = [], set(), set(), set()
    # Explicit ids are reserved first so a generated id for an earlier entry never takes one a later entry already has.
    explicit_ids = {_record_id(item.get("id")) for item in previous_entries if isinstance(item, dict)} - {None}
    generated_ids = set()
    for index, original in enumerate(previous_entries):
        if not isinstance(original, dict):
            raise ToolError("existing manifest asset must be an object", "invalid_asset_entry", {"index": index})
        entry = dict(original)
        relative = _relative(entry.get("file"))
        if relative is None:
            raise ToolError("existing manifest asset has an unsafe file", "invalid_asset_path", {"index": index})
        if relative in seen_files:
            raise ToolError("existing manifest asset files must be unique", "duplicate_manifest_file", {"file": relative})
        entry["file"] = relative
        seen_files.add(relative)
        current_id = _record_id(entry.get("id"))
        if current_id is None:
            entry["id"] = _slug_id(relative, used_ids | explicit_ids)
            used_ids.add(entry["id"])
            generated_ids.add(entry["id"])
        elif current_id in used_ids - generated_ids:
            raise ToolError("existing manifest asset ids must be unique", "duplicate_asset_id", {"asset_id": current_id})
        else:
            used_ids.add(current_id)
        order = entry.get("order")
        if not isinstance(order, int) or isinstance(order, bool) or order < 1 or order in used_orders:
            raise ToolError("existing manifest asset orders must be unique positive integers", "invalid_asset_order", {"index": index})
        used_orders.add(order)
        entry.setdefault("role", "hero" if re.search(r"hero", Path(relative).stem, re.IGNORECASE) else "feature")
        entries.append(entry)

    campaign_ids = {}
    for record in campaign.get("assets", []) if isinstance(campaign.get("assets"), list) else []:
        if isinstance(record, dict) and _relative(record.get("file")) and _record_id(record.get("id")):
            campaign_ids[_relative(record["file"])] = _record_id(record["id"])
    next_order = max(used_orders, default=0) + 1
    for asset_path in discovered:
        relative = asset_path.relative_to(directory).as_posix()
        if relative in seen_files:
            continue
        suggested = campaign_ids.get(relative)
        if suggested and suggested not in used_ids:
            asset_id = suggested
            used_ids.add(asset_id)
        else:
            asset_id = _slug_id(relative, used_ids)
        while next_order in used_orders:
            next_order += 1
        entries.append({
            "id": asset_id,
            "order": next_order,
            "file": relative,
            "role": "hero" if re.search(r"hero", asset_path.stem, re.IGNORECASE) else "feature",
        })
        seen_files.add(relative)
        used_orders.add(next_order)
        next_order += 1
    if not entries:
        raise ToolError("no numbered, explicit, or preserved assets were found", "no_manifest_assets")

    data = dict(existing)
    if not isinstance(data.get("schema_version"), int) or isinstance(data.get("schema_version"), bool) or data.get("schema_version", 0) < 1:
        data["schema_version"] = 1
    data["project"] = project
    data["assets"] = entries
    if args.hero is not None:
        data["hero"] = args.hero
    else:
        data.setdefault("hero", "hero.png")
    if args.thumbnail is not None:
        data["thumbnail"] = args.thumbnail
    else:
        data.setdefault("thumbnail", "thumbnail.png")
    if "visual_signature" not in data:
        data["visual_signature"] = campaign.get("visual_signature", {})

    if args.campaign:
        campaign_path = Path(args.campaign).resolve()
        try:
            data["campaign"] = campaign_path.relative_to(directory).as_posix()
        except ValueError as exc:
            raise ToolError("campaign JSON must be inside showcase directory", "external_campaign") from exc
    elif "campaign" not in data and (directory / "campaign.json").is_file():
        data["campaign"] = "campaign.json"

    metadata = data.get("metadata", {})
    if not isinstance(metadata, dict):
        raise ToolError("existing manifest metadata must be an object", "invalid_metadata_index")
    metadata = dict(metadata)
    for key, relative in COMPLETE_METADATA.items():
        if key not in metadata and (directory / relative).is_file():
            metadata[key] = relative
    if metadata:
        data["metadata"] = metadata

    if args.contact_sheet is not None:
        data["contact_sheet"] = args.contact_sheet
    elif "contact_sheet" not in data and (directory / "contact-sheet.png").is_file():
        data["contact_sheet"] = "contact-sheet.png"

    if not args.dry_run:
        write_json(output, data)
        _, issues = validate_manifest(output, True, False)
    else:
        issues = []
    errors = sum(item["severity"] == "error" for item in issues)
    return {"status": "ok" if not errors else "failed", "command": "manifest", "output": str(output), "dry_run": args.dry_run, "manifest": data, "issues": issues}, 0 if not errors else 1


def _index_records(records, id_key, path, label, issues):
    indexed = {}
    if not isinstance(records, list) or not records:
        issues.append(problem("invalid_" + label + "_assets", label + " assets must be a non-empty array", path))
        return indexed
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            issues.append(problem("invalid_" + label + "_asset", label + " asset must be an object", path, index=index))
            continue
        record_id = _record_id(record.get(id_key))
        if record_id is None:
            issues.append(problem("missing_cross_file_asset_id", label + " asset id must be a non-empty string", path, index=index))
        elif record_id in indexed:
            issues.append(problem("duplicate_cross_file_asset_id", label + " asset ids must be unique", path, asset_id=record_id))
        else:
            indexed[record_id] = record
    return indexed


def _variant_index(records, field, path, label, issues):
    indexed = {}
    for record in records if isinstance(records, list) else []:
        if not isinstance(record, dict):
            continue
        parent_id = _record_id(record.get("id") or record.get("asset_id"))
        variants = record.get(field, [])
        if not isinstance(variants, list):
            issues.append(problem("invalid_cross_file_variants", label + " variants must be an array", path, asset_id=parent_id))
            continue
        for variant in variants:
            if not isinstance(variant, dict):
                issues.append(problem("invalid_cross_file_variant", label + " variant must be an object", path, asset_id=parent_id))
                continue
            variant_id = _record_id(variant.get("variant_id"))
            if variant_id is None:
                issues.append(problem("missing_cross_file_variant_id", label + " variant_id must be a non-empty string", path, asset_id=parent_id))
                continue
            if variant_id in indexed:
                issues.append(problem("duplicate_cross_file_variant_id", label + " variant IDs must be unique", path, variant_id=variant_id))
                continue
            variant_file = _relative(variant.get("file"))
            if variant_file is None:
                issues.append(problem("invalid_cross_file_variant_path", label + " variant file must be a safe relative path", path, variant_id=variant_id))
            indexed[variant_id] = {"parent_id": parent_id, "file": variant_file}
    return indexed


def contract_command(args):
    root, issues, documents = Path(args.root).resolve(), [], {}
    if not root.is_dir():
        raise ToolError("campaign root does not exist", "missing_campaign_root")
    if not safe_relative(args.showcase_dir):
        raise ToolError("--showcase-dir must be a safe relative path", "invalid_showcase_path")
    showcase_root = (root / args.showcase_dir).resolve()
    if not showcase_root.is_dir():
        raise ToolError("stable showcase directory does not exist", "missing_showcase", {"path": str(showcase_root)})
    for filename, relative in CAMPAIGN_FILES.items():
        artifact_path = showcase_root / relative
        if not artifact_path.is_file():
            issues.append(problem("missing_contract_file", "required campaign artifact is missing", artifact_path))
            continue
        try:
            document = load_json(artifact_path)
            if not isinstance(document, dict):
                issues.append(problem("invalid_artifact_root", "campaign artifact root must be an object", artifact_path))
            else:
                documents[filename] = document
                if not isinstance(document.get("schema_version"), int) or isinstance(document.get("schema_version"), bool) or document.get("schema_version", 0) < 1:
                    issues.append(problem("invalid_artifact_schema", "campaign artifact schema_version must be a positive integer", artifact_path))
        except (OSError, json.JSONDecodeError) as exc:
            issues.append(problem("invalid_json", "campaign artifact is not valid JSON", artifact_path, detail=str(exc)))

    campaign = documents.get("campaign.json")
    campaign_path = showcase_root / "campaign.json"
    if isinstance(campaign, dict):
        for key in CAMPAIGN_KEYS:
            if key not in campaign:
                issues.append(problem("missing_campaign_key", "campaign.json is missing a required key", campaign_path, key=key))
        if campaign.get("capture_mode") not in CAPTURE_MODES:
            issues.append(problem("invalid_capture_mode", "campaign capture_mode is not recognized", campaign_path, actual=campaign.get("capture_mode")))
        if isinstance(campaign.get("asset_count"), int) and isinstance(campaign.get("assets"), list) and campaign["asset_count"] != len(campaign["assets"]):
            issues.append(problem("asset_count_mismatch", "asset_count does not match assets length", campaign_path))
        qa_summary = campaign.get("qa_summary")
        if not isinstance(qa_summary, dict) or qa_summary.get("status") != "passed":
            issues.append(problem("campaign_qa_not_passed", "complete campaign qa_summary.status must be passed", campaign_path))

    manifest_path = showcase_root / "manifest.json"
    manifest, manifest_issues = validate_manifest(manifest_path, True, args.strict_manifest, require_complete=True)
    issues.extend(manifest_issues)
    storyboard = documents.get("storyboard.json")
    claims = documents.get("claims.json")

    if isinstance(campaign, dict) and isinstance(manifest, dict) and isinstance(storyboard, dict):
        campaign_assets = _index_records(campaign.get("assets"), "id", campaign_path, "campaign", issues)
        manifest_assets = _index_records(manifest.get("assets"), "id", manifest_path, "manifest", issues)
        storyboard_path = showcase_root / CAMPAIGN_FILES["storyboard.json"]
        storyboard_assets = _index_records(storyboard.get("assets"), "asset_id", storyboard_path, "storyboard", issues)
        expected_ids = set(campaign_assets)
        for label, records, record_path in (("manifest", manifest_assets, manifest_path), ("storyboard", storyboard_assets, storyboard_path)):
            if set(records) != expected_ids:
                issues.append(problem("cross_file_asset_id_mismatch", label + " asset IDs do not match campaign asset IDs", record_path, missing=sorted(expected_ids - set(records)), extra=sorted(set(records) - expected_ids)))
        for asset_id in sorted(expected_ids & set(manifest_assets)):
            campaign_record, manifest_record = campaign_assets[asset_id], manifest_assets[asset_id]
            if campaign_record.get("order") != manifest_record.get("order"):
                issues.append(problem("cross_file_asset_order_mismatch", "campaign and manifest order differ", manifest_path, asset_id=asset_id))
            if _relative(campaign_record.get("file")) != _relative(manifest_record.get("file")):
                issues.append(problem("cross_file_asset_path_mismatch", "campaign and manifest file differ", manifest_path, asset_id=asset_id))
        for asset_id in sorted(expected_ids & set(storyboard_assets)):
            if campaign_assets[asset_id].get("order") != storyboard_assets[asset_id].get("order"):
                issues.append(problem("cross_file_storyboard_order_mismatch", "campaign and storyboard order differ", storyboard_path, asset_id=asset_id))

        manifest_variants = _variant_index(manifest.get("assets"), "variants", manifest_path, "manifest", issues)
        campaign_variants = _variant_index(campaign.get("assets"), "platform_variants", campaign_path, "campaign", issues)
        if set(manifest_variants) != set(campaign_variants):
            issues.append(problem("cross_file_variant_id_mismatch", "manifest and campaign platform variant IDs differ", manifest_path, missing=sorted(set(campaign_variants) - set(manifest_variants)), extra=sorted(set(manifest_variants) - set(campaign_variants))))
        for variant_id in sorted(set(manifest_variants) & set(campaign_variants)):
            if manifest_variants[variant_id] != campaign_variants[variant_id]:
                issues.append(problem("cross_file_variant_mismatch", "manifest and campaign platform variant records differ", manifest_path, variant_id=variant_id))

        claim_map = {}
        claims_path = showcase_root / CAMPAIGN_FILES["claims.json"]
        if isinstance(claims, dict):
            claim_records = claims.get("claims")
            if not isinstance(claim_records, list):
                issues.append(problem("invalid_claims", "claims must be an array", claims_path))
                claim_records = []
            for index, claim in enumerate(claim_records):
                claim_id = _record_id(claim.get("claim_id")) if isinstance(claim, dict) else None
                if claim_id is None:
                    issues.append(problem("missing_claim_id", "claim_id must be a non-empty string", claims_path, index=index))
                elif claim_id in claim_map:
                    issues.append(problem("duplicate_claim_id", "claim IDs must be unique", claims_path, claim_id=claim_id))
                else:
                    claim_map[claim_id] = claim
            for asset_id, asset in campaign_assets.items():
                claim_ids = asset.get("claim_ids", [])
                if not isinstance(claim_ids, list):
                    issues.append(problem("invalid_asset_claim_ids", "asset claim_ids must be an array", campaign_path, asset_id=asset_id))
                    continue
                for claim_id in claim_ids:
                    claim = claim_map.get(claim_id)
                    if claim is None:
                        issues.append(problem("unresolved_claim_id", "asset claim ID is not defined", claims_path, asset_id=asset_id, claim_id=claim_id))
                        continue
                    status = claim.get("status")
                    if status not in APPROVED_CLAIM_STATUSES:
                        issues.append(problem("unapproved_claim_status", "final asset uses a claim that is not verified or qualified", claims_path, asset_id=asset_id, claim_id=claim_id, status=status))
                    if status == "qualified" and not claim.get("qualifiers"):
                        issues.append(problem("missing_claim_qualifier", "qualified claim must include its required qualifier", claims_path, claim_id=claim_id))
            for claim_id, claim in claim_map.items():
                used_by = claim.get("used_by_assets", [])
                if not isinstance(used_by, list):
                    issues.append(problem("invalid_claim_usage", "used_by_assets must be an array", claims_path, claim_id=claim_id))
                    continue
                for asset_id in used_by:
                    if asset_id not in campaign_assets:
                        issues.append(problem("unknown_claim_asset", "claim references an unknown asset", claims_path, claim_id=claim_id, asset_id=asset_id))
                    elif claim_id not in campaign_assets[asset_id].get("claim_ids", []):
                        issues.append(problem("claim_usage_mismatch", "claim used_by_assets disagrees with campaign claim_ids", claims_path, claim_id=claim_id, asset_id=asset_id))

        provenance = campaign.get("capture_provenance")
        sources = provenance.get("sources") if isinstance(provenance, dict) else None
        if not isinstance(provenance, dict) or not isinstance(sources, list):
            issues.append(problem("invalid_capture_provenance", "capture_provenance.sources must be an array", campaign_path))
            sources = []
        source_map = {}
        for index, source in enumerate(sources):
            source_id = _record_id(source.get("id")) if isinstance(source, dict) else None
            if source_id is None:
                issues.append(problem("missing_capture_source_id", "capture source id must be a non-empty string", campaign_path, index=index))
            elif source_id in source_map:
                issues.append(problem("duplicate_capture_source_id", "capture source IDs must be unique", campaign_path, source_id=source_id))
            else:
                source_map[source_id] = source
        if campaign.get("capture_mode") in {"live", "existing", "mixed"} and not source_map:
            issues.append(problem("missing_capture_sources", "selected capture_mode requires documented sources", campaign_path))
        for asset_id, asset in campaign_assets.items():
            source_ids = asset.get("capture_source_ids", [])
            if not isinstance(source_ids, list):
                issues.append(problem("invalid_capture_source_ids", "asset capture_source_ids must be an array", campaign_path, asset_id=asset_id))
                continue
            for source_id in source_ids:
                source = source_map.get(source_id)
                if source is None:
                    issues.append(problem("unresolved_capture_source_id", "asset capture source ID is not documented", campaign_path, asset_id=asset_id, source_id=source_id))
                elif source.get("privacy_status") != "passed":
                    issues.append(problem("capture_privacy_not_passed", "used capture source privacy_status must be passed", campaign_path, asset_id=asset_id, source_id=source_id))

    errors = sum(item["severity"] == "error" for item in issues)
    warnings = sum(item["severity"] == "warning" for item in issues)
    passed = errors == 0 and (not args.fail_on_warning or warnings == 0)
    return {
        "status": "ok" if passed else "failed", "command": "contract", "root": str(root),
        "showcase_root": str(showcase_root),
        "summary": {"errors": errors, "warnings": warnings, "passed": passed}, "issues": issues,
        "next_check": "Run qa on showcase images; contract validation does not decode pixels or replace product/vision review.",
    }, 0 if passed else 1


def report_option(parser):
    parser.add_argument("--report", help="also write the JSON report to this path")


def build_parser():
    parser = JsonParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--version", action="version", version="%(prog)s " + VERSION)
    commands = parser.add_subparsers(dest="command", required=True)
    qa = commands.add_parser("qa", help="check corruption, dimensions, blankness, duplicates, alpha, names, and manifest files")
    qa.add_argument("inputs", nargs="+")
    qa.add_argument("--manifest")
    qa.add_argument("--min-width", type=int, default=1)
    qa.add_argument("--min-height", type=int, default=1)
    qa.add_argument("--expected-size", type=parse_size, action="append")
    qa.add_argument("--alpha", choices=("allow", "require", "forbid"), default="allow")
    qa.add_argument("--blank-stddev", type=float, default=1.0)
    qa.add_argument("--filename-pattern")
    qa.add_argument("--no-recursive", action="store_true")
    qa.add_argument("--allow-duplicates", action="store_true")
    qa.add_argument("--allow-unlisted", action="store_true")
    qa.add_argument("--fail-on-warning", action="store_true")
    report_option(qa)
    qa.set_defaults(handler=qa_command)
    sheet = commands.add_parser("contact-sheet", help="build a deterministic overview grid")
    sheet.add_argument("inputs", nargs="+")
    sheet.add_argument("--output", required=True)
    sheet.add_argument("--columns", type=int, default=3)
    sheet.add_argument("--cell-size", type=parse_size, default=(480, 320))
    sheet.add_argument("--padding", type=int, default=16)
    sheet.add_argument("--background", default="#111318")
    sheet.add_argument("--labels", action=argparse.BooleanOptionalAction, default=True)
    sheet.add_argument("--label-color", default="white")
    sheet.add_argument("--no-recursive", action="store_true")
    sheet.add_argument("--max-pixels", type=int, default=100_000_000)
    sheet.add_argument("--quality", type=int, default=92)
    report_option(sheet)
    sheet.set_defaults(handler=contact_sheet_command)
    thumb = commands.add_parser("thumbnail", help="make a mechanical center-crop or fit derivative; creative recomposition remains separate")
    thumb.add_argument("input")
    thumb.add_argument("--output", required=True)
    thumb.add_argument("--size", type=parse_size, default=(1200, 900))
    thumb.add_argument("--mode", choices=("center-crop", "fit"), default="center-crop")
    thumb.add_argument("--background", default="#111318")
    thumb.add_argument("--quality", type=int, default=92)
    report_option(thumb)
    thumb.set_defaults(handler=thumbnail_command)
    manifest = commands.add_parser("manifest", help="create/update a simple showcase manifest while preserving metadata")
    manifest.add_argument("showcase_dir")
    manifest.add_argument("--project")
    manifest.add_argument("--output")
    manifest.add_argument("--campaign")
    manifest.add_argument("--hero", help="override hero path; otherwise preserve existing value or use hero.png")
    manifest.add_argument("--thumbnail", help="override thumbnail path; otherwise preserve existing value or use thumbnail.png")
    manifest.add_argument("--contact-sheet", help="override contact sheet path; otherwise preserve existing value or discover contact-sheet.png")
    manifest.add_argument("--asset-pattern", default=r"\d{2,}[-_].+\.(?:png|jpe?g|webp)")
    manifest.add_argument("--asset", action="append", default=[])
    manifest.add_argument("--dry-run", action="store_true")
    report_option(manifest)
    manifest.set_defaults(handler=manifest_command)
    contract = commands.add_parser("contract", help="validate campaign JSON and showcase artifact contracts")
    contract.add_argument("root")
    contract.add_argument("--showcase-dir", default="showcase")
    contract.add_argument("--strict-manifest", action="store_true")
    contract.add_argument("--fail-on-warning", action="store_true")
    report_option(contract)
    contract.set_defaults(handler=contract_command)
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if hasattr(args, "columns") and args.columns < 1:
        parser.error("--columns must be positive")
    if hasattr(args, "padding") and args.padding < 0:
        parser.error("--padding cannot be negative")
    try:
        report, code = args.handler(args)
        emit(report, args.report)
        return code
    except ToolError as exc:
        report = {"status": "error", "command": args.command, "error": {"code": exc.code, "message": str(exc), "details": exc.details}}
        try:
            emit(report, getattr(args, "report", None), True)
        except OSError:
            emit(report, None, True)
        return 1
    except (OSError, ValueError, json.JSONDecodeError, re.error) as exc:
        report = {"status": "error", "command": args.command, "error": {"code": "operation_failed", "message": str(exc)}}
        emit(report, None, True)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
