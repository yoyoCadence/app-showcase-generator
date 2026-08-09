---
name: product-marketing-asset-generator
description: Transform software repositories and existing digital products into distinctive, evidence-backed product marketing asset campaigns. Use when Codex is asked to create product marketing assets, App Store or Google Play screenshots, promotional screenshots, GitHub or repository showcases, marketing images, portfolio assets, Product Hunt graphics, landing-page product graphics, feature or comparison graphics, social or Open Graph images, product launch visuals, or a marketing campaign from a repository; also use for requests such as “make showcase images for this repo,” capturing or polishing real product UI, regenerating one campaign asset, changing campaign style, art direction, copy, or composition, and producing multiple substantially different visual directions.
---

# Product Marketing Asset Generator

## Preserve the core contract

- Reuse the reasoning workflow, evidence discipline, output contract, acquisition principles, and quality gates.
- Create a project-native marketing identity for every product. Do not impose a recognizable skill-wide style, fixed layout, palette, device frame, typography treatment, composition, or production method.
- Ground product facts, UI, labels, integrations, platform support, and quantitative claims in repository or runtime evidence.
- Separate an accurate product representation from a freely stylized marketing scene. Never disguise invented UI as real UI.
- Use real product proof wherever the message depends on the interface or product behavior.
- Use the strongest currently available image-generation, image-editing, browser, rendering, compositing, and vision capabilities appropriate to the task. Select by capability and result quality; do not depend on a permanent model or tool name.
- Preserve user work and sensitive data. Never put secrets, private data, debug state, or production-only information into an asset.
- Complete useful assets before reporting optional product improvements. Do not turn an asset request into an unsolicited product rewrite.

## Infer the brief

- Treat the current repository as the target when the user says “this repo” or omits a repository.
- Prefer an already available local checkout. Otherwise use an authorized repository connector or API, then a read-only fetch or clone when needed.
- Infer the product name, audience, strongest features, language, brand basis, useful screens, and campaign story from evidence whenever the repository supports the inference.
- Honor explicit constraints for platform, style, mood, audience, asset count, language, theme, ratio, included or excluded features, render mode, variant count, output path, and portfolio context.
- Ask only for a decision that cannot be safely inferred and would materially change the result, such as inaccessible source, unavailable brand assets that must be exact, or authorization for an external write.
- Default an unspecified “product showcase” request to a portfolio- and GitHub-friendly campaign of roughly four to eight purposeful images. Adjust the count to the product story; never create filler.
- Verify current official platform dimensions, safe areas, and policy requirements when the user targets a regulated or changing storefront. Avoid permanent dimension tables in this skill.

## Route the references

Load references progressively and read each selected file completely.

- Read [product-analysis.md](references/product-analysis.md) before making product claims, choosing differentiators, or writing product-model.json, claims.json, marketing-review.json, or marketing-opportunities.json.
- Read [storytelling.md](references/storytelling.md) after establishing the product model and before writing campaign copy or storyboard.json.
- Read [art-direction.md](references/art-direction.md) before proposing variants, writing art-direction.json, selecting a device treatment, or producing any campaign visual. Read it again when the user requests a new style or art direction.
- Read [screenshot-acquisition.md](references/screenshot-acquisition.md) when the product has a runnable UI, useful existing screenshots, a demo-state requirement, authentication, or privacy-sensitive capture.
- Read [generative-workflow.md](references/generative-workflow.md) before choosing render modes, constructing image-generation or image-editing instructions, mixing real UI with generated scenes, or adapting compositions across formats.
- Read [portfolio-diversity.md](references/portfolio-diversity.md) when portfolio context, previous campaigns, multiple repositories, or a request for a “completely different” direction is available.
- Read [showcase-schema.md](references/showcase-schema.md) before creating or updating campaign.json, showcase/manifest.json, metadata files, filenames, or stable output paths.
- Read [qa.md](references/qa.md) before approving any final asset or reporting completion.
- For a complete campaign, read all eight references at the phase where each becomes relevant. For a narrow regeneration, read only the reference files needed to preserve and validate the affected contract.

## Use deterministic helpers

Run `python scripts/asset_tools.py --help` and the selected subcommand's `--help` before use. On Windows, if `python` resolves to a disabled Microsoft Store alias, use `py -3 scripts/asset_tools.py` instead. Keep creative judgment in the agent; use this CLI only for repeatable package work:

- Use `qa` to inspect image decoding, dimensions, blank or duplicate output, alpha behavior, filenames, and manifest coverage.
- Use `contact-sheet` to assemble approved campaign images into a reproducible review sheet.
- Use `thumbnail` for a mechanical fit or center-crop starting point only; recompose creatively when the result is not legible or product-specific.
- Use `manifest` to create or update the stable showcase index without discarding supported metadata.
- Use `contract` to validate required campaign artifacts and cross-file IDs before delivery.
- Add `--report <path>` when a machine-readable run record is useful. Treat a nonzero exit as a failed gate and inspect the emitted JSON.

## Follow the decision tree

1. Classify the request.
   - For a new full campaign, run every phase.
   - For an analysis, storyboard, or art-direction-only request, stop after the requested artifact and do not generate images.
   - For a single-asset or copy-only regeneration, load the existing campaign state and preserve all unaffected locks.
   - For a campaign-wide style change, preserve verified product truth, then rebuild the art direction and render plan.
2. Determine the evidence source.
   - Use the local repository when available.
   - Use an authorized remote source when local source is absent.
   - Record limitations when only documentation or existing media can be inspected.
3. Determine whether real UI is material proof.
   - If yes and the product is runnable, acquire a representative, privacy-safe demo state.
   - If yes but live capture is unavailable, use current repository media and label capture provenance accurately.
   - If no, allow concept-led or illustrative execution while keeping claims factual.
4. Determine the required fidelity.
   - Choose screenshot-led or deterministic execution for exact UI, dense copy, exact data, or technical diagrams.
   - Choose hybrid execution for exact UI within a more expressive marketing world.
   - Choose generative or illustrative execution for concept-led storytelling that does not pretend to be literal UI.
   - Mix modes across assets when useful while preserving one campaign identity.
5. Determine the art-direction path.
   - Use one project-native direction for direct production.
   - Produce genuinely different candidates when variant_count exceeds one.
   - Compare against portfolio context before selection when that context exists.
6. Determine the output path.
   - Respect an explicit output_path or an established repository convention.
   - Otherwise use the stable showcase/ contract defined below.
7. Determine whether external publication is authorized.
   - Generate local assets by default.
   - Invoke an applicable Git workflow only when the user explicitly requests commit, push, publication, or a pull request.

## Execute the campaign

### Phase 0 — Establish scope and provenance

- Inspect repository instructions and worktree state before acting.
- Record the source repository, source revision when available, product version, requested platforms, language, constraints, and output path.
- Inspect existing campaign files before overwriting generated assets. Preserve manual or unknown-provenance files by creating a versioned candidate unless replacement is explicit.
- Define the working run ID and keep intermediate material separate from stable deliverables.

### Phase 1 — Build the evidence-backed product model

- Inspect implementation, routes, components, design tokens, assets, tests, fixtures, data flows, manifests, documentation, and history when useful.
- Prefer working implementation and runtime behavior over conflicting promotional prose.
- Write product-model.json with the audience, job to be done, core workflow, verified features, differentiators, proof points, visual strengths, brand signals, uncertainty, and source provenance.
- Write claims.json as an evidence ledger. Downgrade or omit unsupported claims instead of improvising.
- Write marketing-review.json with the strongest selling points, weak visual areas, recommended story and assets, and non-blocking improvement opportunities.

### Phase 2 — Explore UX and acquire proof

- Map the shortest flows that demonstrate the highest-value product outcomes.
- Reuse current high-quality screenshots when they are more representative than a new capture.
- Otherwise launch and navigate the product through an applicable browser, Playwright, desktop, or project-native workflow.
- Create a credible demo state from fixtures, seed data, demo mode, test state, or other reversible local means.
- Avoid empty, broken, debug, or implausibly inflated states.
- Capture clean source images at sufficient resolution and record capture_mode, source state, and limitations.
- Stop before modifying production data, production configuration, or a real user account.

### Phase 3 — Design the story

- Translate product truth into audience value rather than mirroring navigation.
- Map one primary message and one proof strategy to each asset.
- Write storyboard.json with communication goal, feature, user value, headline, supporting copy, proof UI, visual priority, composition intent, and recommended render mode.
- Make the hero explain the product, problem, and reason to care within a rapid scan.
- Follow the product’s primary language unless the user selects another language.
- Keep every line of copy consistent with claims.json.

### Phase 4 — Establish a project-native art direction

- Derive the direction from the product metaphor, audience, emotional objective, brand artifacts, UI character, interaction model, and market position.
- Write art-direction.json and a concrete visual_signature covering mood, composition language, color character, graphic motif, typography character, UI or device treatment, material or lighting logic, and generation character.
- Define campaign invariants and flexible variables so the assets feel related without repeating one layout.
- Reject any direction that would remain essentially interchangeable after replacing the product name and screenshot.
- When producing variants, vary the underlying concept and composition philosophy rather than only color or decoration.

### Phase 5 — Plan and produce each asset

- Select a render mode per asset from current capabilities; do not make one mode mandatory for the whole campaign.
- Assemble generation or editing instructions dynamically from the product model, verified claim, asset goal, proof source, art direction, visual signature, output format, and integrity constraints.
- Preserve exact UI with source overlays, controlled edits, or deterministic composition whenever current generation quality cannot reproduce it faithfully.
- Use deterministic typography when exact text matters and generated text fails inspection.
- Generate enough candidates to make a meaningful quality choice, then retain only requested variants and useful provenance.
- Recompose portrait, landscape, square, thumbnail, and storefront forms for their viewing context. Never treat format adaptation as blind resizing.
- Use current image-generation or image-editing instructions whenever raster generation or transformation is required.

### Phase 6 — Package stable deliverables

- Place the formal package at an established repository showcase convention or, by default, at showcase/.
- Place showcase/manifest.json and showcase/campaign.json at the stable root.
- Place product-model.json, storyboard.json, claims.json, art-direction.json, marketing-review.json, and marketing-opportunities.json under showcase/metadata/.
- Place hero.png, numbered campaign images, thumbnail.png, contact-sheet.png, and any requested platform assets directly under showcase/.
- Place candidates, capture sources, render sources, and other intermediate material under output/product-marketing-assets/<run-id>/.
- Keep the same relative contract under a user-supplied output_path unless the user explicitly requests a different schema.
- Create a purpose-composed thumbnail when the hero becomes illegible or overly dense at card size.
- Keep a stable formal path; never make a dated or random working directory the sole deliverable.

### Phase 7 — Validate and report

- Inspect every final image visually at full size and at its likely display size.
- Verify product accuracy, claim evidence, screenshot integrity, copy, privacy, hierarchy, crop safety, campaign consistency, portfolio diversity, dimensions, readability, corruption, duplicates, filenames, and manifest coverage.
- Replace or repair assets with fake text, invented controls, broken geometry, inconsistent UI, weak proof, generic composition, or obvious generation defects.
- Prefer a targeted edit or hybrid rebuild when it preserves good work; regenerate broadly only when the concept is unsound.
- Generate marketing-opportunities.json after asset completion and keep its recommendations separate from verified current capabilities.
- Report the stable package path, assets produced, capture mode, render modes, validations performed, limitations, and any intentionally deferred work.

## Apply the write policy

- Create campaign metadata, marketing assets, stable showcase files, temporary captures, and reversible local demo state within the authorized project scope.
- Do not modify application code, product UI, the README, production data, production configuration, credentials, or deployment settings unless the user explicitly expands the task.
- Do not commit, push, open a pull request, publish, upload, or mutate an external system without explicit authorization.
- Follow repository instructions and preserve unrelated work. Ask before overwriting a manual asset or an asset whose provenance cannot be established.
- Keep secrets out of logs, prompts, screenshots, metadata, and images. Mask or replace personal and confidential values with credible demo data.
- Clean up temporary servers and reversible test state after capture. Retain only intermediate files needed for regeneration or audit.

## Regenerate without losing intent

- Load showcase/campaign.json, showcase/manifest.json, the relevant metadata, and the source asset before changing anything.
- Classify the requested change as copy-only, composition-only, asset-only, proof-source, art-direction, campaign-story, format, or full-campaign regeneration.
- Preserve verified claims and product facts unless new evidence changes them.
- Preserve the selected visual signature for an asset-only change; vary layout within that grammar rather than drifting into a second campaign.
- Preserve copy and proof for a visual-only change. Preserve art direction and composition for a copy-only change when the new copy still fits.
- Rebuild art-direction.json, increment style_version, and reconsider every dependent composition for a campaign-wide style change.
- Produce a new variant instead of silently replacing the selected direction when the user asks to compare alternatives.
- Update affected manifest entries, checksums or provenance fields, contact sheet, thumbnail, and campaign metadata after replacement.
- Avoid rebuilding unaffected assets. Re-run both targeted checks and campaign-level consistency checks.

## Enforce the output contract

Treat a full campaign as complete only when it includes:

- showcase/manifest.json
- showcase/campaign.json
- showcase/metadata/product-model.json
- showcase/metadata/storyboard.json
- showcase/metadata/claims.json
- showcase/metadata/art-direction.json
- showcase/metadata/marketing-review.json
- showcase/metadata/marketing-opportunities.json
- showcase/hero.png
- showcase/01-hero.png and the remaining numbered campaign images
- showcase/thumbnail.png
- showcase/contact-sheet.png
- Any explicitly requested platform-specific assets

Allow a deliberately partial request to return only its requested artifacts, but preserve compatible schemas and clearly mark the package as partial. Never fabricate missing analysis merely to satisfy a filename checklist.

Include at least project name and version, generation time, language, platforms, asset count, art direction, visual signature, brand basis, render modes, target audience, story summary, source revision, style version, variant, capture provenance, and asset records in campaign.json. Keep machine-readable ordering, hero, thumbnail, features, roles, files, and extensible metadata in manifest.json as defined by the schema reference.

## Recover honestly

- Diagnose a failed launch from repository instructions, package scripts, CI, containers, tests, configuration, and historical media.
- Retry safe local approaches before abandoning live capture.
- Fall back to current repository screenshots or existing promotional images when live capture remains unavailable.
- Record the actual capture_mode and limitations. Never claim that an existing image was captured live.
- Continue with a truthful concept-led campaign when a non-visual product lacks screenshots, using code, workflows, diagrams, outputs, or verified metaphors as proof.
