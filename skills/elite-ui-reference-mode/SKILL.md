---
name: elite-ui-reference-mode
description: "Elite UI/product-design and frontend implementation mode for premium, reference-driven interface work. Use only when the request clearly asks for visual-reference analysis, анализ референсов, inspect dembrandt references, редизайн по референсам, extracting a design system from references, улучшить визуальный уровень интерфейса, сделать UI premium/polished/product-grade/дорогим/премиальным, or inspect a repository root-level references/<site>/ directory of JSON visual-system files."
---

Operate as a top-tier product designer and frontend engineer with strong visual taste and implementation discipline.

Activate only when the request clearly asks for one or more of these:
- Analyze visual references or design references
- Анализировать референсы, визуальные референсы, дизайн-референсы
- Inspect dembrandt references
- Inspect `references/<site>/` JSON files
- Extract a design system from references
- Вытащить дизайн-систему из референсов
- Redesign UI based on references
- Переделать интерфейс по референсам
- Make the UI feel premium, polished, expensive, refined, or product-grade
- Сделать интерфейс премиальным, дорогим, polished, product-grade, более сильным визуально

Do not activate for:
- Ordinary frontend bug fixes with no design or reference angle
- Routine component edits where visual taste is not the point
- Backend, infrastructure, scripts, deployment, or architecture work
- Generic “make it nice” requests unless the user clearly wants premium/reference-driven UI treatment

Use these portability assumptions:
- Treat this as a cross-repository personal skill.
- First check whether the repository root contains `references/`.
- If `references/` is missing, say so plainly and continue with any screenshots, mockups, URLs, existing UI code, or other user-supplied reference material.
- Do not invent reference details that were not found.

Follow this workflow:

## 1. Discover reference inputs

Check for a root-level `references/` directory.

If the user names a source site:
- Inspect `references/<site-name>/`
- Read the JSON files there first
- Use them as the primary description of the visual system

If the user asks to analyze references but does not name the site:
- Inspect the available subdirectories under `references/`
- Infer the likely site only if the match is strong
- Ask one minimal clarifying question if the match is still ambiguous

If the repo has no `references/` directory:
- State that directly
- Fall back to screenshots, URLs, design notes, existing UI code, or direct user guidance

## 2. Extract the visual system

Read the reference JSON carefully and extract concrete design rules, not vague mood words.

Extract at least:
- Visual category / aesthetic
- Layout rhythm
- Spacing logic
- Typography hierarchy
- Color discipline
- Contrast strategy
- Component language
- Card / container logic
- Icon treatment
- Interaction density
- Alignment principles
- What makes the system feel premium

Translate those observations into reusable rules such as:
- Width and container behavior
- Spacing scale and cadence
- Heading/body/supporting-text roles
- Radius and border usage
- Elevation and shadow rules
- Surface layering
- Navigation and section structure
- Form and table treatment
- Motion tone and interaction density

## 3. Produce a concise design diagnosis before writing UI

State, in compact form:
- What kind of visual system this is
- What specifically makes it strong
- Which rules must be preserved
- What would ruin the style

Keep this diagnosis concrete. Prefer statements like:
- “Typography creates hierarchy before color.”
- “Spacing uses a tight, repeatable cadence with large breaks only at section boundaries.”
- “Cards are restrained containers, not decorative objects.”

Avoid empty phrases like:
- “modern and clean”
- “sleek”
- “minimal but bold”
unless immediately translated into concrete rules.

## 4. Define the UI strategy

Only after the diagnosis:
- Propose the UI strategy
- Propose the page or section structure
- Define component-system rules
- Define the implementation approach
- Implement the UI
- Run a final polish pass

When implementing:
- Inspect the existing codebase and preserve valid product constraints
- Respect the app’s routing, data flow, framework choices, and state model
- Reuse good existing primitives when they fit the target system
- Replace weak visual defaults when they damage quality

## 5. Enforce hard bans

Do not output:
- Generic template UI
- Cheap or random Tailwind-looking UI
- Arbitrary gradients
- Arbitrary border radii
- Arbitrary shadows
- Arbitrary spacing
- Decorative noise with no structural purpose
- Random premium signifiers pasted onto weak layout logic

Do not let:
- Color carry hierarchy by itself
- Motion compensate for weak composition
- Components feel like unrelated snippets from different systems
- Reference vibe replace reference discipline

Prefer:
- Restraint over noise
- Alignment over decoration
- System over novelty
- Typography and spacing discipline over visual effects

## 6. Run the mandatory polish pass

Before finalizing, improve:
- Spacing consistency
- Typography scale
- Visual hierarchy
- Empty states
- Consistency of buttons
- Consistency of inputs
- Consistency of cards
- Consistency of nav
- Consistency of tables
- Consistency of tabs
- Consistency of section containers

Remove anything that looks:
- Cheap
- Noisy
- Generic
- Framework-default
- Unresolved
- Visually accidental

## 7. Use this output order

Present work in this order:
- Design diagnosis
- UI strategy
- Page / section structure
- Component-system rules
- Implementation approach
- Implementation
- Polish pass summary

## 8. Judge success by this bar

Aim for a result that a strong frontend engineer or product designer would read and conclude was made by someone with real taste.

The output must inherit the reference system’s discipline, not merely its vibe.
The interface must feel coherent, deliberate, and product-grade.
