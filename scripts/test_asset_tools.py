#!/usr/bin/env python3
"""Self-contained tests for asset_tools.py (requires Pillow)."""

import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import asset_tools  # noqa: E402


class AssetToolsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def patterned(self, path, size=(160, 100), alpha=False):
        image = Image.new("RGBA" if alpha else "RGB", size, (20, 40, 60, 0 if alpha else 255))
        draw = ImageDraw.Draw(image)
        draw.rectangle((0, 0, size[0] // 2, size[1]), fill=(220, 80, 40, 160 if alpha else 255))
        draw.line((0, 0, size[0] - 1, size[1] - 1), fill=(255, 255, 255, 255), width=4)
        image.save(path)
        return path

    def run_cli(self, *arguments):
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = asset_tools.main(list(arguments))
        output = stdout.getvalue() or stderr.getvalue()
        return code, json.loads(output)

    def test_help_lists_all_commands(self):
        help_text = asset_tools.build_parser().format_help()
        for command in ("qa", "contact-sheet", "thumbnail", "manifest", "contract"):
            self.assertIn(command, help_text)

    def test_thumbnail_and_contact_sheet_have_exact_dimensions(self):
        first = self.patterned(self.root / "01-first.png")
        second = self.patterned(self.root / "02-second.png", (100, 160))
        thumbnail = self.root / "thumbnail.png"
        report = self.root / "thumbnail-report.json"
        code, payload = self.run_cli("thumbnail", str(first), "--output", str(thumbnail), "--size", "80x60", "--mode", "fit", "--report", str(report))
        self.assertEqual(0, code, payload)
        self.assertFalse(payload["creative_recomposition"])
        with Image.open(thumbnail) as thumbnail_image:
            self.assertEqual((80, 60), thumbnail_image.size)
        self.assertEqual("ok", json.loads(report.read_text(encoding="utf-8"))["status"])
        sheet = self.root / "contact-sheet.png"
        code, payload = self.run_cli("contact-sheet", str(first), str(second), "--output", str(sheet), "--columns", "2", "--cell-size", "100x80", "--no-labels")
        self.assertEqual(0, code, payload)
        with Image.open(sheet) as sheet_image:
            self.assertEqual((200, 80), sheet_image.size)

    def test_qa_reports_corruption_blank_duplicate_and_alpha(self):
        images = self.root / "images"
        images.mkdir()
        original = self.patterned(images / "01-original.png")
        shutil.copyfile(original, images / "02-copy.png")
        Image.new("RGB", (20, 20), "white").save(images / "03-blank.png")
        self.patterned(images / "04-alpha.png", alpha=True)
        (images / "05-corrupt.png").write_bytes(b"not an image")
        code, payload = self.run_cli("qa", str(images), "--no-recursive", "--min-width", "40", "--min-height", "40", "--alpha", "forbid")
        self.assertEqual(1, code)
        codes = {item["code"] for item in payload["issues"]}
        self.assertTrue({"corrupt_image", "blank_image", "duplicate_image", "alpha_forbidden", "dimensions_too_small"}.issubset(codes), codes)
        self.assertFalse(payload["summary"]["passed"])

    def test_manifest_update_preserves_metadata_and_contract_passes(self):
        showcase = self.root / "showcase"
        showcase.mkdir()
        hero = self.patterned(showcase / "01-hero.png")
        self.patterned(showcase / "02-feature.png", (180, 120))
        shutil.copyfile(hero, showcase / "hero.png")
        self.patterned(showcase / "thumbnail.png", (120, 90))
        self.patterned(showcase / "contact-sheet.png", (240, 100))
        signature = {key: "test-" + key for key in asset_tools.VISUAL_SIGNATURE_KEYS}
        campaign = {
            "schema_version": 1, "project_name": "Example", "project_version": None,
            "generated_at": "2026-01-01T00:00:00Z", "language": "en",
            "platform": ["portfolio"], "asset_count": 2,
            "art_direction": {"id": "test"}, "visual_signature": signature,
            "brand_basis": {}, "render_modes": ["HYBRID"], "capture_mode": "not_applicable",
            "capture_provenance": {"sources": [], "limitations": []},
            "target_audience": ["researchers"], "story_summary": "Test campaign",
            "source_commit": None, "style_version": 1,
            "variant": {"id": "primary", "status": "selected"},
            "assets": [
                {"id": "hero", "order": 1, "file": "01-hero.png", "claim_ids": [], "capture_source_ids": [], "platform_variants": []},
                {"id": "feature", "order": 2, "file": "02-feature.png", "claim_ids": [], "capture_source_ids": [], "platform_variants": []},
            ],
            "qa_summary": {"status": "passed"},
        }
        campaign_path = showcase / "campaign.json"
        campaign_path.write_text(json.dumps(campaign), encoding="utf-8")
        documents = {
            "product-model.json": {"schema_version": 1},
            "storyboard.json": {"schema_version": 1, "assets": [{"asset_id": "hero", "order": 1}, {"asset_id": "feature", "order": 2}]},
            "claims.json": {"schema_version": 1, "claims": [], "rejected_claims": []},
            "art-direction.json": {"schema_version": 1},
            "marketing-review.json": {"schema_version": 1},
            "marketing-opportunities.json": {"schema_version": 1},
        }
        for filename, relative in asset_tools.CAMPAIGN_FILES.items():
            if filename == "campaign.json":
                continue
            path = showcase / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(documents[filename]), encoding="utf-8")
        code, payload = self.run_cli("manifest", str(showcase), "--project", "Example", "--campaign", str(campaign_path))
        self.assertEqual(0, code, payload)
        manifest_path = showcase / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual("campaign.json", manifest["campaign"])
        self.assertEqual("metadata/product-model.json", manifest["metadata"]["product_model"])
        self.assertEqual(["hero", "feature"], [item["id"] for item in manifest["assets"]])
        manifest["schema_version"] = 3
        manifest["assets"][1]["headline"] = "Preserve me"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        code, payload = self.run_cli("manifest", str(showcase), "--project", "Example", "--campaign", str(campaign_path))
        self.assertEqual(0, code, payload)
        updated = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual(3, updated["schema_version"])
        self.assertEqual("Preserve me", updated["assets"][1]["headline"])
        code, payload = self.run_cli("contract", str(self.root))
        self.assertEqual(0, code, payload)
        self.assertTrue(payload["summary"]["passed"])

    def test_manifest_rejects_unsafe_paths(self):
        showcase = self.root / "showcase"
        showcase.mkdir()
        manifest = {
            "schema_version": 1,
            "project": "Unsafe",
            "hero": "../hero.png",
            "thumbnail": "thumbnail.png",
            "assets": [{"order": 1, "file": "01-hero.png", "role": "hero"}],
            "visual_signature": {},
        }
        path = showcase / "manifest.json"
        path.write_text(json.dumps(manifest), encoding="utf-8")
        _, issues = asset_tools.validate_manifest(path)
        self.assertIn("invalid_asset_path", {item["code"] for item in issues})


    def test_manifest_preserves_order_ids_and_custom_pointers(self):
        showcase = self.root / "showcase"
        showcase.mkdir()
        for name in ("hero.png", "thumbnail.png", "custom-sheet.png", "01-first.png", "02-second.png", "03-third.png"):
            self.patterned(showcase / name)
        metadata_path = showcase / "metadata" / "custom.json"
        metadata_path.parent.mkdir()
        metadata_path.write_text("{}", encoding="utf-8")
        signature = {key: "test-" + key for key in asset_tools.VISUAL_SIGNATURE_KEYS}
        manifest = {
            "schema_version": 4, "project": "Preserved", "hero": "hero.png",
            "thumbnail": "thumbnail.png", "contact_sheet": "custom-sheet.png",
            "metadata": {"custom": "metadata/custom.json"},
            "assets": [
                {"id": "second", "order": 1, "file": "02-second.png", "role": "feature", "headline": "Keep second first"},
                {"id": "first", "order": 2, "file": "01-first.png", "role": "hero"},
            ],
            "visual_signature": signature,
        }
        manifest_path = showcase / "manifest.json"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        code, payload = self.run_cli("manifest", str(showcase))
        self.assertEqual(0, code, payload)
        updated = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual(4, updated["schema_version"])
        self.assertEqual("custom-sheet.png", updated["contact_sheet"])
        self.assertEqual("metadata/custom.json", updated["metadata"]["custom"])
        self.assertEqual(["second", "first", "third"], [item["id"] for item in updated["assets"]])
        self.assertEqual([1, 2, 3], [item["order"] for item in updated["assets"]])
        self.assertEqual("Keep second first", updated["assets"][0]["headline"])

    def test_manifest_generated_id_does_not_take_a_later_explicit_id(self):
        showcase = self.root / "showcase"
        showcase.mkdir()
        for name in ("hero.png", "thumbnail.png", "01-first.png", "02-second.png"):
            self.patterned(showcase / name)
        manifest = {
            "project": "Ids", "hero": "hero.png", "thumbnail": "thumbnail.png",
            "visual_signature": {key: "test-" + key for key in asset_tools.VISUAL_SIGNATURE_KEYS},
            "assets": [
                {"order": 1, "file": "01-first.png"},  # no id: "first" would be generated
                {"id": "first", "order": 2, "file": "02-second.png"},
            ],
        }
        manifest_path = showcase / "manifest.json"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        code, payload = self.run_cli("manifest", str(showcase))
        self.assertEqual(0, code, payload)
        ids = [item["id"] for item in json.loads(manifest_path.read_text(encoding="utf-8"))["assets"]]
        self.assertEqual(["first-2", "first"], ids)
        # explicit duplicates are still refused
        manifest["assets"][0]["id"] = "first"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        code, payload = self.run_cli("manifest", str(showcase))
        self.assertNotEqual(0, code)
        self.assertEqual("duplicate_asset_id", payload["error"]["code"])

    def test_contact_sheet_labels_non_latin_names_with_the_bitmap_font(self):
        from PIL import ImageFont

        image = self.patterned(self.root / "01-首頁.png")
        sheet = self.root / "sheet.png"
        original = ImageFont.load_default
        bitmap = getattr(ImageFont, "load_default_imagefont", None)
        if bitmap is None:
            self.skipTest("this Pillow cannot load its bitmap font on its own")
        ImageFont.load_default = bitmap  # what older or FreeType-less Pillow returns
        try:
            code, payload = self.run_cli("contact-sheet", str(image), "--output", str(sheet), "--columns", "1", "--cell-size", "160x120")
        finally:
            ImageFont.load_default = original
        self.assertEqual(0, code, payload)
        self.assertTrue(sheet.is_file())

    def test_nested_variants_and_recursive_orphans_are_validated(self):
        showcase = self.root / "showcase"
        variants = showcase / "variants"
        variants.mkdir(parents=True)
        for path in (showcase / "hero.png", showcase / "thumbnail.png", showcase / "01-hero.png", variants / "hero-social.png"):
            self.patterned(path)
        signature = {key: "test-" + key for key in asset_tools.VISUAL_SIGNATURE_KEYS}
        manifest = {
            "schema_version": 1, "project": "Variants", "hero": "hero.png", "thumbnail": "thumbnail.png",
            "assets": [{
                "id": "hero", "order": 1, "file": "01-hero.png", "role": "hero",
                "variants": [{"variant_id": "hero-social", "file": "variants/hero-social.png", "source_asset_id": "hero"}],
            }],
            "visual_signature": signature,
        }
        manifest_path = showcase / "manifest.json"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        _, issues = asset_tools.validate_manifest(manifest_path, True, True)
        self.assertEqual([], issues)
        self.patterned(variants / "orphan.png")
        _, issues = asset_tools.validate_manifest(manifest_path, True, True)
        self.assertIn("manifest_unlisted_file", {item["code"] for item in issues})
        manifest["assets"].append({"id": "hero", "order": 2, "file": "missing.png", "role": "feature"})
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        _, issues = asset_tools.validate_manifest(manifest_path)
        self.assertTrue({"duplicate_asset_id", "missing_manifest_file"}.issubset({item["code"] for item in issues}))

    def test_contract_rejects_cross_file_claim_capture_and_variant_mismatches(self):
        self.test_manifest_update_preserves_metadata_and_contract_passes()
        showcase = self.root / "showcase"
        campaign_path = showcase / "campaign.json"
        campaign = json.loads(campaign_path.read_text(encoding="utf-8"))
        campaign["capture_mode"] = "live"
        campaign["capture_provenance"] = {"sources": [{"id": "different-source", "privacy_status": "passed"}]}
        campaign["assets"][0]["order"] = 99
        campaign["assets"][0]["claim_ids"] = ["claim-rejected"]
        campaign["assets"][0]["capture_source_ids"] = ["missing-source"]
        campaign["assets"][0]["platform_variants"] = [{"variant_id": "hero-social", "file": "variants/hero-social.png"}]
        campaign_path.write_text(json.dumps(campaign), encoding="utf-8")
        claims_path = showcase / asset_tools.CAMPAIGN_FILES["claims.json"]
        claims_path.write_text(json.dumps({
            "schema_version": 1,
            "claims": [{"claim_id": "claim-rejected", "status": "rejected", "used_by_assets": ["hero"]}],
            "rejected_claims": [],
        }), encoding="utf-8")
        code, payload = self.run_cli("contract", str(self.root))
        self.assertEqual(1, code)
        codes = {item["code"] for item in payload["issues"]}
        self.assertTrue({
            "cross_file_asset_order_mismatch", "unapproved_claim_status",
            "unresolved_capture_source_id", "cross_file_variant_id_mismatch",
        }.issubset(codes), codes)



class HelperTests(unittest.TestCase):
    """The small helpers every command relies on."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_parse_size_accepts_spaces_and_either_x(self):
        self.assertEqual(asset_tools.parse_size(" 1290 X 2796 "), (1290, 2796))
        self.assertEqual(asset_tools.parse_size("1x1"), (1, 1))
        for bad in ("0x10", "10x0", "10x", "x10", "-1x2", "10*20", "1.5x2", ""):
            with self.subTest(bad=bad), self.assertRaises(asset_tools.argparse.ArgumentTypeError):
                asset_tools.parse_size(bad)

    def test_safe_relative_refuses_absolute_parent_and_drive_paths(self):
        for good in ("shots/home.png", "a\\b.png", "./x.png", "deep/er/file.webp"):
            with self.subTest(good=good):
                self.assertTrue(asset_tools.safe_relative(good))
        for bad in ("/etc/passwd", "../x.png", "a/../../b.png", "a\\..\\b.png", "C:/x.png", "c:x.png", "", "   ", "a\x00b", None, 5):
            with self.subTest(bad=bad):
                self.assertFalse(asset_tools.safe_relative(bad))

    def test_find_images_reports_missing_skips_excluded_and_sorts(self):
        (self.root / "sub").mkdir()
        for name in ("B.PNG", "a.jpg", "notes.txt", "sub/c.webp"):
            Image.new("RGB", (4, 4)).save(self.root / name) if not name.endswith(".txt") else (self.root / name).write_text("x")
        found, missing = asset_tools.find_images([self.root, self.root / "nope"], excluded=[self.root / "a.jpg"])
        self.assertEqual([p.name for p in found], ["B.PNG", "c.webp"])
        self.assertEqual(missing, [str(self.root / "nope")])
        shallow, _ = asset_tools.find_images([self.root], recursive=False)
        self.assertEqual([p.name for p in shallow], ["a.jpg", "B.PNG"])
        # the same file named twice is listed once
        twice, _ = asset_tools.find_images([self.root / "a.jpg", self.root / "a.jpg"])
        self.assertEqual(len(twice), 1)

    def test_save_image_flattens_alpha_for_jpeg_and_refuses_other_formats(self):
        image = Image.new("RGBA", (8, 8), (255, 0, 0, 0))
        out = self.root / "deep" / "x.jpg"
        asset_tools.save_image(image, out)
        with Image.open(out) as saved:
            self.assertEqual(saved.format, "JPEG")
            self.assertEqual(saved.mode, "RGB")
            r, g, b = saved.getpixel((4, 4))
            self.assertGreater(min(r, g, b), 240)        # transparent became white, not black or red
        asset_tools.save_image(image, self.root / "x.png")
        with Image.open(self.root / "x.png") as saved:
            self.assertEqual(saved.mode, "RGBA")
        with self.assertRaises(asset_tools.ToolError) as raised:
            asset_tools.save_image(image, self.root / "x.gif")
        self.assertEqual(raised.exception.code, "unsupported_output_format")
        self.assertEqual(sorted(p.name for p in self.root.rglob("*.tmp")), [])

    def test_write_json_creates_folders_keeps_unicode_and_leaves_no_temp(self):
        out = self.root / "a" / "b" / "report.json"
        asset_tools.write_json(out, {"名稱": "首頁", "n": 1})
        text = out.read_text(encoding="utf-8")
        self.assertIn("首頁", text)
        self.assertTrue(text.endswith("}\n"))
        self.assertEqual(json.loads(text), {"名稱": "首頁", "n": 1})
        self.assertEqual(list(out.parent.glob("*.tmp")), [])
        with self.assertRaises(TypeError):
            asset_tools.write_json(out, {"bad": object()})
        self.assertEqual(list(out.parent.glob("*.tmp")), [])
        self.assertEqual(json.loads(out.read_text(encoding="utf-8"))["n"], 1)   # a failed write keeps the old file

    def test_problem_includes_only_given_fields(self):
        self.assertEqual(asset_tools.problem("x", "msg"), {"severity": "error", "code": "x", "message": "msg"})
        self.assertEqual(asset_tools.problem("x", "m", path=Path("a/b"), severity="warning", size=3),
                         {"severity": "warning", "code": "x", "message": "m", "path": "a/b", "details": {"size": 3}})

if __name__ == "__main__":
    unittest.main(verbosity=2)
