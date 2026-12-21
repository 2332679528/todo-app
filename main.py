todos = []

def add_todo(task):
    todos.append(task)

def show_todos():
    for i, task in enumerate(todos, 1):
        print(f"{i}. {task}")

add_todo("学习 Git")
add_todo("学习 Python")

show_todos()

def delete_todo(index):
    if 0 <= index < len(todos):
        todos.pop(index)