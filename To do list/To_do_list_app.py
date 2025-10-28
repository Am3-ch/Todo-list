import json

file_path = r"C:\Users\Humphrey\Documents\SCHOOL\PERSONAL\Projects\To do list\todo.json"

todos_string = { "task":[ ]}

def add_todo():
    text = input("Enter your task: ")
    
    todos_string["task"].append({
        "id": len(todos_string["task"]) + 1,
        "task": text,
        "status": "Not completed"
    })
    print("Task added successifully")

def delete():
    position = int(input("Enter the task number that you want to delete: "))
    try:
        if int(position) <= len(todos_string["task"]):
            print(f"{todos_string["task"].pop(position - 1)["status"]} task has been deleted sucessifuly\n")
            i = 0
            while i < len(todos_string["task"]):
                todos_string["task"][i]["id"] = i + 1
                i = i + 1
        else:
            print("please enter an existing number next time\n")
    except ValueError:
        print("Value must be a number")

def completed():
    try:
        mark = int(input("Enter task number you wish to mark as completed: "))
        todos_string["task"][mark - 1]["status"] = "completed"
        print(f"Task {mark} has been marked successfully\n")
    except ValueError:
        print("please enter a valid integer number")

def exit_todo():
        with open(file_path, "w") as file:
            task = todos_string["task"]
            json.dump(task, file)
            print("exiting app...")

def todo_printer():
    print()
    print("ID     Task      Status")
    i = 0
    while i < len(todos_string["task"]):
        print(f"\n{todos_string["task"][i]["id"]})     {todos_string["task"][i]["task"]}       {todos_string["task"][i]["status"]}")
        i = i + 1

with open(file_path, "r") as file:
    data = json.load(file)
    todos_string["task"] = data

while True:
    print()
    print(" \n________________________________")
    print("| Welcome to my todoes app      |")
    print(" ________________________________")
    print("| 1. List all todoes...         |")
    print("| 2. Mark task has completed... |")
    print("| 3. Delete a todo...           |")
    print("| 4. Add a todo...              |")
    print("| 5. Exit app...                |") 
    print(" ________________________________")

    try:
        option = int(input("Choose an option: "))
        if option == 1:
            todo_printer()
        elif option == 2:
            completed()
        elif option == 3:
            delete()
        elif option == 4:
            add_todo()
        elif option == 5:
            exit_todo()
            break
        else:
            print("please enter a valid numeric option!!")
    except ValueError:
        print("Value must be a number")
