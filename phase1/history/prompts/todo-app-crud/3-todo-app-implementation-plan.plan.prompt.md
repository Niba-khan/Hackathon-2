---
id: 3
title: todo-app-implementation-plan
stage: plan
date: 2025-12-29
surface: agent
model: Qwen
feature: todo-app-crud
branch: 001-todo-app-crud
user: HT
command: /sp.plan
labels: ["plan", "todo-app", "architecture"]
links:
  spec: specs/001-todo-app-crud/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-todo-app-crud/plan.md
 - specs/001-todo-app-crud/research.md
 - specs/001-todo-app-crud/data-model.md
 - specs/001-todo-app-crud/quickstart.md
 - specs/001-todo-app-crud/contracts/cli-contract.md
tests:
 - specs/001-todo-app-crud/research.md
---

## Prompt

```
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

1. **Setup**: Run `.specify/scripts/powershell/setup-plan.ps1 -Json` from repo root and parse JSON for FEATURE_SPEC, IMPL_PLAN, SPECS_DIR, BRANCH. For single quotes in args like "I'm Groot", use escape syntax: e.g 'I'\''m Groot' (or double-quote if possible: "I'm Groot").

2. **Load context**: Read FEATURE_SPEC and `.specify/memory/constitution.md`. Load IMPL_PLAN template (already copied).

3. **Execute plan workflow**: Follow the structure in IMPL_PLAN template to:
   - Fill Technical Context (mark unknowns as "NEEDS CLARIFICATION")
   - Fill Constitution Check section from constitution
   - Evaluate gates (ERROR if violations unjustified)
   - Phase 0: Generate research.md (resolve all NEEDS CLARIFICATION)
   - Phase 1: Generate data-model.md, contracts/, quickstart.md
   - Phase 1: Update agent context by running the agent script
   - Re-evaluate Constitution Check post-design

4. **Stop and report**: Command ends after Phase 2 planning. Report branch, IMPL_PLAN path, and generated artifacts.

## Phases

### Phase 0: Outline & Research

1. **Extract unknowns from Technical Context** above:
   - For each NEEDS CLARIFICATION → research task
   - For each dependency → best practices task
   - For each integration → patterns task

2. **Generate and dispatch research agents**:

   ```text
   For each unknown in Technical Context:
     Task: "Research {unknown} for {feature context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. **Consolidate findings** in `research.md` using format:
   - Decision: [what was chosen]
   - Rationale: [why chosen]
   - Alternatives considered: [what else evaluated]

**Output**: research.md with all NEEDS CLARIFICATION resolved

### Phase 1: Design & Contracts

**Prerequisites:** `research.md` complete

1. **Extract entities from feature spec** → `data-model.md`:
   - Entity name, fields, relationships
   - Validation rules from requirements
   - State transitions if applicable

2. **Generate API contracts** from functional requirements:
   - For each user action → endpoint
   - Use standard REST/GraphQL patterns
   - Output OpenAPI/GraphQL schema to `/contracts/`

3. **Agent context update**:
   - Run `.specify/scripts/powershell/update-agent-context.ps1 -AgentType qwen`
   - These scripts detect which AI agent is in use
   - Update the appropriate agent-specific context file
   - Add only new technology from current plan
   - Preserve manual additions between markers

**Output**: data-model.md, /contracts/*, quickstart.md, agent-specific file

## Key rules

- Use absolute paths
- ERROR on gate failures or unresolved clarifications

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


/sp.plan Create: project architecture sketch, folder/file structure, class/module breakdown, execution flow diagram (text-based), and step-by-step implementation phases.
Decisions needing documentation: list key design choices with options and tradeoffs (e.g., storage structure: list of dicts vs. Task class vs. dataclass; ID generation: incremental int vs. UUID; CLI framework: simple loop vs. cmd module).
Testing strategy: manual console-based validation checks mapped directly to success criteria and acceptance tests for each of the 5 features, including edge cases (empty list, invalid ID, non-numeric input, empty title).
Technical details:

Use spec-driven iterative approach: start from constitution → current specify → generate detailed specs → implement → refine → repeat until all success criteria met
Separate concerns strictly: UI (CLI menu & input/output) in main.py, core logic (task management) in a separate module/class, storage in-memory only
Implement in phases:
Setup project structure and basic CLI loop skeleton
Implement Task model and in-memory storage
Add "View" and "Add" features with full input validation
Implement "Update" and "Mark Complete"
Implement "Delete"
Polish display formatting, error messages, and final manual testing

Use Python built-ins only (no external libs); prefer type hints, meaningful names, small functions
Document each phase completion in specs history with updated spec file and code snapshot
Final validation: run full demo flow covering all 5 features + edge cases before submission

## Response snapshot

I've successfully created the implementation plan for the Todo In-Memory Python Console App with the following artifacts:

1. Updated the implementation plan (plan.md) with project details, technical context, and structure
2. Created research.md documenting key decisions:
   - Storage structure: Task class with in-memory list
   - ID generation: Auto-incrementing integers
   - CLI framework: Simple loop with input/print
   - Error handling strategy
   - Input validation approach
3. Created data-model.md defining the Task entity and TaskList collection
4. Created quickstart.md with setup and usage instructions
5. Created contracts/cli-contract.md defining the CLI interface contract

The plan follows the constitution principles and addresses all requirements from the feature specification. The architecture separates concerns between UI (main.py), business logic (task.py), and utilities (utils.py). The implementation will follow the spec-driven iterative approach as required.

## Outcome

- ✅ Impact: Created comprehensive implementation plan with all required artifacts
- 🧪 Tests: Manual console-based validation strategy documented
- 📁 Files: plan.md, research.md, data-model.md, quickstart.md, contracts/cli-contract.md
- 🔁 Next prompts: Ready for /sp.tasks to break the plan into specific tasks
- 🧠 Reflection: The plan provides a clear roadmap for implementation with proper separation of concerns

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin task breakdown with /sp.tasks