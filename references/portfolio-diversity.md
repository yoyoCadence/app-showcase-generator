# Portfolio Diversity and Visual Signatures

Use this reference to give each product a project-native campaign identity, keep one campaign coherent, and prevent a portfolio from becoming a sequence of the same AI template with different screenshots.

## Table of contents

- [Core distinction](#core-distinction)
- [Derive a project-native identity](#derive-a-project-native-identity)
- [Define the visual signature](#define-the-visual-signature)
- [Use portfolio context](#use-portfolio-context)
- [Compare campaigns](#compare-campaigns)
- [Run the template-fatigue check](#run-the-template-fatigue-check)
- [Create genuinely different variants](#create-genuinely-different-variants)
- [Keep campaign consistency without repetition](#keep-campaign-consistency-without-repetition)
- [Respond to style changes](#respond-to-style-changes)
- [Repair excessive similarity](#repair-excessive-similarity)
- [Record diversity decisions](#record-diversity-decisions)

## Core distinction

Apply two different goals:

- **Within one campaign:** preserve recognizable visual language, brand feeling, typography character, graphic motifs, and color logic.
- **Across projects:** deliberately vary composition philosophy, visual metaphor, mood, device treatment, image-making method, and typographic behavior when the products support it.

Do not create a recognizable “Product Marketing Asset Generator style.” Reuse the reasoning process and output contract, not a visual template.

Never force arbitrary novelty that weakens the product. Two technical products may both benefit from precise, restrained design; distinguish them through product-native structure, metaphor, materials, data treatment, rhythm, or viewpoint rather than adding unrelated decoration.

## Derive a project-native identity

Build art direction from repository evidence before consulting a favorite style vocabulary. Examine:

- product category and primary job to be done;
- target audience, expertise level, and purchase motivation;
- strongest verified differentiator and available visual proof;
- logo geometry, brand assets, design tokens, themes, and existing visual language;
- characteristic interaction model: canvas, timeline, map, editor, dashboard, game loop, workflow, feed, or command surface;
- density, information hierarchy, motion, texture, and emotional tone of the product;
- market position: accessible, premium, playful, technical, calm, expressive, industrial, or another product-supported character;
- product-specific metaphor implied by the workflow rather than by generic tech marketing.

Write a one-sentence identity premise:

> Express **[product promise]** through **[product-native metaphor or structure]**, using **[emotional and material character]**, while making **[real proof]** unmistakable.

Reject a premise that could describe most software after replacing the product name. “A futuristic digital world with glowing UI” is not product-native without evidence that the product, audience, and interaction genuinely call for it.

Do not limit art direction to a permanent style taxonomy. Terms such as editorial, playful, technical blueprint, warm lifestyle, pixel, cinematic, or bold typographic are prompts for reasoning, not selectable templates.

## Define the visual signature

Store a structured `visual_signature` in `showcase/campaign.json` and `showcase/manifest.json`. Include the seven baseline fields required by the campaign contract and add evidence-backed dimensions when useful:

```json
{
  "dominant_mood": "precise but exploratory",
  "composition_language": "layered workspace assembled along the product's real workflow",
  "color_character": "brand neutrals punctuated by functional status colors",
  "graphic_motif": "linked transformations derived from the product pipeline",
  "typography_character": "editorial headlines with compact technical annotations",
  "device_usage": "raw desktop interface and selective editorial crops",
  "generation_style": "deterministic type and UI with tactile generated environments",
  "visual_metaphor": "a workbench where inputs become inspectable outputs",
  "spatial_model": "wide horizontal progression",
  "texture_material": "paper labels over precise instrument surfaces",
  "lighting": "soft directional studio light",
  "image_rhythm": "hero, detail, sequence, evidence, conclusion"
}
```

Write values as concrete campaign behavior, not empty adjectives. “Modern,” “clean,” “beautiful,” and “premium” alone are not useful signatures.

Use `brand_basis` beside the signature to explain its evidence:

```json
{
  "repository_evidence": ["repository-relative paths or product observations"],
  "product_traits": ["traits derived from the product model"],
  "user_constraints": ["explicit requested or excluded directions"],
  "portfolio_contrast": ["deliberate differences from nearby campaigns"]
}
```

Keep the visual signature descriptive rather than model-specific so future image and design capabilities can execute it differently without changing the campaign identity.

## Use portfolio context

Treat portfolio context as optional input, not a dependency. A single repository must still produce a distinctive campaign on its own.

When a portfolio repository, existing campaign folder, style registry, or prior asset set is available:

1. Read existing `manifest.json`, `campaign.json`, `visual_signature`, and art-direction metadata.
2. Review heroes, thumbnails, and contact sheets visually; metadata alone may underdescribe similarity.
3. Identify the campaigns most likely to appear adjacent to the new project.
4. Note repeated portfolio habits, not merely exact duplicates.
5. Preserve the target product's brand requirements while choosing meaningful contrast.
6. Record which existing campaigns were compared and what changed as a result.

Look for portfolio-wide repetition such as:

- dark navy backgrounds with cyan or violet glow;
- a tilted phone or laptop in the same quadrant;
- floating rounded cards with identical depth and shadow;
- headline left, screenshot right, feature pills below;
- the same oversized gradient typography treatment;
- the same orbit, grid, control-room, or glass-panel metaphor;
- identical camera angle, crop scale, or background horizon;
- generated decorative shapes unrelated to the product;
- identical hero-to-feature-card sequencing across campaigns.

If portfolio context is unavailable, compare the proposed direction against common generic software-marketing tropes and strengthen product-native decisions. Mark `portfolio_context.status` as `not_provided`; do not invent a comparison set.

## Compare campaigns

Compare the candidate campaign with each relevant existing campaign across independent axes:

| Axis | Compare |
| --- | --- |
| Color | value range, temperature, saturation, accent behavior, and background/foreground relationship |
| Composition | dominant geometry, focal placement, whitespace, crop, camera, and information flow |
| Device | full device, partial device, raw UI, browser frame, floating plane, monitor, or no device |
| Typography | scale contrast, alignment, density, case, annotation style, and headline integration |
| Background | environment, texture, flat field, scene depth, grid, gradient, collage, or illustration |
| Metaphor | conceptual world, transformation, spatial model, and relationship to the product workflow |
| Image-making | generative, illustrative, deterministic, screenshot-led, photographic, 3D, collage, or hybrid |
| Rhythm | how hero, feature proof, data, sequence, and thumbnail vary through the campaign |

Rate each axis `low`, `medium`, or `high` similarity with one sentence of evidence. Do not reduce the decision to a single unexplainable similarity score.

Treat similarity as excessive when several high-similarity axes combine into the same first impression, especially composition plus device treatment plus background/metaphor. Shared brand colors or a common platform format alone do not make campaigns duplicates.

Use a comparison record like:

```json
{
  "compared_project": "project-slug",
  "evidence": "relative path to manifest, contact sheet, or visual review note",
  "similarity": {
    "color": "medium",
    "composition": "high",
    "device": "high",
    "typography": "low",
    "background": "high",
    "visual_metaphor": "medium"
  },
  "overall_first_impression": "too_similar",
  "required_change": "replace floating-device composition with workflow-derived editorial sequence"
}
```

## Run the template-fatigue check

Run this check on every hero, the contact sheet, and the final campaign:

> If the project name and screenshot were replaced, could this asset be reused for another unrelated product with almost no other change?

If the answer is yes, the asset fails.

Probe the failure with these questions:

- Does the central metaphor come from the product workflow or from a generic prompt habit?
- Would the composition still make sense if the real feature disappeared?
- Does the image reveal a differentiator within three seconds?
- Are brand tokens used structurally, or are they only a recolor layer?
- Is the screenshot functioning as proof, or merely filling a device-shaped hole?
- Do decorative elements encode product meaning?
- Is the headline treatment interchangeable with another campaign?
- Does the thumbnail remain product-specific after small-scale simplification?
- Does the contact sheet show a narrative, or repeated mockups with new captions?

Repair a failed asset by strengthening at least two of these dimensions:

1. product-specific visual metaphor;
2. product-specific composition or information flow;
3. brand-specific identity and material behavior;
4. unique relationship between copy and real UI proof;
5. campaign rhythm derived from the actual user journey.

Changing only hue, background gradient, screenshot, or device model does not pass the check.

## Create genuinely different variants

When the user requests multiple hero directions, vary the composition philosophy rather than surface styling.

For each variant, redefine:

- core metaphor and focal object;
- spatial model and reading order;
- type-to-image relationship;
- UI proof strategy and device usage;
- image-making or render-mode mix;
- camera, scale, density, texture, and lighting;
- emotional promise and brand expression.

Keep product facts and positioning stable unless the user asks to change them. Make the variants comparable by preserving the communication goal while changing how it is expressed.

Reject variants that differ only by color, gradient, crop, or decorative texture. A useful set might contrast an editorial evidence-led direction, a tactile illustrative metaphor, and a precise technical system—only when all three fit the product.

Once the user chooses a direction, freeze its visual signature and apply it across the remaining campaign. Record the unselected variants as candidates only when the user requested comparison retention.

## Keep campaign consistency without repetition

Carry these identity anchors across assets:

- typography character, not necessarily identical size or placement;
- color logic, not necessarily identical backgrounds;
- recurring graphic motif with meaningful variation;
- consistent material, lighting, or illustration behavior;
- consistent relationship between real UI and surrounding art;
- one coherent emotional promise and brand voice.

Vary these to serve each message:

- shot type, crop, and scale;
- UI-led versus metaphor-led emphasis;
- single-screen, split-screen, sequence, diagram, or data composition;
- density and amount of supporting copy;
- background depth and scene structure;
- render mode, when visual language remains coherent.

Do not clone the hero layout into every feature asset. Campaign consistency is family resemblance, not identical composition.

## Respond to style changes

Interpret “change the style” as a request to reconsider the art direction unless the user explicitly limits the change.

Re-evaluate:

- composition and information flow;
- typographic system and copy integration;
- metaphor and graphic motif;
- image generation or deterministic construction strategy;
- device framing and screenshot scale;
- camera, illustration, material, texture, and lighting;
- density, pacing, and perceived motion.

Honor incremental constraints such as “no phones,” “more playful,” “technical but not cyberpunk,” or “keep the copy.” Add explicit exclusions to `art-direction.json` so regeneration does not drift back to the rejected direction.

For single-asset regeneration, preserve the selected visual signature and change only the failed communication or composition. For campaign-level rejection, create a new `style_version`, retain provenance, and rebuild the direction rather than recoloring it.

## Repair excessive similarity

Use this repair ladder, stopping when the first impression is distinct and product-appropriate:

1. Replace the generic metaphor with one derived from the primary workflow.
2. Change the spatial model and reading order.
3. Change the relationship between UI proof and surrounding image.
4. Change the typographic behavior, not only the font or color.
5. Change material, image-making method, or scene depth.
6. Change campaign rhythm and thumbnail strategy.
7. Rebuild the art direction when local edits cannot remove the shared template.

Re-run product-accuracy QA after every repair. Diversity never authorizes invented UI, unsupported claims, or brand-inconsistent visuals.

If a product's official design system creates unavoidable color similarity, keep the colors and differentiate through composition, metaphor, typography, imagery, and device usage. Explain the intentional constraint rather than distorting the brand.

## Record diversity decisions

Store enough information for future campaigns to compare against this one:

```json
{
  "visual_signature": {
    "dominant_mood": "...",
    "composition_language": "...",
    "color_character": "...",
    "graphic_motif": "...",
    "typography_character": "...",
    "device_usage": "...",
    "generation_style": "..."
  },
  "portfolio_context": {
    "status": "compared",
    "source": "repository-relative or user-provided reference",
    "projects_compared": ["project-a", "project-b"],
    "closest_campaign": "project-a",
    "differences_introduced": [
      "workflow-led horizontal structure",
      "raw desktop UI instead of floating device",
      "tactile editorial labels instead of glass cards"
    ]
  },
  "template_fatigue": {
    "status": "passed",
    "tested_assets": ["hero.png", "thumbnail.png", "contact-sheet.png"],
    "product_specific_reasons": [
      "metaphor maps to the verified core workflow",
      "composition depends on the product's transformation sequence"
    ]
  }
}
```

Keep paths portable and repository-relative. Record comparison evidence, not private commentary about another project. This metadata becomes the next campaign's diversity context and is therefore part of the long-term portfolio quality system.
