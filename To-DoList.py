tasks=[]

def show_menu():
    print("\n--- TO-DO LIST ---")
    print("1.Add Task")
    print("2.View Task")
    print("3.Mark Task as Done")
    print("4.Delete Task")
    print("5.Exit")
    
def add_task():
    task = input("\nEnter Task: ")
    tasks.append({"task":task,"done":False})
    print("\nTask added succesfully!")
    
def view_task():
    if not tasks:
        print("\nNo tasks yet!")
        return
    print("\nYour Tasks:")
    for index,task in enumerate(tasks,start=1):
        status = "✅" if task["done"] else "❌"
        print(f"{index}. {task['task']} [{status}]")
    
def mark_done():
    view_task()
    if not tasks:
        return
    try:
        index = int(input("\nEnter task number to mark done: ")) - 1
        if 0 <= index < len(tasks):
            tasks[index]["done"] = True
            print("\nMarked as done!")
        else:
            print("\nInvalid number")
    except ValueError:
        print("\nPlease Enter a valid number.")

def delete_task():
    view_task()
    if not tasks:
        return
    try:
        index = int(input("\nEnter task number to delete: ")) - 1
        if 0 <= index < len(tasks):
            removed = tasks.pop(index)
            print(f"\nDeleted Task: {removed['task']} ")    
        else:
            print("\nInvalid number")
    except ValueError:
        print("\nPlease Enter a valid number.")

while True:
    show_menu()
    choice = int(input("\nChoose an option (1-5): "))
    
    if choice == 1:
        add_task()
        
    elif choice == 2:
        view_task()
        
    elif choice == 3:
        mark_done()
        
    elif choice == 4:
        delete_task()
        
    elif choice == 5:
        print("\nGoodbye! ")
        break
        
    else:
        print("\nInvalid choice")
