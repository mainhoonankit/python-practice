"""A small JSON-backed task tracker starter."""

import argparse
import json
from pathlib import Path

DATA_FILE = Path("tasks.json")


def load_tasks() -> list[dict[str, object]]:
    if not DATA_FILE.exists():
        return []
    try:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise RuntimeError(f"could not read {DATA_FILE}: {error}") from error
    if not isinstance(data, list):
        raise RuntimeError(f"{DATA_FILE} must contain a JSON list")
    return data


def save_tasks(tasks: list[dict[str, object]]) -> None:
    DATA_FILE.write_text(json.dumps(tasks, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="add a task")
    add_parser.add_argument("title")

    subparsers.add_parser("list", help="list tasks")
    args = parser.parse_args()

    try:
        tasks = load_tasks()
        if args.command == "add":
            title = args.title.strip()
            if not title:
                parser.error("task title cannot be empty")
            tasks.append({"title": title, "done": False})
            save_tasks(tasks)
            print(f"Added task: {title}")
        else:
            if not tasks:
                print("No tasks yet.")
            for number, task in enumerate(tasks, start=1):
                marker = "x" if task.get("done") else " "
                print(f"{number}. [{marker}] {task.get('title', '')}")
    except (OSError, RuntimeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
