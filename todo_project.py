tasks = []

while True:
    print("\n" + "=" * 60)
    print("                    TO-DO LIST")
    print("=" * 60)
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Finished")
    print("4. Show Progress")
    print("5. Exit")
    print("=" * 60)

    choice = input("Enter your choice: ")

    # Add Task
    if choice == "1":
        name = input("Enter Task Name: ")
        priority = input("Enter Priority (High/Medium/Low): ")
        due_date = input("Enter Due Date (DD-MM-YYYY): ")

        task = {
            "name": name,
            "priority": priority,
            "due_date": due_date,
            "finished": False
        }

        tasks.append(task)
        print("\nTask Added Successfully!")

    # View Tasks
    elif choice == "2":
        if len(tasks) == 0:
            print("\nNo Tasks Available.")

        else:
            print("\n" + "=" * 60)
            print("                    TO-DO LIST")
            print("=" * 60)

            for index, task in enumerate(tasks, start=1):

                status = "Finished ✅" if task["finished"] else "Not Finished ⏳"

                print(f"""
Task Number : {index}
Task Name   : {task['name']}
Priority    : {task['priority']}
Due Date    : {task['due_date']}
Status      : {status}
------------------------------------------------------------
""")

    # Mark as Finished
    elif choice == "3":
        if len(tasks) == 0:
            print("\nNo Tasks Available.")

        else:
            task_number = int(input("Enter Task Number to Finish: "))

            if 1 <= task_number <= len(tasks):
                tasks[task_number - 1]["finished"] = True
                print("\nTask Marked as Finished ✅")

            else:
                print("\nInvalid Task Number")

    # Progress
    elif choice == "4":
        total = len(tasks)

        if total == 0:
            print("\nNo Tasks Available.")

        else:
            completed = 0

            for task in tasks:
                if task["finished"]:
                    completed += 1

            pending = total - completed
            progress = (completed / total) * 100

            print("\n" + "=" * 40)
            print("            PROJECT PROGRESS")
            print("=" * 40)
            print("Total Tasks    :", total)
            print("Finished Tasks :", completed)
            print("Pending Tasks  :", pending)
            print("Progress       :", round(progress, 2), "%")
            print("=" * 40)

    # Exit
    elif choice == "5":
        print("\nThank You For Using To-Do List Application")
        break

    else:
        print("\nInvalid Choice! Please Try Again.")