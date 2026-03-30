my_tasks = []


print("Type your task to add it.")
print("Type 'SHOW' to see list")
print("'EXIT' to quit.")


while True:
    user_action = input("\nAction: ").strip()

    if user_action.upper() == "EXIT":
        print("Closing program.")
        break
    
    elif user_action.upper() == "SHOW":
        print("\nCURRENT TO-DO LIST:")
        
        for index, task in enumerate(my_tasks, start=1):
            print(f"{index}. {task}")
    
    else:
        
        my_tasks.append(user_action)
        print(f"Added: {user_action}")