# Unreleased

## A shorter README, and lessons learned

- initi8's README is about 700 lines shorter. The diagrams of how a project fits together moved to [ARCHITECTURE.md](../../ARCHITECTURE.md), next to a new diagram of initi8's own parts. The TODO list and the notes on the bigger ideas moved to [ROADMAP.md](../../ROADMAP.md).
- `ARCHITECTURE.md` gets a Lessons learned list: mistakes that got past the checks once, what to do instead, and the test that guards it now. initi8's has ten from its own history.
- `AGENTS.md` asks assistants to turn a mistake into a guard: a test if one can catch it, otherwise a line under Lessons learned.
- A project's `ARCHITECTURE.md` starts with a Mermaid diagram to replace with the real parts, and an empty Lessons learned table.
- A test checks every link between the README, `ARCHITECTURE.md`, `ROADMAP.md` and `AGENTS.md`, headings included. CI renders the diagrams in all three files.
- `wait_for_ci.sh` takes the run's URL from the same list it finds the run in. Asking for it separately could fail right after GitHub created the run.

Existing projects: the update changes `AGENTS.md`, `ARCHITECTURE.md` and `wait_for_ci.sh`. If you filled in `ARCHITECTURE.md`, check the merge.
