import re
from todo_manager import TodoManager

manager = TodoManager()

HELP_TEXT = (
    "Commands:\n"
    "  add <task>            Add a todo item (e.g. add Buy milk)\n"
    "  show | list           Show all todos\n"
    "  done|mark|complete n  Mark todo n as done\n"
    "  delete|remove|rm n    Delete todo n\n"
    "  help                  Show this message\n"
)


def parse_command(command: str) -> str:
    """Parse a user command and operate on the shared TodoManager.

    Returns a user-facing string (success, help, or error message).
    """
    if not command or not command.strip():
        return "Please enter a command (type 'help' for usage)."

    raw = command.strip()
    lower = raw.lower()

    # Help
    if lower in ("help", "?"):
        return HELP_TEXT

    # add <task>  (supports `add: task` or `add - task`)
    m = re.match(r'^\s*add(?:\s*[:\-]?\s*)(.+)$', raw, flags=re.I)
    if m:
        task = m.group(1).strip()
        if not task:
            return "Usage: add <task> — provide a non-empty task."
        manager.add_todo(task)
        return f"Added todo: {task}"

    # show / list
    if re.match(r'^\s*(show|list)\s*$', lower):
        return manager.view_todos()

    # done / mark / complete <n>
    m = re.match(r'^\s*(?:done|mark|complete)\s+(\d+)\s*$', lower)
    if m:
        index = int(m.group(1))
        res = manager.mark_done(index)
        return res if res else f"Marked todo {index} as done"

    # delete / remove / rm <n>
    m = re.match(r'^\s*(?:delete|remove|rm)\s+(\d+)\s*$', lower)
    if m:
        index = int(m.group(1))
        res = manager.delete_todo(index)
        return res if res else f"Deleted todo {index}"

    # Helpful guidance for partially-formed commands
    if re.search(r'\badd\b', lower):
        return "Usage: add <task> — e.g. add Buy milk"
    if re.search(r'\b(done|mark|complete)\b', lower) and not re.search(r'\d+', lower):
        return "Usage: done <number> — specify the todo index, e.g. done 1"
    if re.search(r'\b(delete|remove|rm)\b', lower) and not re.search(r'\d+', lower):
        return "Usage: delete <number> — specify the todo index, e.g. delete 2"

    return "Unknown command. Type 'help' for a list of supported commands."

if __name__ == "__main__":
    """Tiny CLI to exercise parse_command() directly.

    Usage: python ai_agent.py
    """
    print("Todo AI agent — CLI demo (type 'exit' or blank line to quit)\n")
    print("Examples: add Buy milk | show | done 1 | delete 2\n")
    try:
        while True:
            try:
                cmd = input("ai> ").strip()
            except (EOFError, KeyboardInterrupt):
                print()
                break
            if not cmd or cmd.lower() in ("exit", "quit"):
                break
            try:
                out = parse_command(cmd)
            except Exception as e:
                out = f"Error: {e}"
            print(out if out is not None else "(done)")
    finally:
        print("Goodbye.")