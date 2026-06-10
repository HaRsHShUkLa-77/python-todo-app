print("press 1 to add task")
print('press 2 to update task')
print('press 3 to delete task')
print('press 4 to view task')
print('press 5 to save task')
print('press 6 to load task')
print('press 7 to end task')



task=[]

def add_task():
    print (task)
    new_task=input('task you want to add to your to do list: ')
    task.append(new_task)
    print('task added to your to do list sucessfully')

    
    
def update_task():
    if len(task)==0:
        print('your to do list is empty')
        return
    try:

        index = int(input('which index of task you want to update (0/1/2/3): '))
    except ValueError :
        print('enter a valid number')
        return
   
    if  index>=len(task) or index<0:
        print('invalid index')
        return
    
    new_task= input('new task:  ')
    task[index]= new_task
    print('your to do list updated sucessfully')
    
    
def delete_task():
    print(task)
    if len(task)==0:
        print('you cant delete task, your list is already empty')
        return
    removetask= input('task you want to remove: ')
    
    if removetask not in task:
        print('no such task found')
        return
    
    else:
        task.remove(removetask)
    print(f'your to do list is updated')

def view_task():
    if len(task)==0:
        print('your to do list is empty')
        return
    
    for i in task:
        print(i)
    
def save_task():  #isko file handling ke through save kr sakte hai? write method se
    with open('save.txt', 'w')as f:
        for t in task:
            f.write(t+'\n')

def load_task():   #isko read method se read bhi kr skte hai 
    task.clear()
    with open('save.txt', 'r')as lt:
        text=lt.readlines()
        for tx in text:
            task.append(tx.strip())
            

while True:
    try:
        user=int(input('enter your choice: '))
    except ValueError:
        print('enter a number from option given above')
        continue
    
    
    if user==1:
        add_task()

    elif user==2:
        update_task()

    elif user==3:
        delete_task()

    elif user==4:
        view_task()

    elif user ==5:
        save_task()
    
    elif user==6:
        load_task()

    elif user==7:
        print('programme ended')
        break
     
    else:
        print('invalid choice')
        
