class TodoManager:
    def __init__(self):
        self.todos = []

    def add_todo(self, task):
        self.todos.append({"task": task, "done": False})
        print(f"Added: {task}")

    def view_todos(self):
        for i, todo in enumerate(self.todos, 1):
            status = "✔" if todo['done'] else "✘"
            print(f"{i}. {todo['task']} [{status}]")

    def mark_done(self, index):
        try:
            self.todos[index-1]['done'] = True
            print("Marked as done")
        except IndexError:
            print("Invalid todo number")

    def delete_todo(self, index):
        try:
            removed = self.todos.pop(index-1)
            print(f"Deleted: {removed['task']}")
        except IndexError:
            print("Invalid todo number")
