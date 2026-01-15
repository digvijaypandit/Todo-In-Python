import json
import os
from typing import List, Dict

FILE_NAME = "todos.json"

def load_todos() -> List[Dict]:
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            return []
    except (json.JSONDecodeError, IOError):
        print("Warning: Todo file is corrupted. Starting with empty list.")
        return []


def save_todos(todos: List[Dict]) -> None:
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            json.dump(todos, f, indent=4)
    except IOError:
        print("Failed to save todos.")

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input("\nPress Enter to continue...")


def get_valid_index(max_value: int) -> int | None:
    try:
        value = int(input("Enter todo number (0 = cancel): "))
        if value == 0:
            return None
        if 1 <= value <= max_value:
            return value - 1
        print("Invalid number range.")
        return None
    except ValueError:
        print("Please enter a valid number.")
        return None


def print_header(title: str):
    print("=" * 50)
    print(title.center(50))
    print("=" * 50)

def list_todos(todos: List[Dict]):
    print_header("YOUR TODOS")

    if not todos:
        print("No todos found.")
        return

    for i, todo in enumerate(todos, start=1):
        status = "Done" if todo["done"] else "Pending"
        print(f"{i:>2}. {todo['name']} [{status}]")


def add_todo(todos: List[Dict]):
    print_header("ADD TODO")

    name = input("Enter todo name: ").strip()
    if not name:
        print("Todo name cannot be empty.")
        return

    todos.append({
        "name": name,
        "done": False
    })

    save_todos(todos)
    print("Todo added successfully!")


def update_todo(todos: List[Dict]):
    print_header("UPDATE TODO")

    if not todos:
        print("No todos available.")
        return

    list_todos(todos)
    index = get_valid_index(len(todos))
    if index is None:
        return

    new_name = input("New name (leave empty to keep same): ").strip()
    if new_name:
        todos[index]["name"] = new_name

    mark = input("Mark as done? (y/n): ").lower().strip()
    if mark in ("y", "yes"):
        todos[index]["done"] = True
    elif mark in ("n", "no"):
        todos[index]["done"] = False

    save_todos(todos)
    print("Todo updated successfully!")


def delete_todo(todos: List[Dict]):
    print_header("DELETE TODO")

    if not todos:
        print("No todos available.")
        return

    list_todos(todos)
    index = get_valid_index(len(todos))
    if index is None:
        return

    confirm = input(f"Delete '{todos[index]['name']}'? (y/n): ").lower()
    if confirm != "y":
        print("Delete cancelled.")
        return

    deleted = todos.pop(index)
    save_todos(todos)
    print(f"Deleted: {deleted['name']}")


def delete_all_todos(todos: List[Dict]):
    print_header("DELETE ALL TODOS")

    confirm = input("Are you sure? This cannot be undo (type YES): ")
    if confirm != "YES":
        print("Operation cancelled.")
        return

    todos.clear()
    save_todos(todos)
    print("All todos deleted!")


def toggle_status(todos: List[Dict]):
    print_header("TOGGLE TODO STATUS")

    if not todos:
        print("No todos available.")
        return

    list_todos(todos)
    index = get_valid_index(len(todos))
    if index is None:
        return

    todos[index]["done"] = not todos[index]["done"]
    save_todos(todos)
    print("Status toggled!")


def search_todos(todos: List[Dict]):
    print_header("SEARCH TODOS")

    keyword = input("Enter keyword: ").lower().strip()
    if not keyword:
        print("Empty search keyword.")
        return

    results = [
        (i, t) for i, t in enumerate(todos, start=1)
        if keyword in t["name"].lower()
    ]

    if not results:
        print("No matching todos found.")
        return

    print("\nResults:")
    for idx, todo in results:
        status = "Done" if todo["done"] else "Pending"
        print(f"{idx}. {todo['name']} [{status}]")


def main():
    todos = load_todos()

    while True:
        clear_screen()
        print_header("TODO CLI APPLICATION")

        print("1. View Todos")
        print("2. Add Todo")
        print("3. Update Todo")
        print("4. Delete Todo")
        print("5. Toggle Todo Status")
        print("6. Search Todo")
        print("7. Delete All Todos")
        print("0. Exit")

        choice = input("\nChoose option: ").strip()

        clear_screen()

        match choice:
            case "1":
                list_todos(todos)
            case "2":
                add_todo(todos)
            case "3":
                update_todo(todos)
            case "4":
                delete_todo(todos)
            case "5":
                toggle_status(todos)
            case "6":
                search_todos(todos)
            case "7":
                delete_all_todos(todos)
            case "0":
                print("Goodbye! Your todos are saved.")
                break
            case _:
                print("Invalid option.")

        pause()


if __name__ == "__main__":
    main()
