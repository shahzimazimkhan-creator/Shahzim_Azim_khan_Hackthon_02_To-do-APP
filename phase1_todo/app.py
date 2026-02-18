from todo import TodoManager

def main():
    manager = TodoManager()
    while True:
        print("\nTodo Manager")
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Mark Todo as Done")
        print("4. Delete Todo")
        print("5. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            task = input("Enter todo: ")
            manager.add_todo(task)
        elif choice == "2":
            manager.view_todos()
        elif choice == "3":
            index = int(input("Enter todo number to mark as done: "))
            manager.mark_done(index)
        elif choice == "4":
            index = int(input("Enter todo number to delete: "))
            manager.delete_todo(index)
        elif choice == "5":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()