tasks = []
try:
    with open('tasks.txt', 'r') as f:
        for line in f:
            tasks.append(line.strip())
except FileNotFoundError:
    pass

while True:
    print('1 Add')
    print('2 Show')
    print('3 Delete')
    print('4 Quit')
    choice = input('Choose: ')
    if choice == '1':
        task = input('Enter task: ')
        tasks.append(task)
    elif choice == '2':
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
    
    elif choice == '3':
        try:
            task_num = int(input('Enter task number to delete: '))
            if 1 <= task_num <= len(tasks):
                tasks.pop(task_num - 1)
            else:
                print('Invalid task number.')
        except ValueError:
            print('Invalid task number.')
    with open('tasks.txt', 'a') as f:
        for task in tasks:
            f.write(f"{task}\n")
    if choice == '4':
        break
