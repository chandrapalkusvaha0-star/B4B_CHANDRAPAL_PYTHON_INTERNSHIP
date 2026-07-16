todo = []

def add_task(task):
    todo.append(task)

def remove_task(task):
    if task in todo:
        todo.remove(task)

def show_tasks():
    print("To-do list:")
    for i, task in enumerate(todo, 1):
        print(f"{i}. {task}")

# Test
add_task("Buy groceries")
add_task("Finish assignment")
add_task("Call mom")
add_task("Go to gym")
add_task("Read book")

remove_task("Call mom")
remove_task("Go to gym")

show_tasks()
