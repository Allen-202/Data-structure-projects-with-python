'''
Create a simple to-do list application. Each task should contain: 
 Task description 
 Completion status 
The program should allow the user to: 
1. Add a task. 
2. Display all tasks. 
3. Mark a task as completed. 
4. Delete a task. 
5. Display only pending tasks. 
'''

class Task:
    def __init__(self, description):
        self.description = description
        self.completed = False

    def mark_completed(self):
        self.completed = True
        
class ToDoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, description):
        task = Task(description)
        self.tasks.append(task)

    def display_all_tasks(self):
        print("All Tasks:")
        for i, task in enumerate(self.tasks, start=1):
            status = "Completed" if task.completed else "Pending"
            print(f"{i}. {task.description} - {status}")

    def mark_task_completed(self, task_number):
        if 0 < task_number <= len(self.tasks):
            self.tasks[task_number - 1].mark_completed()
            print(f"Task {task_number} marked as completed.")
        else:
            print("Invalid task number.")

    def delete_task(self, task_number):
        if 0 < task_number <= len(self.tasks):
            deleted_task = self.tasks.pop(task_number - 1)
            print(f"Task '{deleted_task.description}' deleted.")
        else:
            print("Invalid task number.")

    def display_pending_tasks(self):
        print("Pending Tasks:")
        for i, task in enumerate(self.tasks, start=1):
            if not task.completed:
                print(f"{i}. {task.description}")
                
task_list = ToDoList()
task_list.add_task("Buy groceries")
task_list.add_task("Clean the house")
task_list.display_all_tasks()
task_list.mark_task_completed(1)
task_list.display_all_tasks()
task_list.display_pending_tasks()