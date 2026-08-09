# Project-Native Art Direction

Use this reference to derive a distinct visual identity from the product, express it as a flexible campaign grammar, and avoid cross-project template fatigue.

## Contents

1. Gather visual evidence
2. Define the creative premise
3. Write the visual signature
4. Define invariants and freedoms
5. Choose UI and device treatment
6. Develop meaningful variants
7. Maintain campaign consistency
8. Respond to style changes
9. Apply anti-template checks

## Gather visual evidence

- Inspect the logo, icon, product UI, design tokens, typography, colors, spacing, shapes, illustrations, motion, assets, screenshots, and public language.
- Identify which signals are intentional brand assets and which are framework defaults or implementation accidents.
- Observe the product’s interaction pattern: focused tool, immersive world, canvas, dashboard, feed, timeline, editor, command surface, spatial environment, or another form.
- Identify the audience’s visual expectations and decide where familiarity builds trust and where contrast creates distinction.
- Identify the market posture: precise, premium, accessible, rebellious, playful, serious, expressive, quiet, technical, tactile, or another evidence-backed character.
- Extract product metaphors from the actual job and workflow. Do not choose a metaphor solely because it renders impressively.
- Inspect portfolio context through the portfolio-diversity reference when available. Treat difference from existing work as a constraint, not the creative starting point.

Separate brand basis into:

- Fixed assets: marks, required colors, legal names, exact product UI, or provided guidelines.
- Strong signals: repeated visual and verbal choices that should influence the campaign.
- Weak signals: defaults that may be reinterpreted.
- Open territory: dimensions where the campaign can invent freely.

## Define the creative premise

Write one premise that connects product meaning to visual behavior:

    Express [product outcome or character] through [project-specific visual idea], using [composition or material behavior] to make [audience feeling or proof] immediate.

Use the premise to make decisions, not as public copy. Ensure that it explains why the proposed world belongs to this product.

Develop the premise from at least three inputs:

- A verified product mechanism or outcome
- A brand or interface signal
- An emotional or market-positioning objective

Avoid premises that consist only of a style label such as “premium 3D,” “editorial,” or “cyberpunk.” Describe what the direction does and why.

Allow any suitable visual language. Treat familiar labels such as editorial, playful, technical, cinematic, illustrative, architectural, organic, brutalist, soft, retro, game-like, scientific, or typographic as vocabulary, never as a closed taxonomy.

## Write the visual signature

Write art-direction.json with rationale, evidence, and a visual_signature. Define each field in project-specific language:

- dominant_mood
- emotional_objective
- creative_premise
- product_metaphor
- composition_language
- color_character
- contrast_and_density
- graphic_motif
- typography_character
- material_and_texture
- lighting_or_depth_logic
- spatial_or_camera_logic
- UI_treatment
- device_usage
- illustration_or_generation_character
- motion_impression when relevant
- brand_basis
- campaign_invariants
- flexible_variables
- anti_goals
- platform_adaptation_notes
- recommended_render_modes

Describe behavior rather than naming presets. For example:

- Describe how color distributes attention rather than listing “blue gradient.”
- Describe how typography relates to product character rather than naming “bold sans.”
- Describe how UI enters the scene rather than requiring “floating cards.”
- Describe motif logic rather than adding arbitrary decorative shapes.

Include traceable brand_basis entries:

    {
      "signal": "Measured grid rhythm and amber warning accents",
      "sources": ["src/styles/tokens.css", "src/components/RunStatus.tsx"],
      "interpretation": "Use disciplined modular spacing and reserve warm accents for consequential actions."
    }

Keep inferred visual interpretations reversible. Never alter a fixed logo or legal brand requirement without permission.

## Define invariants and freedoms

Use a campaign grammar instead of a template.

Choose a small set of invariants such as:

- Color logic, not identical backgrounds
- Type character, not one headline placement
- Repeated motif behavior, not repeated decoration
- UI framing principle, not one device angle
- Material, light, or depth logic
- Image-making character
- Emotional tone

Choose flexible variables such as:

- Asset-specific layout
- Crop and camera distance
- Background complexity
- Screenshot scale
- Number and placement of proof details
- Illustration density
- Device presence
- Motion impression

Make every invariant serve recognition or meaning. Remove an invariant that exists only because a previous campaign used it.

Allow the campaign to move between a conceptual hero, exact UI proof, a diagram, an illustrative scene, and a data-led asset while retaining the same grammar.

## Choose UI and device treatment

Treat a device or browser frame as one possible evidence container.

Choose among exact UI crop, raw interface, browser frame, full or partial device, desktop display, floating UI plane, environmental placement, isometric treatment, editorial crop, abstracted workflow, or no UI. Invent another treatment when it serves the premise better.

Make the choice by asking:

- Does the hardware or platform contribute to the product value?
- Does a frame clarify scale, context, or touch interaction?
- Does the frame obscure the most important proof?
- Does the audience need literal product credibility or conceptual understanding first?
- Does the treatment preserve exact UI and readable text?
- Does it overuse a visual device already common in the portfolio?

Do not add a phone merely because the product runs on mobile. Do not remove a device when native context is the point.

Specify immutable UI regions and areas that may receive perspective, lighting, crop, depth, or surrounding decoration. Never let the art direction authorize invented product controls.

## Develop meaningful variants

When variant_count exceeds one, develop separate premises before rendering. Make each candidate differ across several structural axes:

- Value or emotion emphasized
- Product metaphor
- Composition philosophy
- Relationship between product proof and environment
- Typography behavior
- Material or image-making approach
- Device or UI treatment
- Density, rhythm, and camera logic

Do not qualify variants merely through palette swaps, background changes, alternate gradients, or small device-angle changes.

Write a short rationale and anti-goals for each candidate. Compare candidates on:

- Product specificity
- Fast comprehension
- Claim and UI compatibility
- Emotional fit
- Campaign extensibility
- Platform adaptability
- Portfolio distinctiveness
- Feasibility with current capabilities

Keep selected and rejected direction IDs in campaign metadata when useful. After selection, propagate one direction across the campaign rather than averaging incompatible candidates.

## Maintain campaign consistency

- Repeat rules, not canvases.
- Vary scale and pacing so the campaign has visual rhythm.
- Preserve type character and terminology while adapting hierarchy to each format.
- Preserve color logic while allowing different dominant fields.
- Reuse motifs only where they reinforce meaning.
- Keep generated environments, screenshots, deterministic diagrams, and text overlays within the same material and contrast logic.
- Review neighboring assets together before finalizing any one asset.
- Let a data-led asset feel more precise and a hero feel more expressive without splitting the brand.

Record per-asset deviations and reasons in art-direction.json when a platform or proof requirement forces a change.

## Respond to style changes

Interpret incremental instructions semantically:

- For “more playful,” reconsider rhythm, scale shifts, shape language, illustration behavior, copy cadence, and motion impression.
- For “more premium,” reconsider restraint, material quality, spacing, detail control, lighting, and typography rather than merely adding black and gold.
- For “more game-like,” reconsider world-building, progression, feedback, scale, and narrative energy rather than adding game icons.
- For “more professional,” improve clarity, confidence, evidence, and compositional discipline rather than removing all personality.
- For “avoid cyberpunk” or any negative direction, add it to anti_goals and rebuild conflicting choices at the premise level.
- For “completely different,” replace the premise, metaphor, composition philosophy, and treatment logic; do not only restyle surfaces.

Preserve product positioning and verified claims unless the user asks to change the story. Increment style_version when the direction changes campaign-wide.

## Apply anti-template checks

Run the substitution test:

- Mentally replace the project name, logo, and screenshot with another product.
- Reject the direction if the image would still work with negligible changes.
- Strengthen the product-specific metaphor, proof relationship, interaction-derived composition, or brand signal.

Run the recurrence test:

- Compare color distribution, composition, device use, headline behavior, background, metaphor, material, and generation character with accessible prior campaigns.
- Follow the portfolio-diversity reference when similarity is high.

Run the necessity test:

- Ask why every major visual choice belongs to this product.
- Remove choices justified only by trend, model preference, or previous success.

Run the campaign test:

- Verify that several different asset roles can grow from the direction without repeating a fixed layout.
- Verify that exact product proof remains readable and truthful.
- Verify that platform adaptations can retain identity without blind resizing.
- Verify that the direction remains feasible with the strongest currently available production capabilities.
