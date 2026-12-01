# Simple To-Do List Application

def show_menu():
    print("\n--- To-Do-List ---")
    print("\n1. View tasks")
    print("2. Create a task")
    print("3. Mark task as done")
    print("4. Delete a task")
    print("5. Quit")


# Function to view tasks

def view_tasks(tasks):

    if not tasks:
        print("No Tasks yet.")
        return
    for index, task in enumerate(tasks, start = 1):
        status = "x" if task["done"]   else " "
        print(f"{index}. [{status}] {task['title']}")

    
    
        
    
# Main function to run the to-do list application

def main():

    tasks = []

    while True:
        show_menu()
        choice = input("Choose Option(1-5): ").strip()

        if choice == "1":
            view_tasks(tasks)

        elif choice == "2":
            title = input("Enter task description: ").strip()
            if title:
                tasks.append({"title": title, "done": False})    
                print("Task added.")
            else:
                print("Task cannot be empty.")


        elif choice == "3":
            view_tasks(tasks)
            if tasks:
                try:
                    num = int(input("Task number to mark done: "))
                    if 1 <= num <= len(tasks):
                        tasks[num - 1]["done"] = True
                        print("Marked as done")
                    else:
                        print("Invalid task number.")
                except ValueError:
                    print("Please enter a valid number.")        

        elif choice == "4":
            view_tasks(tasks)
            if tasks:
                try:
                    num = int(input("Task number to delete: "))
                    if 1 <= num <= len(tasks):
                        removed = tasks.pop(num - 1)
                        print(f"Deleted: {removed['title']}")
                    else:
                        print("Invalid task number.")
                except ValueError:
                    print("Please Enter A Valid Number.")

        elif choice == "5":
            print("Goodbye")
            break

        else:
            print("Invalid choice. Pick 1 through 5.")




# Entry point of the program

if __name__ == "__main__":
    main()