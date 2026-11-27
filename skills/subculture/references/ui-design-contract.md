# Design UI before delegation

Apply to user-facing frontend changes. The curator resolves the interaction and design intent
before implementation. For a small change, a few concrete sentences in the brief are enough;
a larger surface needs a fuller design. Do not turn this into a separate approval ceremony.

The purpose is a considered interface on the first implementation, not passing a visual inspection.
Do not require manual UI checks, image/screenshot inspection, visual comparison or browser opening
for acceptance. Existing automated behavior/accessibility tests and code inspection are appropriate.

## Ground the design in this product

Inspect the nearest relevant components, tokens, layout conventions and repository-local design
instructions. Use an applicable local UI/design skill if available; otherwise derive the conventions
from the code. Do not import a generic dashboard/card aesthetic or a global design system merely
because a skill suggests it. Honor the user's chosen product style.

When a suitable existing interaction exists, name its complete composition as the example:
structure, layout/styles and actual controls, with the relevant behavior. A generic container or
modal primitive alone does not specify the finished interface. Reuse that composition where it fits
and explain the consequential departures in the existing design section.

Lock the structural decisions that would produce materially different interfaces. Let the worker
make small implementation choices within that design, rather than specifying every CSS declaration.

Include a UI_DESIGN section describing the applicable points:
- User intent: what the person is doing and the primary action.
- Existing pattern: verified component/token/layout examples to reuse, with a path or symbol.
  When shared behavior or parity is required, name the owning composition/controller or interaction
  policy and the permitted adapter/extension boundary. Similar appearance does not establish shared
  composer, transcript or scroll behavior. If no existing pattern fits, explain the extension and why.
- Hierarchy and placement: what is primary, secondary, contextual or hidden until needed; how the
  feature fits neighboring controls and the normal user flow.
- Layout: grouping, density, alignment, spacing, sizing/overflow and responsive behavior grounded
  in existing tokens. Do not invent pixel values without a product reason.
- States: relevant loading/streaming, empty, error, disabled, long-content and keyboard/focus cases.
  For a submitted action, say how the user knows it succeeded and what they can do next.
  If secondary work continues, its pending state must not make a completed primary action look
  unfinished or block an otherwise available exit. Use the product's existing completion pattern.
- Restraint: specific anti-patterns to avoid for this task, such as a redundant modal, duplicate
  action, excessive chrome or color that competes with the primary content.
- Rationale: concise reasons for the consequential choices.

This is design reasoning, not a requirement to emit eight mandatory headings for a one-button fix.
"Make it polished", "follow best practices" or a skill name alone is not a design contract.
"Must use eight-pixel spacing" without establishing the repo's convention is not one either.

## Example

A context-usage indicator should sit beside the existing editor settings, subordinate to Send.
Reuse the existing icon-button and anchored details pattern; show unavailable as an em dash, not
zero. Keep the trigger width stable across states so the settings do not jump. Details belong in
the existing lightweight disclosure, not a new card occupying editor space. On narrow layouts,
preserve Send and use the established overflow behavior for secondary settings. Keyboard activation
and dismiss/focus return follow the same disclosure component. Use existing muted and warning
tokens only for their existing meanings.

Those choices describe the product result without requiring a picture or dictating unrelated CSS.

## Worker and curator responsibilities

The worker reads the named pattern and design instructions when not already loaded, then implements
the agreed hierarchy, states and composition. If the repo makes a locked design infeasible, explain
the specific conflict; do not silently substitute the easiest component layout.

The curator checks code against that design: component reuse, token use, grouping, state transitions,
responsive constraints and focus semantics, with relevant automated tests where useful.
For required shared behavior, verify the implementation uses the agreed owner and preserves its
interaction policy rather than recreating an independent copy behind familiar-looking controls.
Passing unit tests alone does not demonstrate design fidelity; inspect the actual UI implementation.
No image, manual walkthrough or subjective visual approval is an additional completion gate.
