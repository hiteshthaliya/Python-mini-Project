tasks = []
while True:
    print("\n1. Add task")
    print("2. view task")
    print("3. Delete task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added sucessfully")

    elif choice == "2":
        if len(tasks)==0:
            print("No task available")
        else:
            for i in range(len(tasks)):
                print(f"{i+1}.{tasks[i]}")

    elif choice == "3":
        if len(tasks)==0:
            print("No task to deleted")
        else:
            for i in range(len(tasks)):
                print(f"{i+1}.{tasks[i]}")
            num = int(input("enter task number to delete"))
            tasks.pop(num-1)
            print("task deleted.")

    elif choice == "4":
        print("GoodBye! ")
        break

    else:
        print("invalid choice")        