# Module IX: User-defined module and built-in datetime module
from datetime import datetime


# Module VI: List creation, nested lists, indexing, and global variables
ID = 0
TITLE = 1
DUE = 2
PRIORITY = 3
DONE = 4
CREATED = 5

PRIORITIES = ("High", "Medium", "Low")
tasks = []
next_id = 1


# Module VIII: Functions, global scope, variable lifetime, and return values.
# next_id lives at module scope; task/title/due are local to this function call.
def add_task(title, due, priority):
    global next_id
    task = [next_id, title, due, priority, False, datetime.now().strftime("%Y-%m-%d %H:%M")]
    tasks.append(task)
    next_id += 1
    return task


# Module VIII: Functions with return values and local variables
def find_task(task_id):
    for task in tasks:
        if task[ID] == task_id:
            return task
    return None


# Module II: if-else selection and Module VIII: return values
def mark_completed(task_id):
    task = find_task(task_id)
    if task is None:
        return False
    if task[DONE]:
        return False
    task[DONE] = True
    return True


# Module III: for loops and Module VI: creating and appending to lists
def get_tasks_by_status(done_status):
    selected_tasks = []
    for task in tasks:
        if task[DONE] == done_status:
            selected_tasks.append(task)
    return selected_tasks


# Module IX: Recursion and Module III: loops
def count_remaining_recursive(index=0):
    if index >= len(tasks):
        return 0
    if tasks[index][DONE]:
        return count_remaining_recursive(index + 1)
    return 1 + count_remaining_recursive(index + 1)


# Module IX: Recursive function with a return value
def factorial(number):
    if number <= 1:
        return 1
    return number * factorial(number - 1)


# Module VIII: Local function variables and positional, default, keyword,
# *args, and **kwargs arguments
def argument_demo(required, default_value="default", *args, **kwargs):
    print("Required:", required)
    print("Default/keyword value:", default_value)
    print("Extra positional arguments:", args)
    for name, value in kwargs.items():
        print("Extra keyword argument:", name, "=", value)
    return required
