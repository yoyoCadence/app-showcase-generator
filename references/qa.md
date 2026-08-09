# Campaign QA and Repair

Use this reference after source acquisition, after each candidate render, and before promoting files into the stable showcase package. QA is a repair loop, not a descriptive review: identify the failure, choose the least destructive correction, render again, and re-run every affected gate.

## Table of contents

- [QA contract](#qa-contract)
- [Review order](#review-order)
- [Severity and evidence](#severity-and-evidence)
- [Visual QA](#visual-qa)
- [Product-accuracy QA](#product-accuracy-qa)
- [Privacy QA](#privacy-qa)
- [Technical QA](#technical-qa)
- [Campaign and portfolio QA](#campaign-and-portfolio-qa)
- [Asset-specific QA](#asset-specific-qa)
- [Repair strategies](#repair-strategies)
- [Re-test and release](#re-test-and-release)
- [Record the result](#record-the-result)

## QA contract

Require every promoted asset to pass these independent gates:

1. visual communication;
2. product and claim accuracy;
3. privacy and confidentiality;
4. technical integrity and package consistency;
5. campaign coherence and, when context exists, portfolio diversity.

Do not average failures into an overall score. One exposed secret, invented feature, corrupt file, or unreadable hero is enough to block release.

Review actual final files, not only prompts, source captures, or low-resolution previews. Inspect the contact sheet for campaign-level behavior and inspect each full-resolution asset for text, UI, and artifact failures.

## Review order

Use this order to avoid polishing an invalid concept:

1. **Provenance preflight:** confirm claims, screenshots, and generated elements have declared sources and roles.
2. **Product accuracy:** reject unsupported features, labels, data, or platform claims before visual refinement.
3. **Privacy:** quarantine any asset or source that may expose sensitive information.
4. **Visual communication:** inspect clarity, hierarchy, authenticity, and generation artifacts.
5. **Technical integrity:** validate files, current platform requirements, crop safety, names, and manifest coverage.
6. **Campaign coherence:** review the contact sheet, narrative sequence, and cross-image consistency.
7. **Portfolio diversity:** compare against existing campaigns when portfolio context is available.
8. **Final package audit:** resolve paths from `manifest.json` and verify only approved assets are referenced.

Run privacy early and again after composition. Cropping, generated callouts, metadata, or an alternate export can reintroduce sensitive data.

## Severity and evidence

Classify each finding:

| Severity | Meaning | Release action |
| --- | --- | --- |
| `blocker` | Secret exposure, unsupported product fact, corrupt/blank asset, wrong product UI, or unsafe production-data use | Quarantine immediately; do not publish |
| `major` | Unreadable primary copy, severe crop, misleading hierarchy, obvious fake UI/text, missing required asset, or manifest mismatch | Repair and re-test before release |
| `minor` | Local balance, spacing, consistency, or polish issue that does not mislead | Repair when practical; document if intentionally accepted |

Attach concrete evidence to every blocker or major finding: asset path, region or element, violated claim/source, and recommended repair. Avoid vague notes such as “looks off.”

Use `pass`, `fail`, or `not_applicable` per gate. Use `not_reviewed` only during iteration; no final asset may remain `not_reviewed`.

## Visual QA

Inspect at intended viewing scale, thumbnail scale, and full resolution.

### Communication

- Can a new viewer identify the product category or core promise in about three seconds?
- Does the asset communicate one primary message rather than several competing features?
- Is the headline readable against its background and safe from the planned crop?
- Does supporting copy remain subordinate and legible?
- Does real UI function as visual proof rather than incidental decoration?
- Is the focal order clear: promise, proof, supporting detail?
- Does the composition remain balanced after platform-specific recomposition?

### Product presentation

- Is the screenshot current, crisp, and large enough to understand?
- Are UI labels, controls, charts, and data structures intact?
- Are screenshot perspective, device geometry, reflections, and screen boundaries physically coherent?
- Is browser or device framing appropriate to this product rather than a default template?
- Are no extra phones, screens, windows, buttons, fingers, cables, or panels introduced accidentally?

### Text and generative artifacts

- Check every visible word for spelling, language, punctuation, casing, and approved copy.
- Reject gibberish, pseudo-text, malformed glyphs, repeated letters, or near-correct UI labels.
- Reject nonsensical icons, impossible diagrams, duplicated controls, broken chart axes, and contradictory data.
- Inspect edges, masks, shadows, hands, devices, perspective, and compositing seams.
- Ask whether the result reads as generic AI imagery rather than a product-specific campaign.

### Campaign impression

- Does each image belong to the selected art direction without cloning the hero layout?
- Do color logic, typography character, materials, and motifs remain coherent?
- Does the sequence create a useful story rather than mirror the navigation menu?
- Does every asset contribute a distinct communication goal?
- Does the thumbnail preserve recognition at small scale?

When vision review is available, use it on both individual images and the contact sheet. Keep human-readable findings even when an automated score is also produced.

## Product-accuracy QA

Trace every marketing statement and UI proof through this chain:

```text
final copy or visual claim
  -> storyboard communication goal
  -> claims.json claim_id
  -> repository evidence
  -> current product behavior or authentic screenshot
```

For each final asset, verify:

- the named feature exists in the analyzed revision;
- the stated capability does not exaggerate scope, automation, availability, or performance;
- platform, integration, AI, collaboration, cloud, sync, and premium claims have explicit evidence;
- the UI shown belongs to this product and matches current navigation, labels, controls, and structure;
- demo data is plausible and does not imply a nonexistent feature;
- generated illustration is clearly marketing representation rather than fake actual UI;
- qualifiers in `claims.json` remain present when needed;
- source version or commit is recorded when available.

Marketing reinterpretation may strengthen the value proposition; it may not strengthen the underlying product fact. If evidence is ambiguous, narrow the claim or remove it.

Block any asset that uses a generated screen as authentic UI. Replace distorted UI with an accepted real screenshot, an image edit that preserves the screen, or deterministic compositing.

## Privacy QA

Review source captures and final exports for:

- names, usernames, email, account identifiers, phone numbers, addresses, and personal photos;
- API keys, tokens, credentials, cookies, private URLs, QR codes, and recovery material;
- private repository, branch, issue, customer, company, roadmap, or dataset information;
- notifications, tabs, bookmarks, extensions, window titles, filesystem paths, logs, and metadata;
- data inferred from reflections, background windows, overlays, or transparent pixels.

Require `production_data_used: false` for the normal workflow. If provenance is unknown, treat the asset as unsafe until reviewed.

Prefer recapture with a sanitized demo state. When masking is unavoidable, replace sensitive pixels completely, re-run OCR and visual inspection, and verify that derivatives such as hero, thumbnail, and contact sheet use the sanitized source.

Never publish a redacted secret if the original value remains recoverable in metadata, alpha channels, layered source files, thumbnails, or alternate candidates. Remove unsafe temporary files from the publishable package.

## Technical QA

Validate every formal asset and its manifest entry:

- file exists at a stable repository-relative path;
- decoder can open the file and the file is not corrupt;
- width and height are positive and appropriate for the declared target;
- color mode, transparency, and alpha behavior match the delivery need;
- the export is not blank, near-blank, unexpectedly monochrome, or an undeclared duplicate; allow only documented stable aliases such as `hero.png` and `01-hero.png`;
- no text, logo, UI proof, or critical subject is clipped;
- crop-safe areas survive the declared platform variants;
- filenames match manifest paths exactly, including case-sensitive environments;
- no temporary, absolute, parent-traversal, or external URL path is used for a required local file;
- every manifest asset has a file and every formal campaign image is intentionally represented;
- `hero`, `thumbnail`, and contact-sheet references resolve;
- order values are unique and deterministic;
- checksums, when recorded, match the final bytes;
- no candidate or unsafe raw capture is promoted accidentally.

Do not embed permanent platform dimensions in the skill. When exact compliance is required, retrieve the latest official platform specification during the run, record its source and verification time, and validate the actual export. Mark compliance `unverified` if current official requirements could not be checked.

Do not accept a simple resize when the new aspect or placement makes copy, UI, or focal balance fail. Recompose for the target platform and re-run visual and crop-safety QA.

## Campaign and portfolio QA

Review `contact-sheet.png` for:

- coherent but non-identical compositions;
- complete story coverage without redundant assets;
- stable language, brand voice, and feature naming;
- consistent visual signature and selected style version;
- deliberate changes between UI-led, metaphor-led, and evidence-led assets;
- no accidental candidate, old style version, or rejected headline;
- hero and ending asset that frame the sequence appropriately.

When portfolio context exists, compare color, composition, device usage, headline treatment, background, metaphor, and image-making method with nearby campaigns. Apply the template-fatigue question from `portfolio-diversity.md` to the hero, thumbnail, and contact sheet.

Block portfolio promotion when the new campaign is effectively a previous campaign with a product-name, screenshot, and color substitution. Rebuild the art direction rather than applying local decoration.

## Asset-specific QA

### Hero

- Confirm the product and value proposition are clear without portfolio context.
- Confirm the primary claim and visual proof dominate secondary decoration.
- Confirm any logo or product name is accurate and legible.
- Confirm the composition can support its declared platform target or has a recomposed variant.

### Thumbnail

- Inspect at the actual card display scale when known.
- Prefer a dedicated recomposition when hero reduction makes text or UI unreadable.
- Preserve project recognition without relying on tiny copy.
- Confirm the thumbnail is not just an arbitrary crop.

### Contact sheet

- Verify sequence, labels if any, spacing, and complete approved asset coverage.
- Generate it from final approved images, not stale candidates.
- Confirm it does not expose file paths, rejected variants, or private captures.

### Platform variants

- Validate each variant against its current official requirements when compliance is requested.
- Verify that recomposition retains the same communication goal and campaign identity.
- Ensure platform metadata distinguishes recomposed, cropped, and independently rendered assets.

## Repair strategies

Choose the repair that addresses the cause:

| Failure | Preferred repair |
| --- | --- |
| Generated text is wrong | Remove generated text and apply deterministic typography |
| Product UI is distorted | Overlay an accepted real screenshot or rebuild as hybrid composition |
| Feature or claim is unsupported | Narrow or remove the copy; update storyboard and claim linkage |
| Demo data is implausible | Rebuild a credible isolated demo state and recapture |
| Sensitive data appears | Quarantine, sanitize at source, recapture, and regenerate all derivatives |
| Hero is generic | Rebuild metaphor and composition from the product differentiator |
| Campaign resembles another project | Rework spatial model, UI relationship, typography behavior, and art direction |
| Crop or safe area fails | Recompose for the target; do not stretch or blindly resize |
| UI is too small | Change crop or layout; reduce surrounding decoration |
| Device geometry is broken | Use a deterministic frame, a better edit, or no device |
| Duplicate or blank export | Re-render from source and validate before manifest promotion |
| Manifest mismatch | Correct paths/order/roles, then resolve the entire package again |

Do not use retouching to conceal a product-accuracy failure. Do not use a regenerated full image when a deterministic text or screenshot replacement would preserve a successful composition more reliably.

## Re-test and release

After a repair:

1. Re-run the failed gate.
2. Re-run every dependent gate; for example, a recapture requires privacy, product, visual, and technical checks.
3. Regenerate thumbnail and contact sheet when any source final changes.
4. Recompute hashes or dimensions when recorded.
5. Resolve the final manifest from its stable location.
6. Confirm no blocker or major issue remains open.

Release only approved files into the stable showcase root. Keep candidates and intermediate QA reports under `output/product-marketing-assets/<run-id>/`, unless the user explicitly requests retained variants.

Product-improvement opportunities do not block a campaign when accurate assets can still be produced. Complete the honest campaign, then record harder-to-show features, weak visual proof, empty screens, hidden differentiators, or small UI improvements in `marketing-opportunities.json`.

## Record the result

Summarize final QA in `showcase/campaign.json`; keep detailed iterative findings in the temporary run folder:

```json
{
  "qa_summary": {
    "status": "passed",
    "reviewed_at": "RFC-3339 timestamp",
    "gates": {
      "visual": "pass",
      "product_accuracy": "pass",
      "privacy": "pass",
      "technical": "pass",
      "campaign_consistency": "pass",
      "portfolio_diversity": "not_applicable"
    },
    "platform_specifications": [
      {
        "platform": "declared target",
        "status": "verified",
        "official_source": "official URL consulted at execution time",
        "verified_at": "RFC-3339 timestamp"
      }
    ],
    "open_findings": [],
    "accepted_minor_findings": []
  }
}
```

Never mark a gate `pass` based only on generation success. A passing record means the final bytes were inspected, their claims were traced, their privacy was reviewed, and the stable package resolved correctly.
