import json

def create_profile():
    name = input("Enter your name: ")
    branch = input("Enter your branch: ")
    year = input("Enter your year: ")
    skills = input("Enter your skills (comma separated): ")

    profile = {
        "name": name,
        "branch": branch,
        "year": year,
        "skills": [skill.strip() for skill in skills.split(",")]
    }

    data = {
        "profile": profile,
        "coding": []
    }

    with open("data.json", "w") as file:
        json.dump(data, file, indent=4)

    print("\nProfile saved successfully!")

def view_profile():
    try:
        with open("data.json", "r") as file:
            data = json.load(file)

        profile = data["profile"]

        print("\n===== User Profile =====")
        print("Name   :", profile["name"])
        print("Branch :", profile["branch"])
        print("Year   :", profile["year"])
        print("Skills :", ", ".join(profile["skills"]))

    except FileNotFoundError:
        print("No profile found. Please create a profile first.")

def add_coding():
    platform = input("Enter coding platform: ")
    topic = input("Enter topic: ")
    solved = int(input("Enter problems solved: "))

    coding_record = {
        "platform": platform,
        "topic": topic,
        "solved": solved
    }

    with open("data.json", "r") as file:
        data = json.load(file)

    data["coding"].append(coding_record)

    with open("data.json", "w") as file:
        json.dump(data, file, indent=4)

    print("Coding record saved successfully!")

def view_coding_progress():
    try:
        with open("data.json", "r") as file:
            data = json.load(file)

        coding_records = data["coding"]

        print("\n===== Coding Progress =====")

        total = 0
        for record in coding_records:
            print("\nPlatform:", record["platform"])
            print("Topic:", record["topic"])
            print("Problems Solved:", record["solved"])
            total += record["solved"]

        print("\nTotal Problems Solved:", total)

    except FileNotFoundError:
        print("No coding records found. Please add coding practice first.")

def add_task():

    task = input("Enter study task: ")
    deadline = input("Enter deadline (DD-MM-YYYY): ")

    new_task = {
        "task": task,
        "deadline": deadline,
        "completed": False
    }

    with open("data.json", "r") as file:
        data = json.load(file)

    # If tasks does not exist, create it
    if "tasks" not in data:
        data["tasks"] = []

    # Add task
    data["tasks"].append(new_task)

    with open("data.json", "w") as file:
        json.dump(data, file, indent=4)

    print("Task added successfully!")

def view_tasks():

    with open("data.json", "r") as file:
        data = json.load(file)

    tasks = data.get("tasks", [])

    print("\n===== Study Tasks =====")

    if len(tasks) == 0:
        print("No tasks found.")

    else:
        for index, task in enumerate(tasks, start=1):

            print("\nTask No:", index)
            print("Task:", task["task"])
            print("Deadline:", task["deadline"])

            if task["completed"]:
                print("Status: Completed")
            else:
                print("Status: Pending")

def mark_task_completed():

    with open("data.json", "r") as file:
        data = json.load(file)

    tasks = data.get("tasks", [])

    if len(tasks) == 0:
        print("No tasks available.")
        return

    print("\n===== Study Tasks =====")

    for index, task in enumerate(tasks, start=1):
        print(index, "-", task["task"])

    task_number = int(input("\nEnter task number to mark as completed: "))

    if 1 <= task_number <= len(tasks):
        tasks[task_number - 1]["completed"] = True

        with open("data.json", "w") as file:
            json.dump(data, file, indent=4)

        print("Task marked as completed successfully!")

    else:
        print("Invalid task number.")

def view_dashboard():

    with open("data.json", "r") as file:
        data = json.load(file)

    profile = data.get("profile", {})
    coding = data.get("coding", [])
    tasks = data.get("tasks", [])

    print("\n========== Dashboard ==========")

    print("\nName:", profile.get("name"))
    print("Branch:", profile.get("branch"))

    # Coding calculation
    total_problems = 0

    for record in coding:
        total_problems += record["solved"]

    print("\nCoding Progress:")
    print("Problems Solved:", total_problems)

    # Task calculation
    total_tasks = len(tasks)

    completed_tasks = 0

    for task in tasks:
        if task["completed"]:
            completed_tasks += 1

    print("\nStudy Progress:")
    print("Total Tasks:", total_tasks)
    print("Completed Tasks:", completed_tasks)

    # Overall progress
    if total_tasks > 0:
        progress = (completed_tasks / total_tasks) * 100
    else:
        progress = 0

    print("\nOverall Progress:", progress, "%")

while True:
    print("\n====== Placement Companion ======")
    print("1. Create Profile")
    print("2. View Profile")
    print("3. Add Coding Practice")
    print("4. View Coding Progress")
    print("5. Add Study Task")
    print("6. View Tasks")
    print("7. Mark Task Completed")
    print("8. View Dashboard")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_profile()
    elif choice == "2":
        view_profile()
    elif choice == "3":
        add_coding()
    elif choice == "4":
        view_coding_progress()
    elif choice == "5":
        add_task()
    elif choice == "6":
        view_tasks()
    elif choice == "7":
        mark_task_completed()
    elif choice == "8":
        view_dashboard()
    elif choice == "9":
        print("Thank you for using Placement Companion!")
        break
    else:
        print("Invalid choice. Please try again.")
