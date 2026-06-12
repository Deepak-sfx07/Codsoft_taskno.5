import json
import os
from datetime import datetime

DATA_FILE = "tasks.json"

# ── helpers ──────────────────────────────────────────────────────────────────

def load_tasks():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)

def next_id(tasks):
    return max((t["id"] for t in tasks), default=0) + 1

def print_banner():
    print("\n" + "=" * 45)
    print("         ✅  TO-DO LIST APPLICATION")
    print("=" * 45)

def priority_label(p):
    return {"high": "🔴 High", "medium": "🟡 Medium", "low": "🟢 Low"}.get(p, p)

def print_tasks(tasks):
    if not tasks:
        print("\n  No tasks found.\n")
        return
    print(f"\n  {'ID':<4} {'Status':<10} {'Priority':<12} {'Task':<30} {'Added'}")
    print("  " + "-" * 70)
    for t in tasks:
        status = "✅ Done  " if t["done"] else "⏳ Pending"
        title  = t["title"][:28] + ".." if len(t["title"]) > 30 else t["title"]
        print(f"  {t['id']:<4} {status:<10} {priority_label(t['priority']):<14} {title:<30} {t['created']}")
    print()

# ── actions ──────────────────────────────────────────────────────────────────

def add_task(tasks):
    title = input("  Task title: ").strip()
    if not title:
        print("  ⚠️  Title cannot be empty.")
        return
    print("  Priority — (1) High  (2) Medium  (3) Low")
    choice = input("  Choose [1-3, default 2]: ").strip() or "2"
    priority = {"1": "high", "2": "medium", "3": "low"}.get(choice, "medium")
    task = {
        "id": next_id(tasks),
        "title": title,
        "priority": priority,
        "done": False,
        "created": datetime.now().strftime("%Y-%m-%d"),
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"  ✅ Task #{task['id']} added successfully!")

def view_tasks(tasks):
    print("\n  Filter — (1) All  (2) Pending  (3) Done  (4) High Priority")
    choice = input("  Choose [1-4, default 1]: ").strip() or "1"
    filtered = {
        "1": tasks,
        "2": [t for t in tasks if not t["done"]],
        "3": [t for t in tasks if t["done"]],
        "4": [t for t in tasks if t["priority"] == "high"],
    }.get(choice, tasks)
    print_tasks(filtered)

def update_task(tasks):
    print_tasks(tasks)
    try:
        tid = int(input("  Enter task ID to update: "))
    except ValueError:
        print("  ⚠️  Invalid ID."); return
    task = next((t for t in tasks if t["id"] == tid), None)
    if not task:
        print("  ⚠️  Task not found."); return
    print(f"  Editing: \"{task['title']}\"")
    new_title = input("  New title (leave blank to keep): ").strip()
    if new_title:
        task["title"] = new_title
    print("  Priority — (1) High  (2) Medium  (3) Low  (leave blank to keep)")
    choice = input("  Choose [1-3]: ").strip()
    if choice in ("1", "2", "3"):
        task["priority"] = {"1": "high", "2": "medium", "3": "low"}[choice]
    save_tasks(tasks)
    print("  ✅ Task updated!")

def mark_done(tasks):
    print_tasks([t for t in tasks if not t["done"]])
    try:
        tid = int(input("  Enter task ID to mark as done: "))
    except ValueError:
        print("  ⚠️  Invalid ID."); return
    task = next((t for t in tasks if t["id"] == tid), None)
    if not task:
        print("  ⚠️  Task not found."); return
    task["done"] = True
    save_tasks(tasks)
    print(f"  ✅ Task #{tid} marked as done!")

def delete_task(tasks):
    print_tasks(tasks)
    try:
        tid = int(input("  Enter task ID to delete: "))
    except ValueError:
        print("  ⚠️  Invalid ID."); return
    task = next((t for t in tasks if t["id"] == tid), None)
    if not task:
        print("  ⚠️  Task not found."); return
    confirm = input(f"  Delete \"{task['title']}\"? (y/n): ").strip().lower()
    if confirm == "y":
        tasks.remove(task)
        save_tasks(tasks)
        print("  🗑️  Task deleted.")

def show_summary(tasks):
    total     = len(tasks)
    done      = sum(1 for t in tasks if t["done"])
    pending   = total - done
    high      = sum(1 for t in tasks if t["priority"] == "high" and not t["done"])
    print(f"""
  📊 Summary
  ──────────────────────
  Total tasks  : {total}
  ✅ Completed : {done}
  ⏳ Pending   : {pending}
  🔴 High pri. : {high} pending
  Progress     : {int(done/total*100) if total else 0}%
""")

# ── main loop ────────────────────────────────────────────────────────────────

def main():
    tasks = load_tasks()
    menu = """
  MENU
  ──────────────────────────────
  1. Add task
  2. View tasks
  3. Update task
  4. Mark task as done
  5. Delete task
  6. Summary
  7. Exit
  ──────────────────────────────
  Choice: """
    actions = {
        "1": add_task,
        "2": view_tasks,
        "3": update_task,
        "4": mark_done,
        "5": delete_task,
        "6": show_summary,
    }
    print_banner()
    while True:
        choice = input(menu).strip()
        if choice == "7":
            print("\n  👋 Goodbye!\n"); break
        elif choice in actions:
            actions[choice](tasks)
        else:
            print("  ⚠️  Invalid choice. Please enter 1-7.")

if __name__ == "__main__":
    main()
