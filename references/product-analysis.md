# Product Analysis and Claims

Use this reference to turn repository evidence into a marketing-ready product model without inventing product facts.

## Contents

1. Establish the evidence boundary
2. Inspect the repository
3. Resolve conflicting evidence
4. Build the product model
5. Verify marketing claims
6. Review marketability
7. Record opportunities
8. Apply acceptance checks

## Establish the evidence boundary

- Identify the repository, source revision, product version, relevant package or app, and analysis time.
- Read repository-level instructions before interpreting source or running commands.
- Separate three classes throughout the analysis:
  - Observed: directly supported by source, runtime behavior, tests, configuration, or current assets.
  - Inferred: strongly suggested by several observations but not explicitly established.
  - Unknown: absent, inaccessible, contradictory, or too ambiguous to claim.
- Promote an inference to a claim only after locating evidence that supports the exact wording.
- Treat technical presence as different from user-facing availability. A dependency, unfinished route, feature flag, or dead component does not by itself prove a shipped feature.
- Record scope limitations such as inaccessible submodules, missing credentials, disabled backends, unavailable platforms, or stale screenshots.

## Inspect the repository

Start broad, then follow the product’s real execution path.

1. Read repository instructions, root documentation, manifests, workspace configuration, and release metadata.
2. Locate entry points, routes, navigation, commands, screens, core workflows, and public APIs.
3. Inspect user-facing components, labels, design tokens, themes, icons, illustrations, and existing screenshots.
4. Trace important actions into state, persistence, backend calls, workers, or native code.
5. Inspect tests, fixtures, seed data, storybooks, demo modes, and E2E flows for intended behavior and representative states.
6. Inspect build, platform, PWA, desktop, or mobile configuration before claiming platform support.
7. Inspect authentication, collaboration, synchronization, AI, security, privacy, payment, and integration paths with extra skepticism.
8. Use history, changelogs, issues, or release tags only when current implementation leaves a meaningful ambiguity.

Build a compact evidence map while reading:

    {
      "fact_id": "feature.export",
      "statement": "Users can export completed reports as CSV.",
      "status": "observed",
      "sources": [
        {"path": "src/features/export.ts", "locator": "exportCsv"},
        {"path": "tests/export.test.ts", "locator": "exports a report"}
      ],
      "runtime_verified": false,
      "confidence": "high",
      "limitations": []
    }

Use stable paths and useful symbol, route, test, or section locators. Do not rely on untraceable notes such as “found in code.”

## Resolve conflicting evidence

Apply this preference order while accounting for freshness:

1. Current runtime behavior observed in a representative state
2. Current implementation reachable from an entry point
3. Current automated tests and fixtures
4. Current configuration and platform manifests
5. Maintainer-authored product documentation
6. README and release prose
7. Historical screenshots or promotional copy

- Investigate rather than blindly applying the order when a lower-ranked source is newer or the runtime is degraded.
- Record both sides of a conflict and choose conservative copy.
- Treat commented code, mocks, placeholders, TODOs, disabled flags, and unmerged examples as non-features unless current product behavior exposes them.
- Distinguish “supports,” “includes,” “can be configured for,” “is designed toward,” and “has code related to.” Use only the strongest wording proven by evidence.

## Build the product model

Write product-model.json as a decision artifact, not a repository inventory. Include:

- schema_version
- source_repository, source_revision, product_version, and analysis limitations
- product_name and product_category
- target_users, with primary and secondary audiences distinguished
- primary_job_to_be_done
- core_problem and desired outcome
- core_workflow as an ordered user journey
- verified_features with feature IDs and evidence IDs
- differentiators with a stated comparison basis
- proof_points that can appear visually
- premium_features only when packaging evidence supports the label
- visual_strengths and visually weak but strategically important capabilities
- brand_personality grounded in real signals
- technical_strengths relevant to the audience
- maturity signals and constraints
- weak_or_confusing_areas
- unknowns and excluded claims

For each candidate feature, score the following dimensions from 1 to 5 and add a one-line rationale:

- User importance
- Distinctiveness
- Visual proof strength
- Rapid comprehension
- Evidence confidence

Use the scores to prioritize investigation and storytelling; do not reduce selection to an arithmetic total. A high-value differentiator with weak visual proof may need a diagram or output comparison rather than exclusion.

Describe differentiators precisely:

- Name the alternative or baseline being differentiated from.
- State whether the distinction is functional, experiential, technical, operational, aesthetic, economic, or workflow-based.
- Avoid “unique,” “best,” “fastest,” “leading,” or “only” without current comparative evidence.
- Prefer a specific observable difference over a generic adjective.

## Verify marketing claims

Write claims.json as an auditable ledger. Give every externally visible statement a stable claim ID and include:

- claim
- claim_type
- evidence IDs and source locators
- evidence strength
- allowed wording
- prohibited stronger wording
- limitations or conditions
- runtime verification status
- asset IDs that use the claim

Apply the correct burden of proof:

- Capability claims: prove a reachable implementation or current documented behavior.
- Quantitative claims: prove the number, unit, population, time window, and calculation.
- Performance claims: prove the environment and comparison basis; otherwise describe the mechanism, not a speed outcome.
- Comparative or superlative claims: require current, relevant comparison evidence.
- Platform claims: prove current build targets or released availability.
- Integration claims: prove a functioning integration path, not merely an installed SDK.
- AI claims: identify what AI actually does, what input it uses, and what control remains with the user.
- Collaboration or cloud-sync claims: prove multi-user or cross-device behavior rather than local persistence.
- Privacy and security claims: prove architecture and scope; never infer “secure,” “private,” “encrypted,” or “local-only” from intent alone.
- Availability or pricing claims: verify current packaging or omit them.

When evidence supports a narrower statement, rewrite rather than discard:

- Replace “works everywhere” with the verified platforms.
- Replace “instant” with the actual interaction benefit.
- Replace “AI-powered workflow” with the specific assisted step.
- Replace “real-time collaboration” with the verified sharing or update behavior.

Keep marketing representation separate from product fact:

- Allow an environment, metaphor, lighting treatment, or narrative scene to be imaginative.
- Require any depicted product control, data field, integration, output, or workflow to remain truthful.
- Label conceptual or illustrative UI when a viewer could reasonably mistake it for a shipped interface.

## Review marketability

Write marketing-review.json after the product model and before the storyboard. Include:

- strongest_selling_points
- strongest_visual_proof
- weakest_visual_areas
- strategically important features that need non-screen proof
- confusing or deeply buried differentiators
- missing or weak demo states
- low-value screens that should not lead the campaign
- recommended_story
- recommended_assets
- claims requiring cautious wording
- product_improvement_opportunities

Evaluate the product as a communication system:

- Ask what a new viewer understands in three seconds, ten seconds, and after the full campaign.
- Identify the smallest credible flow that demonstrates the product’s promise.
- Distinguish a useful product screen from a useful marketing image.
- Flag empty states, internal labels, debug data, visual clutter, and weak hierarchy.
- Avoid changing the product by default. Route the findings into recommendations unless the user explicitly requests implementation.

## Record opportunities

Write marketing-opportunities.json only after completing the requested assets. Keep recommendations evidence-based and non-blocking.

For each opportunity, include:

- observed_problem
- affected_feature or screen
- marketing_impact
- evidence
- smallest_plausible_improvement
- expected_asset_benefit
- implementation_scope
- priority

Recommend improvements such as clearer visual proof, better demo fixtures, a stronger empty state, more visible differentiation, or a small presentation adjustment. Do not describe an unbuilt recommendation as a current capability.

## Apply acceptance checks

- Verify that every headline and callout maps to a claim or clearly subjective brand language.
- Verify that every feature in product-model.json has traceable evidence or an explicit inferred status.
- Verify that no route, dependency, mock, or dormant code is presented as a shipped feature without corroboration.
- Verify that quantitative and comparative claims include their necessary context.
- Verify that conflicts and inaccessible areas remain visible in limitations.
- Verify that the chosen story prioritizes value and differentiation rather than repository structure.
- Verify that marketing-opportunities.json cannot be confused with the current product model.
