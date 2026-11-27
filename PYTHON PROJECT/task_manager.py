# Module IX: Built-in modules and the user-defined task_utils module
import keyword
import random
import string

import task_utils as tu


# Module II: if-else selection and Module III: while loop for validated input
def read_integer(prompt, minimum=None, maximum=None):
    while True:
        raw_value = input(prompt).strip()
        try:
            number = int(raw_value)
        except ValueError:
            print("Please enter a valid whole number.")
            continue
        if minimum is not None and number < minimum:
            print("The number must be at least", minimum)
            continue
        if maximum is not None and number > maximum:
            print("The number must be no more than", maximum)
            continue
        return number


# Module V: String methods and Module III: while loop input validation
def read_nonempty_text(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("This field cannot be empty.")


# Module II: if-elif-else selection, Module III: for loop,
# Module IV: nested loops and continue
def view_pending_tasks():
    pending_tasks = tu.get_tasks_by_status(False)
    if not pending_tasks:
        print("There are no pending tasks.")
        return

    print("\nPending tasks grouped by priority:")
    for priority in tu.PRIORITIES:
        print("\n" + priority + ":")
        found_in_group = False
        for task in pending_tasks:
            if task[tu.PRIORITY] != priority:
                continue
            print("  ID:", task[tu.ID], "|", task[tu.TITLE], "| Due:", task[tu.DUE])
            found_in_group = True
        if not found_in_group:
            print("  (none)")


# Module III: for loop and Module VI: list indexing
def view_completed_tasks():
    completed_tasks = tu.get_tasks_by_status(True)
    if not completed_tasks:
        print("There are no completed tasks.")
        return
    print("\nCompleted tasks:")
    for task in completed_tasks:
        print("  ID:", task[tu.ID], "|", task[tu.TITLE], "| Due:", task[tu.DUE])


# Module VIII: Functions with return values, Module IX: recursion
def show_remaining_summary():
    total = len(tu.tasks)
    remaining = tu.count_remaining_recursive()
    completed = total - remaining
    if total == 0:
        progress = 0
    else:
        progress = completed / total * 100
    print("\nTask summary")
    print("Total:", total)
    print("Completed:", completed)
    print("Remaining:", remaining)
    print("Progress: {:.1f}%".format(progress))


# Module II: nested if statements, Module III: for loop, Module IV: break
def complete_task():
    if not tu.tasks:
        print("There are no tasks to complete.")
        return

    task_id = read_integer("Enter the task ID to complete: ", minimum=1)
    for task in tu.tasks:
        if task[tu.ID] == task_id:
            if task[tu.DONE]:
                print("That task is already completed.")
            else:
                tu.mark_completed(task_id)
                print("Task marked as completed.")
            break
    else:
        print("No task has that ID.")


# Module V: String iteration, case conversion, and searching
def search_tasks():
    keyword_text = read_nonempty_text("Enter a keyword to search: ").casefold()
    matches = 0
    for task in tu.tasks:
        if keyword_text in task[tu.TITLE].casefold():
            print("ID:", task[tu.ID], "|", task[tu.TITLE], "|", task[tu.PRIORITY])
            matches += 1
    if matches == 0:
        print("No matching tasks were found.")


# Module I: Literals, variables, data types, operators, and print()
# Module V: Strings and the string module
# Module VI: Lists and their methods
# Module VII: Tuples
# Module VIII: Function argument styles and lambda sort key
# Module IX: random, keyword, recursion, and built-in modules
def concepts_demo():
    print("\n--- Concepts Demo ---")

    # Module I: Literals, variables, and data types
    integer_value = 7
    float_value = 2.5
    text_value = "Python"
    boolean_value = True
    none_value = None
    print("Values and types:", integer_value, float_value, text_value, boolean_value, none_value)
    print(type(integer_value), type(float_value), type(text_value), type(boolean_value), type(none_value))

    # Module I: Arithmetic, comparison, assignment, unary, bitwise, shift,
    # logical, membership, identity, precedence, and associativity operators
    left = 10
    right = 3
    print("Arithmetic:", left + right, left - right, left * right, left / right, left // right, left % right, left ** right)
    print("Comparison:", left > right, left == right, left != right)
    assignment_value = 4
    assignment_value += 2
    print("Assignment (+=):", assignment_value)
    print("Unary:", -left, +right, not False, ~right)
    print("Bitwise:", left & right, left | right, left ^ right)
    print("Shift:", right << 1, left >> 1)
    print("Logical:", left > right and right > 0, left < right or right > 0)
    sample_word = "Python"
    print("Membership:", "th" in sample_word, "z" not in sample_word)
    same_list = []
    another_list = []
    print("Identity:", same_list is same_list, same_list is another_list)
    print("Precedence:", 2 + 3 * 4, "(2 + 3) * 4 =", (2 + 3) * 4)
    print("Associativity:", 10 - 3 - 2, "and", 10 - (3 - 2))
    print("Python keywords:", keyword.kwlist)

    # Module V: String concatenation, multiplication, appending, slicing,
    # iteration, built-in string methods, and the string module
    greeting = "Daily " + "Tasks"
    repeated = "Hi! " * 2
    letters = ["P", "y"]
    letters.append("thon")
    print("Concatenation/multiplication/appending:", greeting, repeated, letters)
    print("Slicing:", greeting[0:5], greeting[::-1])
    for character in "Code":
        print(character, end=" ")
    print()
    example_text = "  daily task manager  "
    print("String methods:", example_text.strip().title(), example_text.upper(), example_text.replace("task", "reminder"))
    print("string.capwords:", string.capwords("daily task manager"))
    print("string.punctuation:", string.punctuation)

    # Module VI: List creation, indexing, slicing, updating, methods,
    # iteration, and nested lists
    example_list = ["Medium", "Low"]
    example_list.insert(0, "High")
    example_list.append("Low")
    print("List indexing/slicing:", example_list[0], example_list[1:3])
    example_list[1] = "Medium"
    example_list.remove("Low")
    removed_item = example_list.pop()
    example_list.sort()
    print("List methods sort/pop:", example_list, removed_item)
    print("List index/count:", example_list.index("High"), example_list.count("High"))
    for item in example_list:
        print("List item:", item)
    nested_example = [[1, 2], [3, 4]]
    print("Nested list:", nested_example, "indexed value:", nested_example[0][1])

    # Module VII: Tuple indexing, index(), and count()
    tuple_example = ("High", "Medium", "High")
    print("Tuple:", tuple_example, tuple_example[0], tuple_example.index("Medium"), tuple_example.count("High"))

    # Module VIII: Positional, default, keyword, *args, and **kwargs
    tu.argument_demo("positional", "default value", "extra one", "extra two", named="keyword value")
    print("Module-level global next task ID:", tu.next_id)
    print("Lambda sort key by priority:")
    sorted_tasks = sorted(tu.tasks, key=lambda task: tu.PRIORITIES.index(task[tu.PRIORITY]))
    for task in sorted_tasks:
        print(" ", task[tu.PRIORITY], "-", task[tu.TITLE])

    # Module IX: random, datetime, factorial recursion, and task recursion
    print("Random priority example:", random.choice(tu.PRIORITIES))
    print("Current time:", tu.datetime.now().strftime("%Y-%m-%d %H:%M"))
    print("Factorial of 5:", tu.factorial(5))
    print("Remaining tasks counted recursively:", tu.count_remaining_recursive())

    # Module II: if, if-else, nested if, and if-elif-else grade example
    grade_score = read_integer("Enter a grade score (0-100): ", minimum=0, maximum=100)
    if grade_score >= 50:
        if grade_score >= 80:
            grade = "A"
        else:
            grade = "Pass"
    else:
        grade = "Fail"
    if grade_score >= 90:
        grade = "A+"
    elif grade_score >= 80:
        grade = "A"
    elif grade_score >= 70:
        grade = "B"
    elif grade_score >= 60:
        grade = "C"
    else:
        grade = "Fail"
    print("Grade:", grade)

    # Module IV: continue, break, and pass statements
    print("Loop control demo:")
    for number in range(1, 6):
        if number == 2:
            continue
        if number == 5:
            break
        if number == 3:
            pass
        print(number, end=" ")
    print()


# Module X: Tkinter GUI using Frame, Label, Entry, Button, Text, Menu,
# and messagebox; optional import is guarded for systems without Tkinter
def open_gui():
    try:
        import tkinter as tk
        from tkinter import messagebox
    except ImportError:
        print("Tkinter is not available. The console program is still usable.")
        return

    try:
        root = tk.Tk()
    except tk.TclError as error:
        print("The GUI could not be opened:", error)
        return

    root.title("Daily Task and Reminder Manager")
    root.geometry("620x460")
    main_frame = tk.Frame(root, padx=10, pady=10)
    main_frame.pack(fill="both", expand=True)

    tk.Label(main_frame, text="Task title:").grid(row=0, column=0, sticky="w")
    title_entry = tk.Entry(main_frame, width=35)
    title_entry.grid(row=0, column=1, padx=5, pady=3)
    tk.Label(main_frame, text="Due/reminder time:").grid(row=1, column=0, sticky="w")
    due_entry = tk.Entry(main_frame, width=35)
    due_entry.grid(row=1, column=1, padx=5, pady=3)
    tk.Label(main_frame, text="Priority (High/Medium/Low):").grid(row=2, column=0, sticky="w")
    priority_entry = tk.Entry(main_frame, width=35)
    priority_entry.insert(0, "Medium")
    priority_entry.grid(row=2, column=1, padx=5, pady=3)
    task_text = tk.Text(main_frame, width=70, height=16)
    task_text.grid(row=4, column=0, columnspan=2, pady=10)

    def refresh_tasks():
        task_text.delete("1.0", tk.END)
        for task in tu.tasks:
            status = "Completed" if task[tu.DONE] else "Pending"
            task_text.insert(
                tk.END,
                "ID {} | {} | {} | {} | {}\n".format(
                    task[tu.ID], task[tu.TITLE], task[tu.DUE], task[tu.PRIORITY], status
                ),
            )

    def add_gui_task():
        title = title_entry.get().strip()
        due = due_entry.get().strip()
        priority = string.capwords(priority_entry.get().strip())
        if not title or not due:
            messagebox.showwarning("Missing information", "Enter both a task title and due/reminder time.")
            return
        if priority not in tu.PRIORITIES:
            messagebox.showwarning("Invalid priority", "Choose High, Medium, or Low.")
            return
        tu.add_task(title, due, priority)
        title_entry.delete(0, tk.END)
        due_entry.delete(0, tk.END)
        refresh_tasks()

    tk.Button(main_frame, text="Add Task", command=add_gui_task).grid(row=3, column=0, pady=3)
    tk.Button(main_frame, text="Refresh", command=refresh_tasks).grid(row=3, column=1, sticky="w", pady=3)

    menu_bar = tk.Menu(root)
    file_menu = tk.Menu(menu_bar, tearoff=0)
    file_menu.add_command(label="Exit", command=root.destroy)
    menu_bar.add_cascade(label="File", menu=file_menu)
    help_menu = tk.Menu(menu_bar, tearoff=0)
    help_menu.add_command(
        label="About",
        command=lambda: messagebox.showinfo("About", "Daily Task and Reminder Manager"),
    )
    menu_bar.add_cascade(label="Help", menu=help_menu)
    root.config(menu=menu_bar)
    refresh_tasks()
    root.mainloop()


# Module I: input() and print(); Module II: if-elif-else menu;
# Module III: while loop; Module VI: list iteration and nested task lists
def main():
    print("Daily Task and Reminder Manager")
    while True:
        print(
            "\n1 Add Task\n2 View Pending\n3 Mark Completed\n4 Remaining Summary"
            "\n5 View Completed\n6 Search\n7 Concepts Demo\n8 Open GUI\n9 Exit"
        )
        choice = read_integer("Choose an option (1-9): ", minimum=1, maximum=9)

        if choice == 1:
            title = read_nonempty_text("Task title: ")
            due = read_nonempty_text("Due/reminder time: ")
            priority = string.capwords(read_nonempty_text("Priority (High/Medium/Low): "))
            while priority not in tu.PRIORITIES:
                print("Choose High, Medium, or Low.")
                priority = string.capwords(read_nonempty_text("Priority (High/Medium/Low): "))
            task = tu.add_task(title, due, priority)
            print("Task added with ID", task[tu.ID])
        elif choice == 2:
            view_pending_tasks()
        elif choice == 3:
            complete_task()
        elif choice == 4:
            show_remaining_summary()
        elif choice == 5:
            view_completed_tasks()
        elif choice == 6:
            search_tasks()
        elif choice == 7:
            concepts_demo()
        elif choice == 8:
            open_gui()
        elif choice == 9:
            print("Goodbye!")
            break
        else:
            pass


# Module VIII: Main guard for a directly executable Python module
if __name__ == "__main__":
    main()
