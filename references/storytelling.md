# Product Marketing Storytelling

Use this reference to convert verified product truth into a coherent asset story, concise copy, and an actionable storyboard.

## Contents

1. Define the communication problem
2. Choose a story spine
3. Select asset roles
4. Build the storyboard
5. Design the hero
6. Write campaign copy
7. Map claims to visual proof
8. Adapt the story by platform
9. Apply acceptance checks

## Define the communication problem

- Identify the primary audience, their current situation, the costly or frustrating moment, and the outcome they seek.
- Choose one primary audience for the campaign. Address secondary audiences only when they share the same core value proposition.
- State the campaign thesis in one sentence:

    For [audience in situation], [product] turns [problem or friction] into [credible outcome] through [verified differentiating mechanism].

- Treat the thesis as a reasoning aid, not mandatory public copy.
- Identify the audience’s likely skepticism and the strongest available proof that can answer it.
- Distinguish awareness goals from conversion goals. Use more category explanation for unfamiliar products and more differentiation for familiar categories.
- Prefer the user’s outcome over the implementation technique unless the technique itself drives trust or differentiation.

## Choose a story spine

Choose a product-specific progression. Do not map assets to navigation order and do not treat these examples as templates.

Possible reasoning patterns include:

- Transformation: establish the before-state, demonstrate the mechanism, and show the credible after-state.
- Workflow compression: reveal scattered work, show the unified flow, and prove the saved coordination.
- Discovery: start with an invisible pattern, reveal how the product surfaces it, and show the resulting decision.
- Mastery: show a demanding task, demonstrate control, and end with depth or customization.
- Trust: state the high-stakes promise, show transparent evidence, and explain safeguards or reproducibility.
- Creative possibility: establish the medium, show the act of making, and reveal varied outputs.
- System view: show how separate parts connect, then zoom into the most valuable interaction and result.

Invent a better spine when the product suggests one. Select the progression that:

- Makes the value legible before details accumulate.
- Gives the differentiator a visible role.
- Alternates context, action, and proof where useful.
- Builds rather than repeats information.
- Ends on a memorable outcome, breadth signal, or trust proof.

## Select asset roles

Select only roles that advance the chosen story. Allow an asset to serve more than one secondary role while retaining one primary message.

Consider:

- Category or core-promise hero
- Problem reframing
- Signature interaction
- Workflow explanation
- Differentiator proof
- Before-and-after comparison
- Output or result reveal
- Data or technical evidence
- Breadth or ecosystem view
- Customization or depth
- Trust, privacy, or reproducibility proof
- Closing brand image

Avoid filling a quota with settings, about, empty dashboard, or generic feature-card images. Use roughly four to eight core images only as a practical default; choose fewer for a focused utility and more only when the narrative requires them.

Sequence assets by cognitive dependency:

1. Introduce concepts before relying on them.
2. Show the product mechanism before claiming its outcome when trust is important.
3. Place the strongest differentiator early enough to affect interest.
4. Delay detailed evidence until the viewer understands what it proves.
5. End with a distinct new payoff rather than a weak recap.

## Build the storyboard

Write storyboard.json with a campaign summary and ordered asset records. Give each asset:

- asset_id and order
- role
- communication_goal
- audience_tension
- verified feature or claim IDs
- user_value
- headline
- supporting_copy
- optional micro_callouts
- proof_ui or other proof source
- visual_priority
- comprehension_target
- composition_intent
- recommended_render_mode
- target platforms and ratios
- dependencies
- exclusions

Use composition_intent to describe relationships and attention, not a reusable coordinate template. For example, describe “make the generated report feel like the consequence of a short, controlled workflow” rather than prescribing the same left-copy/right-device arrangement.

Enforce one-message discipline:

- Give each asset one sentence that must be understood.
- Remove copy, screenshots, or decorative elements that compete with that sentence.
- Split an asset only when two messages are independently important and each has strong proof.
- Combine assets when neither message deserves a full frame.

Test the sequence without visuals:

- Read only the headlines in order.
- Verify that they form a comprehensible, non-repetitive product argument.
- Read only the proof sources in order.
- Verify that the campaign progressively substantiates the argument.

## Design the hero

Make the hero answer, within a rapid scan:

- What kind of product is this?
- What important outcome or problem does it address?
- Why should the intended audience continue?

Choose the hero’s evidence based on product type:

- Use real UI when a distinctive interface or result establishes immediate credibility.
- Use an output, workflow, visualization, code artifact, character, world, or tool-in-action when it communicates the product faster.
- Use an expressive metaphor when the category is abstract, but anchor it with a verified product cue.
- Omit a device, logo, screenshot, or headline when it weakens rather than strengthens comprehension.

Avoid making the hero carry the entire feature list. Protect one dominant visual idea and one dominant verbal idea.

Create multiple hero directions only when the user asks for variants or when materially different positioning choices remain unresolved. Make variants differ in thesis emphasis or visual storytelling, not merely decoration.

## Write campaign copy

Follow the product’s primary language and established terminology. Use a requested language when specified.

Write headlines that:

- Communicate an outcome, insight, control, or meaningful mechanism.
- Remain understandable outside the app’s navigation.
- Use concrete nouns and active verbs.
- Fit the expected viewing distance and platform.
- Avoid unsupported urgency, scale, ease, speed, superiority, or certainty.

Write supporting copy that:

- Clarifies how the product fulfills the headline.
- Adds one new piece of information rather than restating it.
- Names a verified differentiator when useful.
- Remains short enough to survive composition and localization.

Use micro-callouts only for visually anchored facts. Point each callout to a real control, result, metric, workflow stage, or output. Avoid clouds of disconnected labels.

Apply a copy hierarchy:

1. Headline: communicate the primary value.
2. Supporting line: explain the relevant mechanism or context.
3. Callouts: prove selected details.
4. Metadata: add platform, category, or campaign information only when useful.

Prefer plain, product-specific language over generic slogans. Treat phrases such as “reimagine,” “next level,” “seamless,” “powerful,” and “all-in-one” as warning signs unless the rest of the line supplies concrete meaning.

Preserve a deliberate brand voice across the campaign:

- Derive tone from repository language, audience, and art direction.
- Vary cadence and length without changing personality.
- Keep terminology stable.
- Avoid forcing playful copy onto a serious technical product or enterprise phrasing onto an expressive consumer product.

## Map claims to visual proof

Pair every asset’s primary claim with its best proof form:

- Use a current screenshot for interaction, interface, or state claims.
- Use a sequence, diagram, or before-and-after view for workflow claims.
- Use a real output for quality or capability claims.
- Use a traceable chart or calculation for data claims.
- Use architecture, configuration, or local-state cues for technical trust claims when an interface cannot prove them.
- Use an illustration or environment to carry emotion, not to counterfeit product behavior.

When an important feature is visually dull:

- Show the consequence rather than the settings screen.
- Visualize the workflow transformation.
- Pair a small exact UI crop with a larger verified output.
- Use a deterministic diagram built from repository truth.
- Let copy carry the fact while art direction carries emotion.

When a beautiful screen has low marketing value, use it only if it strengthens comprehension, proof, or campaign pacing.

## Adapt the story by platform

Preserve the campaign thesis while changing emphasis and composition.

- For storefront galleries, make each frame independently comprehensible and account for sequential browsing and current platform rules.
- For GitHub, establish product identity quickly, favor technical credibility where relevant, and keep a wide hero readable within README constraints.
- For portfolio presentation, emphasize a complete product story, visual distinctiveness, and a strong card thumbnail.
- For a landing-page hero, preserve a clear value proposition and a viable focal region for nearby page UI or calls to action.
- For Product Hunt or launch galleries, balance novelty, concrete value, and fast feature proof.
- For social or Open Graph use, reduce message count, enlarge the identity cue, and compose for cropping and small preview sizes.

Recompose for each ratio. Reorder, crop, simplify, or change proof scale rather than shrinking an existing canvas.

## Apply acceptance checks

- Verify that the campaign thesis follows directly from the product model.
- Verify that the sequence advances one coherent argument rather than listing screens.
- Verify that every asset has one dominant message and one credible proof strategy.
- Verify that the hero communicates category, value, and interest quickly.
- Verify that every line of copy maps to claims.json or clearly subjective brand language.
- Verify that the strongest differentiator appears with enough context to be understood.
- Verify that important but visually weak features receive an appropriate non-screen proof form.
- Verify that platform adaptations preserve meaning while using native composition.
- Verify that removing the product name would not make the story interchangeable with an unrelated product.
