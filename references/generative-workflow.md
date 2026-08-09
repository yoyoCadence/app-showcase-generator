# Generative and Hybrid Production

Use this reference to select the best current production approach per asset, construct dynamic generation instructions, preserve product fidelity, and adapt campaign visuals without hard-coding a model or visual template.

## Contents

1. Discover current capabilities
2. Select a render mode
3. Prepare the source bundle
4. Construct dynamic instructions
5. Preserve product UI integrity
6. Generate, edit, and compose
7. Select candidates and recover defects
8. Adapt across formats
9. Record provenance
10. Apply acceptance checks

## Discover current capabilities

- Inspect the currently available image-generation, image-editing, compositing, rendering, browser-capture, and vision-inspection capabilities.
- Read and follow the instructions for the selected capability before invoking it.
- Choose capabilities by fidelity, controllability, source-image support, typography quality, output size, editing precision, and fit for the asset.
- Prefer the current best available capability that satisfies the asset’s proof and quality requirements.
- Avoid permanent model names, assumed limitations, or a universal “generation first” or “HTML/CSS first” rule.
- Re-evaluate the production choice when capabilities improve or when the first result disproves an assumption.

Treat current behavior empirically:

- Test whether the available generator can preserve supplied UI, exact text, aspect ratio, and composition constraints.
- Use the result rather than historical expectations to decide whether to continue, edit, overlay, or switch modes.
- Retain deterministic validation even when generation quality improves.

## Select a render mode

Choose a mode per asset. Allow a campaign to mix modes while following one art direction.

### Use generative execution

Choose generative execution when the asset depends on an expressive environment, abstract graphic, visual metaphor, lighting, material, spatial composition, or concept-led hero and does not need literal UI everywhere.

Require:

- A precise product truth boundary
- A project-specific art direction
- Clear distinction between conceptual scene and shipped interface
- Inspection for accidental fake UI, fake text, or misleading product behavior

### Use hybrid execution

Choose hybrid execution when the asset needs both exact product proof and expressive art direction.

Combine as needed:

- Real screenshots or rendered product outputs
- Generated environments, illustrations, lighting, texture, or supporting forms
- Deterministic typography, diagrams, frames, masks, and layout
- Targeted image editing for integration and correction

Prefer hybrid execution when a beautiful generated composition corrupts UI labels, controls, data, or device geometry.

### Use deterministic execution

Choose deterministic HTML, CSS, SVG, canvas, code-native rendering, or compositing when the asset contains dense exact text, auditable data visualization, technical diagrams, comparison tables, strict brand geometry, or repeatable localization.

Keep deterministic work inside the project’s art direction. Do not equate accuracy with generic presentation.

### Use screenshot-led execution

Choose screenshot-led execution when the interface itself is the strongest proof. Improve crop, hierarchy, framing, annotation, and context without overwhelming the product.

### Use illustrative execution

Choose illustrative execution when emotion, category education, an invisible workflow, or a product metaphor carries the message better than a screenshot. Anchor the illustration with verified copy, output, or product cues.

### Invent another mode

Use an emerging or project-native production method when it better meets the contract. Record the method and preserve the same accuracy and QA gates.

## Prepare the source bundle

Prepare one asset-specific bundle before generating:

- Asset ID, platform, dimensions, ratio, and viewing context
- Communication goal and single primary message
- Verified claim IDs and allowed wording
- Exact headline, support copy, and callouts
- Proof screenshot, output, data, diagram source, logo, or brand assets
- Relevant product-model fields
- Art-direction premise, visual signature, invariants, and anti-goals
- Immutable UI regions and allowed transformations
- Composition intent
- Required safe areas
- Sensitive-data review result
- References to neighboring campaign assets

Use only sources needed for the asset. Avoid flooding a generator with irrelevant repository context.

Normalize inputs without falsifying them:

- Crop away irrelevant browser chrome when appropriate.
- Preserve sufficient resolution for the intended transformation.
- Mask sensitive data before sending a source to any generation or editing capability.
- Keep an untouched source capture for audit and future regeneration.
- Identify stale, low-resolution, or inconsistent sources rather than silently mixing them.

## Construct dynamic instructions

Build each generation or editing request from the source bundle. Do not store or reuse a giant universal prompt.

Include:

1. Asset purpose and target viewer
2. Product-specific idea and emotional objective
3. Composition intent expressed as relationships, focus, and movement
4. Relevant art-direction rules
5. Exact product proof to preserve
6. Allowed creative territory
7. Explicit factual and UI boundaries
8. Output format and crop behavior
9. Defects or generic patterns to avoid

Use project-native language. Let product mechanism and metaphor shape the visual vocabulary.

Give creative latitude where fidelity is not at risk:

- Describe the desired experience and hierarchy.
- Avoid prescribing the same screen position, headline position, device angle, or background recipe across products.
- Invite a stronger composition consistent with the premise.
- Constrain only facts, brand requirements, platform requirements, and campaign invariants that must remain exact.

State negative constraints specifically:

- Do not invent controls, screens, integrations, metrics, or platform badges.
- Do not alter supplied product labels or data.
- Do not add placeholder, pseudo-language, or decorative UI that resembles a shipped feature.
- Do not reproduce a known generic campaign motif listed in anti_goals.
- Do not expose personal or confidential information.

Keep exact marketing copy out of raster generation when deterministic typography will be more reliable. If the current capability proves exact at the required size, allow it but still inspect every character.

## Preserve product UI integrity

Classify each visible interface region:

- Literal product UI: preserve controls, labels, structure, fields, navigation, and state.
- Product-derived visualization: preserve data meaning and clearly state any transformation.
- Marketing callout: allow deterministic annotation without implying a product control.
- Conceptual representation: allow creative interpretation but prevent confusion with shipped UI.

For literal UI:

- Use the real screenshot or an exact rendered source as the authoritative layer.
- Allow crop, mask, perspective, lighting, depth, shadow, reflection, and environmental context only when they do not change product meaning.
- Inspect small labels and geometry after every edit.
- Restore the source layer or switch to compositing when generation mutates it.

For conceptual UI:

- Label it as conceptual in metadata when viewers could interpret it literally.
- Avoid product-like buttons, fields, menus, metrics, or integrations not present in the product.
- Prefer abstract workflow forms or real output fragments over fake screens.

Do not use a visually impressive result that weakens trust. Do not reject expressive generation merely because deterministic execution is easier.

## Generate, edit, and compose

Use a staged process:

1. Establish the large composition and visual idea.
2. Integrate or protect exact product proof.
3. Add exact typography and annotations.
4. Correct local defects with editing or compositing.
5. Apply campaign-consistent finishing.
6. Inspect at full resolution and likely display size.

Choose the order based on the capability:

- Generate the environment first, then composite UI when preservation is weak.
- Edit around a locked screenshot when source-aware editing is precise.
- Generate a complete composition when the capability reliably preserves required proof.
- Build deterministic structure first, then add generated texture or illustration when layout is strict.

Avoid needless round-trips that degrade screenshot sharpness. Keep lossless working sources until final export.

Generate candidates when creative uncertainty remains. Vary the interpretation of the asset goal within the selected direction, not the campaign identity itself.

## Select candidates and recover defects

Evaluate candidates on:

- Message comprehension
- Product and claim accuracy
- Visual hierarchy
- Project specificity
- Art-direction fit
- Product-proof legibility
- Copy accommodation
- Platform crop safety
- Technical integrity
- Relationship to neighboring assets

Select the strongest candidate by the full contract, not surface beauty alone.

Use the smallest recovery that solves the problem:

- Apply a local edit for isolated geometry, unwanted objects, or integration seams.
- Restore a real UI overlay for mutated interface content.
- Replace generated type with deterministic type.
- Recompose when hierarchy or crop safety fails.
- Regenerate from a revised instruction when the visual idea is generic or incoherent.
- Rebuild the art direction only when the premise itself fails.

Do not repeatedly prompt around a systematic fidelity failure. Switch mode.

## Adapt across formats

Treat each target as a new composition decision:

- Preserve the communication goal, proof, visual signature, and copy hierarchy.
- Re-evaluate crop, focal scale, headline length, proof size, and safe areas.
- Remove secondary detail at small sizes.
- Change scene extension, camera distance, or asset arrangement rather than stretching.
- Create a dedicated thumbnail when the full hero cannot survive card scale.
- Verify current official requirements for storefront or social formats before rendering.

Allow different render implementations for different formats when they remain recognizably one campaign.

## Record provenance

Record for each asset:

- Asset ID and output file
- Render mode and capabilities used
- Source files and source capture mode
- Generation or edit iteration IDs when available
- Art-direction and style version
- Claim IDs
- Dimensions, color mode, and export format
- Candidate selection rationale
- Manual or deterministic overlays
- Known limitations

Keep reusable prompts or structured instructions with intermediate run files rather than hard-coding them into the skill. Remove secrets and private data from retained instructions.

## Apply acceptance checks

- Verify that the selected mode serves both the message and fidelity requirement.
- Verify that instructions derive from the current product model, storyboard, proof, and art direction.
- Verify that no generated region can be mistaken for an unsupported product capability.
- Verify every character of visible product and marketing text.
- Verify that exact UI remains structurally and semantically faithful.
- Verify that the result does not reproduce a skill-wide layout or generic generation signature.
- Verify that alternate formats are recomposed rather than blindly resized.
- Verify that intermediate sources and provenance support targeted regeneration.
- Verify that the final result uses the best currently available approach demonstrated by actual output quality.
