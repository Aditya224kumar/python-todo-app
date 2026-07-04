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
    task_name = input("Enter your task to add: ")
    tasks.append({"task": task_name,
                  "completed": False})
    print(f"Task Added: {task_name}")

def view_task(tasks):
    if not tasks:
            print("No tasks available.")
    else:
        for index, item in enumerate(tasks, start=1):
            status = "✅" if item["completed"] else "❌"
            print(f"{index}. {item['task']} {status}")

def delete_task(tasks):
    if not tasks:
            print("No task available to delete.")
            return
    else:
            print("Task")
            for index,item in enumerate(tasks,start=1):
                status = "✅" if item["completed"] else "❌"
                print(f"{index}. {item['task']} {status}")
            delete=int(input("Enter task number you have to delete:"))
            if delete >= 1 and delete <= len(tasks):
               deleted_task=tasks.pop(delete-1)
               print(f"Task '{deleted_task['task']}' deleted successfully.")
            else:
                print("Invalid task number!")

def mark_completed(tasks):
     if not tasks:
          print("No task is available")
          return
     else:
          for index, item in enumerate(tasks, start=1):
              status = "✅" if item["completed"] else "❌"
              print(f"{index}. {item['task']} {status}")
          completed=int(input("Enter the task you want mark completed:"))
          if completed >=1 and completed <= len(tasks):
               completed_task=tasks[completed-1]
               tasks[completed-1]["completed"] = True
               print(f"Task '{completed_task['task']}' marked as completed.")

def task_edit(tasks):
     if not tasks:
          print ("No task is available")
          return
     else:
         for index,item in enumerate(tasks,start=1):
            print(f"{index}.{item['task']}")
     task_no=int(input("Enter the task to be edit:"))
     if(task_no >=1 and task_no <= len(tasks)):
       edited_task=input("Edit name:")
       old_name = tasks[task_no - 1]["task"]
       tasks[task_no-1]["task"]=edited_task

       print(f"'{old_name}' updated to '{edited_task}'")
     else:
          print("Invalid task number!")


def exit_program():
      print("GOODBYE!!!")
      
      

def optional():
     print("You have entered invalid option")
     

def main():
    tasks = []

    while True:
              show_menu()

              choice = input("Choose an option: ")
              

              if choice == '1':
                 add_task(tasks)
              elif choice == '2':
                   view_task(tasks)

              elif choice == '3':
                   delete_task(tasks)
        
              elif choice == '4':
                   mark_completed(tasks)
        
              elif choice == '5':
                   task_edit(tasks)
                   
              elif choice =='6':
                   exit_program()
                   break
        
              else:
                  optional()
        