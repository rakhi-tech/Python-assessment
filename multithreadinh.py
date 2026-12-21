import threading
def task1():
    for i in range(3):
        print("thread is running")
def task2():
    for i in range(3):
        print("thread 2 is running")
t1=threading.Thread(target=task1)
t2=threading.Thread(target=task2)
t1.start()
t2.start()
t1.join()
t2.join()