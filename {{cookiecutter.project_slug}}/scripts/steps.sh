# shellcheck shell=bash
# Runs commands one by one, and stops at the first one that fails.
# Then it says which step failed, and lists the steps it didn't run.
# Usage, in a script: source scripts/steps.sh, then run_steps 'command 1' 'command 2' ...
# Each command runs in the script's own shell, so a variable set in one step is there in the next.

run_steps() {
  local total=$# i=0 cmd
  for cmd in "$@"; do
    i=$((i + 1))
    printf '\033[36m[%d/%d]\033[0m %s\n' "$i" "$total" "$cmd"
    if ! eval "$cmd"; then
      printf '\033[31mStep %d failed:\033[0m %s\n' "$i" "$cmd" >&2
      if [ "$i" -lt "$total" ]; then
        printf '\033[33mNot run:\033[0m\n' >&2
        shift "$i"
        printf '  %s\n' "$@" >&2
      fi
      return 1
    fi
  done
  printf '\033[32mAll %d steps done.\033[0m\n' "$total"
}
