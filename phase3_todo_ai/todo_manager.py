class TodoManager:
    def __init__(self):
        self.todos = []

    def add_todo(self, task):
        self.todos.append({"task": task, "done": False})

    def view_todos(self):
        if not self.todos:
            return 'No todos found.'
        result = ''
        for i, todo in enumerate(self.todos, 1):
            status = '✔' if todo['done'] else '✘'
            result += f'{i}. {todo["task"]} [{status}]\n'
        return result

    def mark_done(self, index):
        try:
            self.todos[index-1]['done'] = True
        except IndexError:
            return 'Invalid todo number'

    def delete_todo(self, index):
        try:
            self.todos.pop(index-1)
        except IndexError:
            return 'Invalid todo number'
