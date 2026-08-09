# Screenshot Acquisition

Use this reference when a campaign needs trustworthy product UI, a credible demo state, or a documented fallback when live capture is not possible. Treat acquisition as evidence collection: preserve what the product actually does, keep private data out, and disclose where every screen came from.

## Table of contents

- [Operating rules](#operating-rules)
- [Discover the runnable surface](#discover-the-runnable-surface)
- [Choose the capture source and mode](#choose-the-capture-source-and-mode)
- [Launch safely](#launch-safely)
- [Explore before capturing](#explore-before-capturing)
- [Build a credible demo state](#build-a-credible-demo-state)
- [Run the privacy gate](#run-the-privacy-gate)
- [Capture source images](#capture-source-images)
- [Compare existing and live screenshots](#compare-existing-and-live-screenshots)
- [Recover when live capture fails](#recover-when-live-capture-fails)
- [Record acquisition provenance](#record-acquisition-provenance)
- [Clean up and hand off](#clean-up-and-hand-off)

## Operating rules

1. Prefer real, current product UI whenever the repository exposes a runnable interface.
2. Acquire screenshots without asking the user to capture each screen when available automation can do it safely.
3. Keep marketing representation separate from actual product UI. Never generate or redraw a screen and present it as a real capture.
4. Use the strongest currently available browser, Playwright, desktop-automation, or equivalent capability. Do not bind the workflow to one permanent tool.
5. Obey repository instructions, especially launch, test-data, sandbox, and cleanup rules.
6. Never change production data, production configuration, or a real user account to create a marketing state.
7. Record `capture_mode` and source provenance. Never label an existing repository image as live-captured.
8. Keep raw captures outside the stable showcase package until privacy and product-accuracy checks pass.

## Discover the runnable surface

Inspect the repository before launching anything. Look for:

- `AGENTS.md`, contributor instructions, and environment-specific guidance;
- package scripts, task runners, workspace manifests, and lockfiles;
- application entry points, routes, pages, navigation, and desktop/mobile targets;
- Playwright, Cypress, integration tests, fixtures, seeds, demo flags, and mock adapters;
- authentication, guest mode, onboarding, feature flags, and local persistence;
- Docker, CI, development containers, and documented readiness checks;
- PWA, mobile, desktop, and native configuration;
- existing screenshots, storybooks, design previews, and marketing folders;
- historical screenshots or release notes when the current app cannot run.

Build a short capture plan before launching:

```json
{
  "surfaces": ["web"],
  "launch_candidate": "documented development script",
  "readiness_signal": "successful health or page response",
  "demo_state_candidate": "existing E2E fixture",
  "priority_flows": ["core workflow", "strongest differentiator"],
  "capture_risks": ["authentication", "personal profile data"]
}
```

Treat README content as a clue, not final proof. When launch instructions conflict with implemented scripts or tests, prefer the current implementation and record the discrepancy.

## Choose the capture source and mode

Use these stable `capture_mode` values in campaign metadata:

| Value | Meaning |
| --- | --- |
| `live` | Capture the actual running product from the analyzed source revision. |
| `existing` | Use only repository-owned or otherwise authorized existing images. |
| `mixed` | Use both live captures and authorized existing images in the campaign. |
| `not_applicable` | The product or chosen concept does not require product UI. |
| `unavailable` | No trustworthy UI source could be acquired; do not imply otherwise. |

Keep acquisition mode distinct from render mode. A live screenshot used in a `HYBRID` composition still has `capture_mode: "live"`; `HYBRID` describes asset production, not screenshot provenance.

Assign a source ID to each accepted screenshot. Let each final asset reference the source IDs it uses. This supports later product-accuracy and privacy audits.

## Launch safely

Launch only after understanding the expected process and state boundary.

1. Prefer the repository's documented, already-installed workflow.
2. Reuse an existing E2E or preview setup when it represents the real UI faithfully.
3. Keep servers out of blocking foreground sessions. Track the launched process, port, and cleanup method.
4. Wait for an explicit readiness signal rather than a fixed sleep.
5. Verify the page or window is the intended app before injecting state or interacting.
6. Use an isolated local profile, temporary database, test tenant, or equivalent boundary.
7. Avoid dependency, configuration, or schema changes merely to obtain screenshots. Escalate only when the user has authorized product changes.
8. Stop only the verified process started for capture; do not terminate unrelated services.

If the app requires credentials, prefer an existing documented demo account, guest mode, or test-auth seam. Never request, expose, or persist a production secret for marketing capture.

For native or desktop products, use current desktop automation when available. If a native surface cannot be captured reliably, inspect whether the same UI has a supported web preview, test harness, or existing product-owned screenshot before declaring failure.

## Explore before capturing

Do not capture the first visible page and assume it is representative. Explore enough of the product to understand its visual proof.

1. Map the primary user journey and the strongest repository-verified differentiator.
2. Traverse the relevant routes, dialogs, panels, states, and responsive modes.
3. Note which screen proves each storyboard claim.
4. Reject debug panels, broken loading states, stale feature flags, and irrelevant settings pages.
5. Identify transitions that require a before/after pair or a sequence rather than one screen.
6. Check whether a chart, timeline, canvas, code editor, game scene, or other dynamic surface needs time to settle.
7. Capture a small source set with useful variation; avoid dozens of nearly identical frames.

Use semantic navigation and stable test identifiers when available. Prefer deterministic waits for content, data, or animation completion. Hide automation cursors, focus rings, tooltips, or browser artifacts unless they communicate a real interaction.

## Build a credible demo state

Prefer demo-state sources in this order, stopping at the first safe and adequate option:

1. Existing product demo mode or guest mode.
2. Existing fixtures, seed data, Storybook stories, or E2E setup.
3. A repository-supported test mode or mock adapter.
4. Isolated local storage, IndexedDB, or local-backend state using the application's real schema.
5. A temporary test account in a non-production environment.
6. A reversible, isolated local fixture created only for this capture run.

Build state that is:

- credible for the target user and product category;
- representative of real supported workflows;
- visually useful without becoming implausibly perfect;
- internally consistent across screens and assets;
- traceable to a fixture, documented behavior, or repository evidence;
- disposable after acquisition.

Avoid empty accounts, blank charts, zero-everything dashboards, uniform placeholder text, obviously fake extreme values, debug records, and production-derived personal data.

Do not invent a feature through demo data. A populated integration panel does not prove an integration exists. A fabricated collaboration avatar row does not prove multiplayer or team support. Keep the state within claims verified from source.

Record `demo_state.source`, `demo_state.environment`, and whether cleanup completed. If direct storage injection is necessary, use only known application keys and structures; do not guess at persistence formats.

## Run the privacy gate

Apply privacy review at three points: before capture, on each raw capture, and after final composition.

Check visible and embedded content for:

- email addresses, usernames, real names, personal photos, and account IDs;
- phone numbers, physical addresses, calendars, messages, and contact lists;
- API keys, tokens, credentials, recovery codes, cookies, and authorization headers;
- private repository names, internal URLs, branch names, issue titles, and commit data;
- customer data, confidential company information, unreleased roadmap items, and proprietary datasets;
- notifications, browser tabs, bookmarks, extensions, desktop chrome, and system tray content;
- QR codes, barcodes, metadata, filenames, or logs that can encode sensitive values.

Prefer a sanitized demo account or synthetic fixture over post-capture masking. When masking is necessary:

1. Replace the sensitive region completely; do not use weak blur for secrets.
2. Preserve the screen's product structure and avoid implying unsupported content.
3. Re-run OCR and visual inspection on the edited result.
4. Keep the unsafe raw capture in temporary storage only, never in `showcase/`.
5. Delete or securely exclude unsafe temporary captures after approved outputs exist.

Never print secret values while inspecting configuration. Check existence only. Treat automated OCR or secret scanning as assistance, not proof of safety; always perform visual review.

## Capture source images

Capture clean masters suitable for later recomposition:

- use a stable viewport or window appropriate to the product surface;
- keep text and product controls legible at intended placement size;
- wait for fonts, images, charts, data, and animations to finish rendering;
- avoid unintended scrollbars, selection highlights, caret states, or hover-only clutter;
- include browser or device chrome only when it adds product context;
- preserve an uncropped source when a later platform crop may need more visual area;
- capture alternate states only when they prove distinct storyboard messages;
- name raw sources by screen and state, not by final campaign order.

Do not hard-code platform dimensions in this reference. When a platform requires current exact dimensions, retrieve the latest official specification at execution time, record the authoritative source and verification date, and validate against it. If the specification cannot be verified, mark it unverified and do not claim platform compliance.

Capture mobile and desktop layouts from their real responsive or native state when possible. Do not simulate a mobile product by squeezing a desktop canvas or fabricate a desktop layout from a mobile screen.

## Compare existing and live screenshots

When both sources exist, score them against the campaign need:

| Criterion | Question |
| --- | --- |
| Currency | Does the image match the analyzed revision and current labels? |
| Authenticity | Is it demonstrably the real product UI? |
| State quality | Does it contain credible, representative data? |
| Legibility | Will important UI remain readable in the planned composition? |
| Coverage | Does it prove the storyboard feature or value? |
| Privacy | Is it free of personal, secret, or confidential data? |
| Editability | Can it be cropped or composited without damaging the proof? |
| Brand fit | Does it reflect the current theme and product identity? |

Use the stronger source per asset; a campaign may legitimately be `mixed`. Do not prefer live capture merely because it is newer if it shows a broken or empty state. Do not prefer a polished existing image if its UI no longer matches the product.

## Recover when live capture fails

Do not stop at the first launch failure. Diagnose in this order:

1. Re-read repository instructions and package scripts.
2. Inspect CI, E2E, Docker, test, and preview configuration for the supported launch path.
3. Check prerequisites and readiness signals without changing production configuration.
4. Try an existing test harness, story, demo build, or supported alternate surface.
5. Inspect current repository screenshots and product-owned promotional images.
6. Inspect historical screenshots only if their age and version can be disclosed.
7. Produce non-UI-led assets when the story can remain accurate without a screen.

Choose one explicit outcome:

- Set `capture_mode: "existing"` and cite each authorized source.
- Set `capture_mode: "mixed"` when only some screens are live.
- Set `capture_mode: "not_applicable"` when the selected campaign intentionally needs no UI proof.
- Set `capture_mode: "unavailable"`, omit false UI proof, and report the limitation.

Never reconstruct a screen from memory, code fragments, or a generated image and label it a capture. A stylized conceptual scene may still be used if clearly represented as marketing art and if no unsupported product fact appears.

## Record acquisition provenance

Keep a machine-readable capture record in the run workspace. In `showcase/campaign.json`, keep `capture_mode` top-level and store its supporting record under `capture_provenance`:

```json
{
  "capture_mode": "mixed",
  "capture_provenance": {
    "source_revision": "commit-or-version-if-known",
    "demo_state": {
      "source": "existing_e2e_fixture",
      "environment": "isolated_local",
      "production_data_used": false,
      "cleanup_status": "complete"
    },
    "sources": [
      {
        "id": "capture-dashboard-ready",
        "kind": "live",
        "surface": "web",
        "screen": "dashboard",
        "state": "representative populated state",
        "retention": "temporary_not_packaged",
        "captured_at": "RFC-3339 timestamp",
        "privacy_status": "passed",
        "notes": []
      },
      {
        "id": "existing-editor",
        "kind": "existing",
        "surface": "desktop",
        "screen": "editor",
        "source_path": "repository-relative path",
        "source_version": "release or commit if known",
        "privacy_status": "passed",
        "notes": ["Live desktop automation unavailable"]
      }
    ],
    "limitations": []
  }
}
```

Use repository-relative paths for retained repository sources in stable artifacts. For discarded live captures, omit `source_path` and retain the source ID, state, privacy result, and retention status. Do not serialize absolute local paths, temporary credentials, browser profiles, or machine-specific URLs into the showcase package.

## Clean up and hand off

Before acquisition is considered complete:

- verify every accepted source has a source ID and privacy status;
- verify each storyboard asset that claims UI proof points to a real accepted source;
- remove rejected or unsafe captures from the stable output;
- stop verified capture processes and close temporary sessions;
- reset or delete reversible demo state without touching unrelated user data;
- preserve only safe raw sources that are needed for reproducible regeneration;
- report capture limitations, fallbacks, and unverified platform specifications;
- pass the accepted sources and provenance record to product-accuracy and visual QA.

Treat acquisition as failed—not merely incomplete—if the only available screen contains a secret, cannot be tied to the product, or contradicts the current implementation. Continue the campaign with an honest non-UI concept or request the minimum missing authority rather than publishing unreliable evidence.
