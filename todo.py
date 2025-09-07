tasks = []
while   True : 
    print("---To Do List---")
    print("1: add a new task")
    print("2: show all tasks")
    print("3: remove task")
    print("4: exit")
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


