tasks = []
while   True : 
    print("---To Do List---")
    print("1: add a new task")
    print("2: show all tasks")
    print("3: remove task")
    print("4: edit")
    print("5: exit")
    choice = input("choose please ")

    if choice == "1":
        task = input("enter your tasks :  ")
        tasks.append(task)
        print("your task added")
    
    elif choice == "2":
        if not tasks:
            print("oops, tasks is empty")
        else :
            for i , t in enumerate(tasks,1):
                print(f"{i}:{t}")

    elif choice == "3":
        if not tasks:
            print("task is empty")
        else :
            for i , t in enumerate(tasks,1):
                print(f"{i}: {t}")
            try:
                num = int(input("enter index for remove"))
                if 1 <= num < len(tasks):
                    removed = tasks.pop(num - 1)
                    print("deleted")
                    print(removed)
                    print(tasks)
                else :
                    print("not found")
            except ValueError :
                print("please enter a number")
    elif choice == "4":
        if not tasks:
            print("oops, this list is empty")
        else:
            for i,t in enumerate(tasks,1):
                print(f"{i}: {t}")
            try:
                num = int(input("please enter index fot edit"))

                if 1 <= num <= len(tasks):
                    new_task = input("enter your new task")
                    tasks[num - 1] = new_task
                    print("successful")
                    print(new_task)
                    print(tasks)
                else:
                    print("not found task")
            except ValueError :
                print("enter number please")
    elif choice == "5":
        print("bye")
        break
    else:
        print("Out of bounds")