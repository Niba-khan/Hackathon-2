"""
Todo In-Memory Python Console App
Main module containing the CLI interface and menu loop
"""

import sys
import time
from task import TaskList
from utils import display_tasks_table, get_valid_input, display_menu

# ===== ANSI COLORS =====
RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[96m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"


# ===== UI HELPERS =====
def clear_screen():
    print("\033c", end="")


def center_text(text, width=70):
    return text.center(width)


def vertical_center(lines=5):
    print("\n" * lines)


def loading_animation(text="Starting Todo App", duration=1.5):
    for _ in range(3):
        print(f"{CYAN}{text}.{RESET}", end="\r")
        time.sleep(duration / 3)
        print(f"{CYAN}{text}..{RESET}", end="\r")
        time.sleep(duration / 3)
        print(f"{CYAN}{text}...{RESET}", end="\r")
        time.sleep(duration / 3)
    print(" " * 50, end="\r")


def welcome_screen():
    clear_screen()
    vertical_center(6)

    print(f"{BOLD}{MAGENTA}{center_text('📝 TODO CONSOLE APPLICATION 📝')}{RESET}")
    print(f"{CYAN}{center_text('══════════════════════════════════════')}{RESET}")
    print(f"{GREEN}{center_text('Organize • Focus • Achieve ✨')}{RESET}")
    print(f"{YELLOW}{center_text('Simple | Fast | In-Memory')}{RESET}")

    print()
    loading_animation()
    time.sleep(0.3)
    clear_screen()


# ===== MAIN APP =====
def main():
    welcome_screen()
    print(f"{GREEN}👋 Welcome! Your Todo App is ready 🚀{RESET}\n")

    task_list = TaskList()

    while True:
        print(f"{CYAN}📌 Main Menu{RESET}")
        display_menu()

        choice = input("👉 Enter your choice: ").strip()

        if choice == '1':
            add_task_ui(task_list)
        elif choice == '2':
            view_tasks_ui(task_list)
        elif choice == '3':
            update_task_ui(task_list)
        elif choice == '4':
            delete_task_ui(task_list)
        elif choice == '5':
            mark_task_complete_ui(task_list)
        elif choice == '0':
            print(f"\n{GREEN}👋 Goodbye! Stay productive 🌟{RESET}")
            sys.exit(0)
        else:
            print(f"{RED}❌ Invalid choice. Please select between 0–5.{RESET}")


# ===== UI FUNCTIONS =====
def add_task_ui(task_list):
    print(f"\n{BLUE}➕ Add New Task{RESET}")
    print(f"{CYAN}{'-'*40}{RESET}")

    title = get_valid_input(
        "🖊️  Task title (1–200 chars): ",
        lambda x: 1 <= len(x) <= 200,
        "❌ Title must be between 1 and 200 characters."
    )

    description = input("📝 Task description (optional): ").strip()
    if len(description) > 1000:
        print(f"{RED}❌ Description too long (max 1000 chars).{RESET}")
        return

    task = task_list.add_task(title, description)
    print(f"{GREEN}✅ Task added successfully! 🆔 ID: {task.id}{RESET}")


def view_tasks_ui(task_list):
    print(f"\n{BLUE}📋 Your Todo Tasks{RESET}")
    print(f"{CYAN}{'-'*40}{RESET}")

    tasks = task_list.get_all_tasks()
    if not tasks:
        print(f"{YELLOW}⚠️ No tasks found. Start by adding one!{RESET}")
        return

    display_tasks_table(tasks)


def update_task_ui(task_list):
    print(f"\n{YELLOW}✏️ Update Task{RESET}")
    print(f"{CYAN}{'-'*40}{RESET}")

    if not task_list.tasks:
        print(f"{YELLOW}⚠️ No tasks available to update.{RESET}")
        return

    try:
        task_id = int(input("🔢 Enter task ID: "))
    except ValueError:
        print(f"{RED}❌ Invalid task ID.{RESET}")
        return

    task = task_list.get_task(task_id)
    if not task:
        print(f"{RED}❌ Task not found.{RESET}")
        return

    print(f"\n📌 Selected Task: {BOLD}{task.title}{RESET}")
    print("1️⃣ Update Title 📝")
    print("2️⃣ Update Description 📄")
    print("3️⃣ Toggle Status 🔁")

    choice = input("👉 Choose option (1–3): ").strip()

    if choice == '1':
        new_title = get_valid_input(
            "🖊️  New title: ",
            lambda x: 1 <= len(x) <= 200,
            "❌ Invalid title length."
        )
        task_list.update_task(task_id, title=new_title)
    elif choice == '2':
        new_description = input("📝 New description: ").strip()
        if len(new_description) > 1000:
            print(f"{RED}❌ Description too long.{RESET}")
            return
        task_list.update_task(task_id, description=new_description)
    elif choice == '3':
        task_list.toggle_task_status(task_id)
    else:
        print(f"{RED}❌ Invalid option.{RESET}")
        return

    print(f"{GREEN}✅ Task updated successfully 🎉{RESET}")


def delete_task_ui(task_list):
    print(f"\n{RED}🗑️ Delete Task{RESET}")
    print(f"{CYAN}{'-'*40}{RESET}")

    if not task_list.tasks:
        print(f"{YELLOW}⚠️ No tasks available.{RESET}")
        return

    try:
        task_id = int(input("🔢 Enter task ID: "))
    except ValueError:
        print(f"{RED}❌ Invalid task ID.{RESET}")
        return

    task = task_list.get_task(task_id)
    if not task:
        print(f"{RED}❌ Task not found.{RESET}")
        return

    confirm = input(f"⚠️ Are you sure to delete '{task.title}'? (y/N): ").lower()
    if confirm in ['y', 'yes']:
        task_list.delete_task(task_id)
        print(f"{GREEN}✅ Task deleted successfully 🧹{RESET}")
    else:
        print(f"{YELLOW}❎ Deletion cancelled.{RESET}")


def mark_task_complete_ui(task_list):
    print(f"\n{CYAN}🔁 Toggle Task Status{RESET}")
    print(f"{CYAN}{'-'*40}{RESET}")

    if not task_list.tasks:
        print(f"{YELLOW}⚠️ No tasks available.{RESET}")
        return

    try:
        task_id = int(input("🔢 Enter task ID: "))
    except ValueError:
        print(f"{RED}❌ Invalid task ID.{RESET}")
        return

    task = task_list.get_task(task_id)
    if not task:
        print(f"{RED}❌ Task not found.{RESET}")
        return

    task_list.toggle_task_status(task_id)
    status = "✅ Complete" if task.completed else "❌ Incomplete"
    print(f"{GREEN}🎯 Task status updated → {status}{RESET}")


if __name__ == "__main__":
    main()
