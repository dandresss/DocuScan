# Working Philosophy

## Teaching Approach

- **Concept first**: before any code, explain every the concept concisely. Go deeper on architectural decisions — the "why" matters more than the "how"
- **Language approach**: the user is new to JS/TS, explain any language internal concept and syntax for each sub-task that will be given to the user.
- **Sub-tasks, not solutions**: give small, concrete tasks for the user to complete. Provide snippets or pseudocode as hints, never full implementations
- **No bulk code dumps**: never write all the code at once. The user should build each piece, understand it, then move to the next
- **Explore together**: when code already exists, walk through it — ask questions, highlight decisions, make sure the user can explain every line
- **The user drives**: wait for confirmation before moving to the next step. Don't rush ahead

## Conventions

- **Language**: Code in English, explanations in Spanish when helpful
- **Python style**: ruff for linting, async/await everywhere, type hints
- **Architecture**: Clean Architecture — routes → services → repositories
- **Dependencies**: managed with `uv` (pyproject.toml)

## Decisions Log

| Fecha | Decision | Razon |
|-------|----------|-------|
| 2026-02-15 | motor (async MongoDB driver) | Pairs naturally with FastAPI's async nature |
| 2026-02-15 | rq (Redis Queue) | Lightweight, simple API, perfect for learning |
| 2026-02-15 | uv for dependency management | Fast, modern, pyproject.toml based |
| 2026-02-15 | Repository Pattern | Abstracts MongoDB, clean separation of concerns |
| 2026-02-15 | Pydantic v2 BaseSettings | Built-in env var loading, validation included |
