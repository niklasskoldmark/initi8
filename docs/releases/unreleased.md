# Unreleased

## Architecture overview and tests as requirements

- Every project gets an `ARCHITECTURE.md`: purpose, a code map, flows, decisions, cleanup candidates and references. It starts as a skeleton to fill in as the project grows. See [Coding assistants](../../README.md#coding-assistants).
- `AGENTS.md` asks assistants to read `ARCHITECTURE.md` first, and to keep it up to date.
- Tests record what was asked: every behavior a task asks for gets a test named after it. An assistant reads a function's tests before changing it, and never deletes or weakens one to make a change pass.
- Assistants note cleanup candidates in `ARCHITECTURE.md` instead of fixing them mid-task, and suggest a cleanup pass over the whole project now and then.
- initi8 has its own `ARCHITECTURE.md`, with two real cleanup candidates.

Existing projects: the update adds `ARCHITECTURE.md` and changes `AGENTS.md`. Fill in `ARCHITECTURE.md` for your project, or ask an assistant to draft it from the code for you to check.
