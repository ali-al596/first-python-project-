tasks = []
while   True : 
    print("---To Do List---")
    print("1: add a new task")
    print("2: show all tasks")
    print("3: exit")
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
        print("bye")
        break
    else :
        print("not found")



