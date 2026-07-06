import json

def get_task_number():
     try:
         number=int(input("Enter task number:"))
     except ValueError:
                    print("Please enter a valid number.")
                    return
     return number

def display_tasks(tasks):
     for index, item in enumerate(tasks, start=1):
            status = "✅" if item["completed"] else "❌"
            print(f"{index}. {item['task']} {status}")

def load_task():
     

    try:

        with open("data.json","r") as f:
         loaded_data=json.load(f)
         return loaded_data
    except (FileNotFoundError,json.JSONDecodeError):
               print("No valid data file found. Starting with an empty task list.")
               return []
     

def save_task(tasks):
     with open("data.json","w") as f:
          json.dump(tasks, f, indent=4)          
def show_menu():
     print("====== TODO APP ======")
     
     print("""
                   1. Add Task
                   2. View Tasks
                   3. Delete Task
                   4. Mark Completed
                   5. Edit Task
                   6. Exit
                      """)
     
def add_task(tasks):
    while True:
          task_name = input("Enter your task to add: ").strip()
          if task_name == "":
               print("Enter a valid name dont leave it empty!")
               continue
          tasks.append({"task": task_name,
                  "completed": False})
          print(f"Task Added: {task_name}")
          break

def view_task(tasks):
    if not tasks:
            print("No tasks available.")
    else:
        display_tasks(tasks)
def delete_task(tasks):
    if not tasks:
            print("No task available to delete.")
            return
    else:
         print("Task")
         display_tasks(tasks)
         number=get_task_number()
         if number is None:
             return
         if 1 <= number <= len(tasks):
               deleted_task=tasks.pop(number-1)
               print(f"Task '{deleted_task['task']}' deleted successfully.")
         else:
                print("Invalid task number!")

def mark_completed(tasks):
     if not tasks:
          print("No task is available")
          return
     else:
          display_tasks(tasks)
          number=get_task_number()
          if number is None:
              return
          if 1 <= number <= len(tasks):
               completed_task=tasks[number-1]
               tasks[number-1]["completed"] = True
               print(f"Task '{completed_task['task']}' marked as completed.")
          else:
               print("Invalid task number!")

def task_edit(tasks):
     if not tasks:
          print ("No task is available")
          return
     else:
         display_tasks(tasks)
         number=get_task_number()
         if number is None:
             return
     if 1 <= number <= len(tasks):
       edited_task=input("Edit name:")
       old_name = tasks[number - 1]["task"]
       tasks[number-1]["task"]=edited_task

       print(f"'{old_name}' updated to '{edited_task}'")
     else:
          print("Invalid task number!")


def exit_program():
      print("GOODBYE!!!")
      
      

def optional():
     print("You have entered invalid option")
     

def main():
    
    tasks = load_task()

    while True:
              show_menu()

              choice = input("Choose an option: ")
              

              if choice == '1':
                 add_task(tasks)
                 save_task(tasks)  
              elif choice == '2':
                   view_task(tasks)

              elif choice == '3':
                   delete_task(tasks)
                   save_task(tasks)  
        
              elif choice == '4':
                   mark_completed(tasks)
                   save_task(tasks)  

        
              elif choice == '5':
                   task_edit(tasks)
                   save_task(tasks)  
                   
                   
              elif choice =='6':
                   exit_program()
                   break
        
              else:
                  optional()

                
        