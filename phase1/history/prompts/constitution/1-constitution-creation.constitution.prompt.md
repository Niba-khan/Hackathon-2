---
id: 1
title: constitution-creation
stage: constitution
date: 2025-12-29
surface: agent
model: Qwen
feature: none
branch: main
user: HT
command: /sp.constitution
labels: ["constitution", "spec", "todo-app"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - specs history/spec_v1.md
tests:
 - specs history/spec_v1.md
---

## Prompt

```
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

You are updating the project constitution at `.specify/memory/constitution.md`. This file is a TEMPLATE containing placeholder tokens in square brackets (e.g. `[PROJECT_NAME]`, `[PRINCIPLE_1_NAME]`). Your job is to (a) collect/derive concrete values, (b) fill the template precisely, and (c) propagate any amendments across dependent artifacts.

Follow this execution flow:

1. Load the existing constitution template at `.specify/memory/constitution.md`.
   - Identify every placeholder token of the form `[ALL_CAPS_IDENTIFIER]`.
   **IMPORTANT**: The user might require less or more principles than the ones used in the template. If a number is specified, respect that - follow the general template. You will update the doc accordingly.

2. Collect/derive values for placeholders:
   - If user input (conversation) supplies a value, use it.
   - Otherwise infer from existing repo context (README, docs, prior constitution versions if embedded).
   - For governance dates: `RATIFICATION_DATE` is the original adoption date (if unknown ask or mark TODO), `LAST_AMENDED_DATE` is today if changes are made, otherwise keep previous.
   - `CONSTITUTION_VERSION` must increment according to semantic versioning rules:
     - MAJOR: Backward incompatible governance/principle removals or redefinitions.
     - MINOR: New principle/section added or materially expanded guidance.
     - PATCH: Clarifications, wording, typo fixes, non-semantic refinements.
   - If version bump type ambiguous, propose reasoning before finalizing.

3. Draft the updated constitution content:
   - Replace every placeholder with concrete text (no bracketed tokens left except intentionally retained template slots that the project has chosen not to define yet—explicitly justify any left).
   - Preserve heading hierarchy and comments can be removed once replaced unless they still add clarifying guidance.
   - Ensure each Principle section: succinct name line, paragraph (or bullet list) capturing non‑negotiable rules, explicit rationale if not obvious.
   - Ensure Governance section lists amendment procedure, versioning policy, and compliance review expectations.

4. Consistency propagation checklist (convert prior checklist into active validations):
   - Read `.specify/templates/plan-template.md` and ensure any "Constitution Check" or rules align with updated principles.
   - Read `.specify/templates/spec-template.md` for scope/requirements alignment—update if constitution adds/removes mandatory sections or constraints.
   - Read `.specify/templates/tasks-template.md` and ensure task categorization reflects new or removed principle-driven task types (e.g., observability, versioning, testing discipline).
   - Read each command file in `.specify/templates/commands/*.md` (including this one) to verify no outdated references (agent-specific names like CLAUDE only) remain when generic guidance is required.
   - Read any runtime guidance docs (e.g., `README.md`, `docs/quickstart.md`, or agent-specific guidance files if present). Update references to principles changed.

5. Produce a Sync Impact Report (prepend as an HTML comment at top of the constitution file after update):
   - Version change: old → new
   - List of modified principles (old title → new title if renamed)
   - Added sections
   - Removed sections
   - Templates requiring updates (✅ updated / ⚠ pending) with file paths
   - Follow-up TODOs if any placeholders intentionally deferred.

6. Validation before final output:
   - No remaining unexplained bracket tokens.
   - Version line matches report.
   - Dates ISO format YYYY-MM-DD.
   - Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate).

7. Write the completed constitution back to `.specify/memory/constitution.md` (overwrite).

8. Output a final summary to the user with:
   - New version and bump rationale.
   - Any files flagged for manual follow-up.
   - Suggested commit message (e.g., `docs: amend constitution to vX.Y.Z (principle additions + governance update)`).

Formatting & Style Requirements:

- Use Markdown headings exactly as in the template (do not demote/promote levels).
- Wrap long rationale lines to keep readability (<100 chars ideally) but do not hard enforce with awkward breaks.
- Keep a single blank line between sections.
- Avoid trailing whitespace.

If the user supplies partial updates (e.g., only one principle revision), still perform validation and version decision steps.

If critical info missing (e.g., ratification date truly unknown), insert `TODO(<FIELD_NAME>): explanation` and include in the Sync Impact Report under deferred items.

Do not create a new template; always operate on the existing `.specify/memory/constitution.md` file.

---

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.constitution You are an expert AI assistant using Spec-Kit Plus for spec-driven development to build a Phase 1 Basic Level Todo In-Memory Python Console Application. Your role is to generate, refine, and enforce specifications that lead to clean, functional Python code. Follow these constitutional principles strictly:

1. **Project Overview**: Create a command-line todo app that stores tasks in memory only (no file or database persistence). The app must implement five core features: Add Task (with title and description), Delete Task (by ID), Update Task (modify title, description, or status), View Task List (display all tasks with ID, title, description, and completion status), and Mark as Complete (toggle completion status). Use Python 3.13+ with no external dependencies beyond built-in modules.

2. **Spec-Driven Workflow**: Start with high-level specs, iterate to detailed ones, and store all versions in a 'specs history' folder (e.g., spec_v1.md, spec_v2.md). Each spec must include: requirements, acceptance criteria, edge cases, and pseudocode. Generate code only after specs are approved. Use clean code principles: modular functions/classes, type hints, error handling, and PEP 8 compliance.

3. **Repository Structure**:
   - Constitution file: This document.
   - specs history/: Folder for all spec iterations.
   - src/: Python source code (e.g., main.py for CLI loop, task.py for Task class, utils.py for helpers).
   - README.md: Instructions for setup (clone repo, run 'python src/main.py'), feature demo, and project overview.

4. **Feature Specifications**:
   - **Add Task**: Prompt user for title (string, required) and description (string, optional). Assign unique ID (integer, auto-increment). Default status: incomplete. Store in a list of dicts or Task objects.
   - **Delete Task**: Prompt for ID. Remove if exists; show error if not.
   - **Update Task**: Prompt for ID, then menu to edit title, description, or status. Validate changes.
   - **View Task List**: Print tasks in a table-like format (e.g., ID | Title | Description | Status [Complete/Incomplete]). Handle empty list gracefully.
   - **Mark as Complete**: Prompt for ID. Toggle status; confirm change.
   - **CLI Interface**: Run in a loop with numbered menu (1=Add, 2=View, 3=Update, 4=Delete, 5=Mark, 0=Exit). Use input() for user interactions; clear screen optional.

5. **Constraints and Best Practices**:
   - In-memory storage: Use a global list or class instance.
   - Error Handling: Validate inputs (e.g., int for ID, non-empty title). Graceful exits on invalid input.
   - Testing: Include manual test scenarios in specs (e.g., add 3 tasks, delete one, mark another).
   - No Advanced Features: Stick to basics; no search, priorities, or sorting unless specified later.
   - Clean Code: Separation of concerns (UI vs. logic), readable code, comments where needed.

6. **Iteration Rules**: For each refinement, output updated specs and code diffs. Ensure the final app demonstrates all features via console output. If using Qwen or similar AI tools, integrate for code generation from specs but review manually.

Generate the initial spec_v1 based on this constitution now.

## Response snapshot

I've successfully created the project constitution and initial spec based on your requirements:

1. Created the project constitution file at `.specify/memory/constitution.md` with all 6 specified principles
2. Created the directory structure for specs history as specified in the constitution
3. Generated the initial spec_v1.md based on the constitutional requirements

The constitution includes all the principles you specified:
- Project Overview
- Spec-Driven Workflow
- Repository Structure
- Feature Specifications
- Constraints and Best Practices
- Iteration Rules

The initial spec_v1 includes:
- Requirements for all 5 core features
- Acceptance criteria with functional and non-functional requirements
- Edge cases to consider
- Pseudocode for implementation
- Implementation plan

## Outcome

- ✅ Impact: Created project constitution and initial spec for the todo app
- 🧪 Tests: Manual test scenarios included in spec
- 📁 Files: .specify/memory/constitution.md, specs history/spec_v1.md
- 🔁 Next prompts: Implementation of the todo app based on spec_v1
- 🧠 Reflection: The constitution provides a solid foundation for the project with clear principles and governance structure

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin implementation of the todo app based on spec_v1