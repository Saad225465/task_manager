import os

# file name
FILE_NAME = 'tasks.txt'

# load tasks to file
def load_tasks():
    tasks = {}
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME,'r') as file:
            for line in file:
                task_id,title,status = line.strip().split(' | ')
                tasks[int(task_id)] = {"title" : title, "status" : status}
    return tasks
# save tasks to file
def save_tasks(tasks):
    with open(FILE_NAME,'w') as file:
        for task_id,task in tasks.items():
            file.write(f'{task_id} | {task['title']} | {task['status']}\n')

# add tasks to file
def add_tasks(tasks):
    title = input('Enter the tasks title: ')
    task_id = max(tasks.keys(),default=0) + 1
    tasks[task_id] = {'title' : title, 'status' : 'incomplete'}
    print(f'Task "{title}" added.')

# veiw all task
def veiw_tasks(tasks):
    if not tasks:
        print('Not tasks available')
    else:
        for task_id,task in tasks.items():
            print(f'[{task_id}] {task['title']} - {task['status']}')

# marks task complete
def mark_task_complete(tasks):
    task_id = int(input('Enter the id of a task to mark complete: '))
    if task_id in tasks:
        tasks[task_id]['status'] = 'completed'
        print(f'Task "{tasks[task_id]['title']}" status is completed')
    else:
        print('Task id not found')

# delete the tasks
def delete_tasks(tasks):
    task_id = int(input('Enter the id of a task to delete: '))
    if task_id in tasks:
        delete_task = tasks.pop(task_id)
        print(f'Task {tasks[task_id]['title']} is deleted')
    else: 
        print('Task ID not found')


# tasks = {
#     1: {"title": "Study Python", "status": "Pending"},
#     2: {"title": "Do Homework", "status": "Done"}
# }
# save_tasks(tasks)

def main():
    tasks = load_tasks()
    while True:
        print(' WELECOME TO TASK MANAGER ')
        print('1. add tasks')
        print('2. view tasks')
        print('3. marks task as completed')
        print('4.delete task')
        print('5. exit')

        choice = input('Entr your choice: ')
        if choice == '1':
            add_tasks(tasks)
        elif choice == '2':
            veiw_tasks(tasks)
        elif choice == '3':
            mark_task_complete(tasks)
        elif choice == '4':
            delete_tasks(tasks)
        elif choice == '5':
            save_tasks(tasks)
            print('GOOD BYE')
            break
        else:
            print('Pleas enter a vllid input! ')

if __name__ == "__main__":
    main()