# Showcase Package and Campaign Schemas

Use this reference when creating, updating, consuming, or validating the machine-readable campaign package. Keep the contract small and stable, use repository-relative paths, and add optional fields without breaking portfolio consumers.

## Table of contents

- [Stable package layout](#stable-package-layout)
- [Path and serialization rules](#path-and-serialization-rules)
- [The seven campaign artifacts](#the-seven-campaign-artifacts)
- [`campaign.json`](#campaignjson)
- [`product-model.json`](#product-modeljson)
- [`storyboard.json`](#storyboardjson)
- [`claims.json`](#claimsjson)
- [`art-direction.json`](#art-directionjson)
- [`marketing-review.json`](#marketing-reviewjson)
- [`marketing-opportunities.json`](#marketing-opportunitiesjson)
- [`manifest.json`](#manifestjson)
- [Platform-specific recomposition](#platform-specific-recomposition)
- [Schema evolution](#schema-evolution)
- [Regeneration and variants](#regeneration-and-variants)
- [Package validation](#package-validation)

## Stable package layout

Use the repository's existing explicit showcase convention when one exists, such as `docs/showcase/`, `marketing/`, `public/showcase/`, or `assets/showcase/`. Otherwise use `showcase/`.

The default stable package is:

```text
showcase/
├── manifest.json
├── campaign.json
├── hero.png
├── thumbnail.png
├── contact-sheet.png
├── 01-hero.png
├── 02-<descriptive-slug>.png
├── 03-<descriptive-slug>.png
├── ...
├── github-hero.png                 # optional
└── metadata/
    ├── product-model.json
    ├── storyboard.json
    ├── claims.json
    ├── art-direction.json
    ├── marketing-review.json
    └── marketing-opportunities.json
```

Keep candidates and intermediate files outside the stable package:

```text
output/product-marketing-assets/<run-id>/
├── raw-captures/
├── candidates/
├── working/
└── qa/
```

If the user provides `output_path`, move the entire stable relative structure under that path. Do not scatter the manifest, campaign metadata, and images across unrelated locations.

Use `hero.png` as the predictable portfolio entry point and `01-hero.png` as the ordered campaign image. They may intentionally contain the same approved bytes; treat this declared alias as an allowed duplicate. Keep `thumbnail.png` as a purpose-built card composition, not an assumed resize of the hero.

## Path and serialization rules

Apply these rules to every JSON artifact:

- Encode JSON as UTF-8 with no comments or trailing commas.
- Use RFC 3339 timestamps and include a timezone.
- Use BCP 47 language tags when the language is known.
- Use stable lowercase kebab-case IDs.
- Express package links such as image, manifest, campaign, metadata, and variant files relative to the stable showcase root with `/` separators.
- Express repository evidence and retained source paths relative to the repository root. Omit a source path when a temporary capture is intentionally not packaged; preserve its source ID and retention status instead.
- Reject absolute paths, `..` traversal, local machine URLs, and temporary paths.
- Use `null` for a required value that is genuinely unknown; never invent a commit, version, or date.
- Omit unknown optional fields rather than inserting placeholder prose.
- Keep array order deterministic. Use explicit `order` for campaign assets.
- Keep human copy in the campaign language; keep enum-like machine fields in stable English tokens.
- Store secret-free provenance only. Never serialize credentials, browser profiles, tokens, or production records.

Treat `manifest.json` as the portfolio reader's entry point and `campaign.json` as the complete campaign index. Supporting metadata may evolve more quickly without forcing a portfolio reader to load it.

## The seven campaign artifacts

Produce exactly these seven primary campaign JSON artifacts for a complete run:

| # | Stable path | Responsibility |
| --- | --- | --- |
| 1 | `campaign.json` | Campaign index, selected identity, provenance, assets, and QA summary |
| 2 | `metadata/product-model.json` | Repository-derived product understanding |
| 3 | `metadata/storyboard.json` | One-message-per-asset communication plan |
| 4 | `metadata/claims.json` | Claims and repository evidence |
| 5 | `metadata/art-direction.json` | Selected creative system, exclusions, and visual signature |
| 6 | `metadata/marketing-review.json` | Pre-production product marketing assessment |
| 7 | `metadata/marketing-opportunities.json` | Non-blocking product presentation improvements |

`manifest.json` is the separate showcase package index. It is not one of the seven campaign analysis artifacts.

Link records by stable IDs:

```text
manifest asset.id
  -> campaign asset.id
  -> storyboard asset_id
  -> claims claim_id[]
  -> repository evidence[]
```

## `campaign.json`

Include at least the fields required by the campaign contract:

```json
{
  "schema_version": 1,
  "project_name": "Example Product",
  "project_version": null,
  "generated_at": "2026-01-01T00:00:00Z",
  "language": "en",
  "platform": ["portfolio", "github"],
  "asset_count": 3,
  "art_direction": {
    "id": "workflow-workbench-v1",
    "name": "Workflow Workbench",
    "summary": "Product-specific art-direction summary",
    "path": "metadata/art-direction.json"
  },
  "visual_signature": {
    "dominant_mood": "precise and exploratory",
    "composition_language": "workflow-led editorial sequence",
    "color_character": "brand neutrals with functional accents",
    "graphic_motif": "linked transformations",
    "typography_character": "editorial headline with technical annotations",
    "device_usage": "raw desktop UI and selective crops",
    "generation_style": "hybrid real UI, deterministic type, and generated environment"
  },
  "brand_basis": {
    "repository_evidence": ["src/styles/tokens.css"],
    "product_traits": ["inspectable workflow"],
    "user_constraints": ["avoid phone mockups"],
    "portfolio_contrast": ["avoid floating glass cards"]
  },
  "render_modes": ["HYBRID", "SCREENSHOT-LED", "DETERMINISTIC"],
  "capture_mode": "live",
  "capture_provenance": {
    "source_revision": null,
    "demo_state": {
      "source": "documented fixture or demo seam",
      "environment": "isolated_local",
      "production_data_used": false,
      "cleanup_status": "complete"
    },
    "sources": [
      {
        "id": "capture-main-workflow",
        "kind": "live",
        "screen": "primary workflow",
        "retention": "temporary_not_packaged",
        "privacy_status": "passed"
      }
    ],
    "limitations": []
  },
  "target_audience": ["primary audience description"],
  "story_summary": "A concise campaign narrative.",
  "source_commit": null,
  "style_version": 1,
  "variant": {
    "id": "primary",
    "status": "selected",
    "parent": null
  },
  "assets": [
    {
      "id": "hero",
      "order": 1,
      "role": "hero",
      "file": "01-hero.png",
      "communication_goal": "Explain the core promise",
      "headline": "Approved campaign headline",
      "feature": "Verified core workflow",
      "claim_ids": ["claim-core-workflow"],
      "render_mode": "HYBRID",
      "capture_source_ids": ["capture-main-workflow"],
      "platform_variants": []
    }
  ],
  "qa_summary": {
    "status": "passed",
    "gates": {
      "visual": "pass",
      "product_accuracy": "pass",
      "privacy": "pass",
      "technical": "pass",
      "campaign_consistency": "pass",
      "portfolio_diversity": "not_applicable"
    }
  }
}
```

Count only ordered campaign images in `asset_count`; do not count stable aliases, thumbnail, contact sheet, metadata, or optional README-specific derivatives. Ensure `asset_count` equals the number of `assets` entries.

Allow new render-mode strings as capabilities improve. Preserve the documented baseline values (`GENERATIVE`, `HYBRID`, `DETERMINISTIC`, `SCREENSHOT-LED`, and `ILLUSTRATIVE`) for interoperability without limiting future modes.

Use only the acquisition values defined in `screenshot-acquisition.md` for `capture_mode`: `live`, `existing`, `mixed`, `not_applicable`, or `unavailable`.

## `product-model.json`

Capture repository-derived product understanding and evidence:

```json
{
  "schema_version": 1,
  "product_name": "Example Product",
  "product_category": "developer tool",
  "target_users": {
    "primary": ["primary user"],
    "secondary": []
  },
  "primary_job_to_be_done": "Outcome the user hires the product to achieve",
  "core_problem": "Problem supported by repository evidence",
  "core_workflow": ["input", "primary action", "verified outcome"],
  "verified_features": [
    {
      "id": "feature-workflow",
      "name": "Feature name",
      "summary": "Repository-grounded description",
      "evidence_ids": ["evidence-feature-workflow"]
    }
  ],
  "differentiators": ["Verified differentiator"],
  "proof_points": ["Visible or technical proof"],
  "premium_features": [],
  "visual_strengths": ["UI or interaction worth showing"],
  "brand_personality": ["Evidence-backed trait"],
  "technical_strengths": ["Verified technical strength"],
  "weak_or_confusing_areas": ["Observed limitation"],
  "source_revision": null
}
```

Do not promote README-only claims to facts when implementation contradicts them. Keep uncertainty explicit in the relevant record.

## `storyboard.json`

Represent one primary message per asset:

```json
{
  "schema_version": 1,
  "language": "en",
  "story_summary": "Campaign arc in one or two sentences",
  "assets": [
    {
      "asset_id": "hero",
      "order": 1,
      "communication_goal": "Explain the core promise",
      "feature": "feature-workflow",
      "user_value": "Why the verified feature matters",
      "headline": "Approved headline",
      "supporting_copy": "Approved supporting line",
      "proof_ui": ["main workflow screen"],
      "claim_ids": ["claim-core-workflow"],
      "visual_priority": ["promise", "real UI proof"],
      "composition_intent": "Direction-specific idea, not a fixed template",
      "recommended_render_mode": "HYBRID"
    }
  ]
}
```

Keep storyboard IDs stable through rendering. For a single-asset regeneration, update that record without renumbering unrelated assets.

## `claims.json`

Store claims as auditable units:

```json
{
  "schema_version": 1,
  "source_revision": null,
  "claims": [
    {
      "claim_id": "claim-core-workflow",
      "claim": "Accurate marketing statement",
      "status": "verified",
      "evidence": [
        {
          "path": "src/feature/example.ts",
          "kind": "implementation",
          "note": "What this source proves"
        }
      ],
      "qualifiers": [],
      "used_by_assets": ["hero"]
    }
  ],
  "rejected_claims": [
    {
      "claim": "Unsupported capability",
      "reason": "No implementation evidence"
    }
  ]
}
```

Use `verified`, `qualified`, or `rejected` for claim status. Final assets may use only `verified` claims or `qualified` claims with their required qualifier intact.

## `art-direction.json`

Describe the selected creative system without binding it to a particular model:

```json
{
  "schema_version": 1,
  "art_direction_id": "workflow-workbench-v1",
  "name": "Workflow Workbench",
  "premise": "Product-native identity premise",
  "product_metaphor": "Metaphor derived from the actual workflow",
  "emotional_tone": ["precise", "exploratory"],
  "visual_signature": {
    "dominant_mood": "...",
    "composition_language": "...",
    "color_character": "...",
    "graphic_motif": "...",
    "typography_character": "...",
    "device_usage": "...",
    "generation_style": "..."
  },
  "campaign_anchors": ["rules that maintain family resemblance"],
  "asset_variation": ["allowed changes in composition and emphasis"],
  "render_strategy": ["current best-fit production approaches"],
  "must_preserve": ["real UI structure", "verified brand mark"],
  "avoid": ["rejected style, device, metaphor, or template behavior"],
  "brand_basis": {
    "repository_evidence": [],
    "product_traits": [],
    "user_constraints": [],
    "portfolio_contrast": []
  },
  "style_version": 1
}
```

Regenerate this artifact when the campaign direction changes substantially. Do not rewrite it merely because one asset needs a local repair.

## `marketing-review.json`

Record the pre-production assessment:

```json
{
  "schema_version": 1,
  "strongest_selling_points": [
    {
      "feature_id": "feature-workflow",
      "user_value": "Why it matters",
      "visual_proof": "Available screen or behavior"
    }
  ],
  "weakest_visual_areas": ["Important but visually weak area"],
  "recommended_story": "Recommended campaign narrative",
  "recommended_assets": [
    {
      "role": "hero",
      "reason": "Why this asset earns a place"
    }
  ],
  "product_improvement_opportunities": ["Non-blocking observation"]
}
```

Keep this file analytical. Do not modify the product unless the user separately authorizes product changes.

## `marketing-opportunities.json`

Record recommendations after completing the campaign:

```json
{
  "schema_version": 1,
  "generated_at": "2026-01-01T00:00:00Z",
  "opportunities": [
    {
      "id": "opportunity-visible-proof",
      "category": "visual-proof",
      "observation": "A verified differentiator is difficult to see in the current UI",
      "marketing_impact": "The feature needs explanatory copy instead of self-evident proof",
      "recommendation": "Small, non-binding product or presentation suggestion",
      "effort": "unknown",
      "blocks_current_campaign": false,
      "evidence": ["repository-relative source or observed screen"]
    }
  ]
}
```

Use categories such as `feature-visibility`, `visual-proof`, `empty-state`, `information-hierarchy`, or another clear value. Do not let recommendations delay honest asset delivery.

## `manifest.json`

Keep the manifest easy for a portfolio website to consume without loading all supporting metadata:

```json
{
  "schema_version": 1,
  "project": "Example Product",
  "project_slug": "example-product",
  "language": "en",
  "hero": "hero.png",
  "thumbnail": "thumbnail.png",
  "contact_sheet": "contact-sheet.png",
  "campaign": "campaign.json",
  "metadata": {
    "product_model": "metadata/product-model.json",
    "storyboard": "metadata/storyboard.json",
    "claims": "metadata/claims.json",
    "art_direction": "metadata/art-direction.json",
    "marketing_review": "metadata/marketing-review.json",
    "marketing_opportunities": "metadata/marketing-opportunities.json"
  },
  "assets": [
    {
      "id": "hero",
      "order": 1,
      "file": "01-hero.png",
      "role": "hero",
      "headline": "Approved headline",
      "feature": "Verified feature",
      "communication_goal": "Explain the core promise",
      "render_mode": "HYBRID",
      "capture_source_ids": ["capture-main-workflow"],
      "platform_targets": ["portfolio", "github"],
      "variants": []
    }
  ],
  "visual_signature": {
    "dominant_mood": "precise and exploratory",
    "composition_language": "workflow-led editorial sequence",
    "color_character": "brand neutrals with functional accents",
    "graphic_motif": "linked transformations",
    "typography_character": "editorial headline with technical annotations",
    "device_usage": "raw desktop UI and selective crops",
    "generation_style": "hybrid real UI, deterministic type, and generated environment"
  },
  "extensions": {}
}
```

Require these base fields for version 1 readers:

- `schema_version` as an integer;
- `project` as a non-empty string;
- `hero` and `thumbnail` as resolvable relative paths;
- `assets` as an ordered array with unique `id`, unique `order`, existing `file`, and recognized `role`;
- `visual_signature` with the seven baseline dimensions.

For a complete generated package, additionally require resolvable `contact_sheet` and `campaign` paths plus all six canonical entries in `metadata`. Treat `project_slug`, `language`, asset enrichment, and `extensions` as additive. A deliberately partial package may omit complete-package fields only when it is clearly reported as partial and is not approved by the complete `contract` gate.

Readers should sort by `order`, ignore unknown optional fields, and render a graceful fallback when optional metadata is absent. Writers must not depend on array position alone.

## Platform-specific recomposition

Derive multiple targets from the same campaign identity, but do not assume that portrait, landscape, square, social, store, README, and landing placements can share one resized composition.

For each output target:

1. Retrieve current official platform requirements when exact compliance matters.
2. Record the official source and verification timestamp.
3. Decide whether the source can be safely cropped or requires recomposition.
4. Preserve the asset's communication goal, approved copy, claim IDs, and visual signature.
5. Adjust layout, copy scale, UI crop, subject placement, and safe areas for the target.
6. Validate the actual final dimensions and crop against the retrieved requirements.
7. Mark compliance `unverified` when the latest official requirements could not be checked.

Do not store permanent platform dimensions in this reference. Store measured output properties and run-time verification in each variant:

```json
{
  "id": "hero",
  "order": 1,
  "file": "01-hero.png",
  "role": "hero",
  "variants": [
    {
      "variant_id": "hero-social-primary",
      "platform": "social",
      "placement": "declared placement",
      "file": "variants/hero-social-primary.png",
      "strategy": "recomposed",
      "source_asset_id": "hero",
      "specification": {
        "status": "verified",
        "official_source": "official URL consulted during execution",
        "verified_at": "RFC-3339 timestamp"
      },
      "qa_status": "passed"
    }
  ]
}
```

Add measured `width` and `height` after export; zero is never valid in a final manifest. Use `recomposed`, `cropped`, or `resized` for `strategy`. Use `resized` only when visual and technical QA confirm that no meaningful layout change is required.

Keep platform variants in a stable `variants/` subdirectory unless the repository already has a clear convention. Add the variant to both the manifest asset and the corresponding campaign asset, or define one canonical record and a resolvable reference; do not let the two indexes contradict each other.

## Schema evolution

Follow these compatibility rules:

1. Add optional fields without changing `schema_version` when old readers can safely ignore them.
2. Increment `schema_version` for removed required fields, renamed keys, changed field types, or changed semantics.
3. Never repurpose an existing field for a different meaning.
4. Keep unknown future render modes, platforms, roles, and extension values parseable as strings.
5. Place integration-specific data under namespaced keys inside `extensions` when it does not belong in the common contract.
6. Preserve the seven baseline `visual_signature` keys; add richer dimensions alongside them.
7. Keep path semantics relative to the stable root across versions.
8. Let readers ignore unknown keys and retain raw metadata when round-tripping if practical.

Example namespaced extension:

```json
{
  "extensions": {
    "portfolio.example.com": {
      "featured": true,
      "card_theme": "light"
    }
  }
}
```

Do not add speculative fields merely for completeness. Add data only when a real workflow produces or consumes it.

## Regeneration and variants

For a single-asset regeneration:

- preserve `asset.id`, `order`, role, claim linkage, and selected campaign signature;
- render candidates in the temporary run folder;
- replace the stable file only after QA passes;
- regenerate dependent hero alias, thumbnail, or contact sheet when applicable;
- update timestamps, hashes, or measured properties if present;
- leave unrelated assets unchanged.

For a campaign-level style change:

- increment `style_version`;
- create a new art-direction ID and update `art-direction.json`;
- retain product model and verified claims unless product evidence changed;
- re-evaluate storyboard composition ideas and all platform variants;
- avoid mixing old and new style versions in the final contact sheet.

Keep requested comparison variants under the temporary candidates folder until selected. Promote multiple variants into stable output only when the user explicitly wants them retained, and mark each status (`candidate`, `selected`, or `rejected`) without confusing it with platform variants.

## Package validation

Before delivery, validate:

- all seven campaign artifacts exist at their stable paths and parse as JSON;
- `manifest.json` and `campaign.json` declare supported schema versions;
- every package-link path resolves inside the stable root, while retained evidence paths resolve from the repository root;
- all required image files decode successfully;
- hero, thumbnail, contact sheet, ordered assets, and platform variants resolve;
- asset IDs and order values are unique and agree across manifest, campaign, and storyboard;
- `asset_count` matches campaign assets;
- every final claim ID resolves to a verified or properly qualified claim;
- every capture source ID has documented acquisition provenance;
- current official platform specifications were consulted when compliance was requested;
- no final record contains an absolute path, temporary path, credential, or unsafe source;
- QA summary contains no unresolved blocker or major finding;
- the final package is at a stable commit-ready path, even when temporary generation files remain elsewhere.

Report the chosen stable root and any omitted optional output. Do not commit, push, change README content, or open a pull request unless the user separately authorizes that workflow.
