todo = []

while True:
    req = input("Enter request (add, list, delete, quit): ")

    if req == "quit":
        print("Quitting app")
        break

    elif req == "add":
        task = input("Enter task: ")
        todo.append(task)
        print("Task added")

    elif req == "list":
        for i, t in enumerate(todo):
            print(i, t)

    elif req == "delete":
        idx = int(input("Enter index: "))
        if 0 <= idx < len(todo):
            todo.pop(idx)
            print("Task deleted")
        else:
            print("Invalid index")

    else:
        print("Wrong request")
