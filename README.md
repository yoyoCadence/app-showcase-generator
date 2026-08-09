# App Showcase Generator

`product-marketing-asset-generator` is a reusable Codex Skill that turns a software repository or existing digital product into a distinctive, evidence-backed product marketing campaign.

It is designed for work such as:

- GitHub and portfolio showcase images
- App Store and Google Play screenshot campaigns
- Product Hunt and launch graphics
- Landing-page feature and comparison visuals
- Social and Open Graph images
- Regenerating one asset, its copy, composition, or the full campaign direction

The workflow starts with product evidence, not a visual template. It inspects the repository, builds a product model and claims ledger, explores representative UX, selects a project-native art direction, chooses screenshot-led, deterministic, generative, or hybrid production per asset, and validates the final package.

## Install

Clone this repository, then copy the Skill files into a directory named `product-marketing-asset-generator` under your Codex skills directory.

### Windows PowerShell

```powershell
git clone https://github.com/yoyoCadence/app-showcase-generator.git
$destination = Join-Path $env:USERPROFILE '.codex\skills\product-marketing-asset-generator'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Copy-Item app-showcase-generator\SKILL.md -Destination $destination -Force
Copy-Item app-showcase-generator\agents,app-showcase-generator\references,app-showcase-generator\scripts -Destination $destination -Recurse -Force
```

### macOS or Linux

```bash
git clone https://github.com/yoyoCadence/app-showcase-generator.git
destination="${CODEX_HOME:-$HOME/.codex}/skills/product-marketing-asset-generator"
mkdir -p "$destination"
cp -R app-showcase-generator/SKILL.md app-showcase-generator/agents app-showcase-generator/references app-showcase-generator/scripts "$destination/"
```

Restart or reload Codex if the newly installed Skill is not discovered immediately.

## Use

The shortest request is:

```text
Use $product-marketing-asset-generator to create a complete product marketing asset campaign for this repository.
```

Focused requests are also supported:

```text
Use $product-marketing-asset-generator to create three substantially different hero directions for this repo.
```

```text
Use $product-marketing-asset-generator to preserve the current art direction and regenerate only the second feature asset.
```

The Skill can also stop after product analysis, claims, storyboard, or art direction when images are not requested.

## Output contract

A complete campaign uses an existing project convention when one is available. Otherwise it writes a stable package under `showcase/`:

```text
showcase/
├── manifest.json
├── campaign.json
├── hero.png
├── thumbnail.png
├── contact-sheet.png
├── 01-hero.png
├── 02-<descriptive-slug>.png
└── metadata/
    ├── product-model.json
    ├── storyboard.json
    ├── claims.json
    ├── art-direction.json
    ├── marketing-review.json
    └── marketing-opportunities.json
```

Raw captures, candidates, working files, and QA reports remain outside the stable package under `output/product-marketing-assets/<run-id>/`.

## Deterministic helpers

Creative decisions stay with Codex. `scripts/asset_tools.py` handles repeatable package work:

```text
qa             Decode images and check dimensions, blankness, duplicates, alpha, filenames, and manifest coverage
contact-sheet  Assemble an overview grid
thumbnail      Produce a mechanical fit or center-crop derivative
manifest       Create or update the stable showcase index while preserving supported metadata
contract       Validate complete campaign artifacts and cross-file IDs
```

Run help before using a command:

```bash
python scripts/asset_tools.py --help
python scripts/asset_tools.py contract --help
```

On Windows, use `py -3` if `python` resolves to the Microsoft Store alias.

Image commands require Pillow:

```bash
python -m pip install "Pillow>=9.2"
```

## Validate

```bash
python scripts/test_asset_tools.py
```

The test suite covers image QA, deterministic contact sheets and thumbnails, metadata-preserving manifest updates, nested platform variants, recursive orphan detection, and cross-file campaign, claim, and capture provenance checks.

## Design principles

- Repository implementation and observed behavior outrank unsupported promotional prose.
- Generated or redrawn UI is never presented as a real product capture.
- Exact UI, dense text, and technical diagrams use screenshot-led or deterministic composition when generation cannot preserve them faithfully.
- Art direction comes from the product metaphor, audience, interaction model, and brand evidence rather than a reusable house style.
- Different projects should not converge on the same gradient, device mockup, glass-card layout, or composition formula.
- Platform specifications are checked against current official sources at execution time instead of being permanently hard-coded.
- The Skill does not commit, push, publish, modify product code, or touch production data unless the user explicitly authorizes it.

See [SKILL.md](SKILL.md) for the operational workflow and [references/showcase-schema.md](references/showcase-schema.md) for the complete package contract.
