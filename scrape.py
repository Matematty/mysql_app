"""import threading
import time


def eat():
    time.sleep(5)
    print('you finished eating')
    
def drink():
    time.sleep(5)
    print('you drank coffee')
    

def study():
    time.sleep(5)
    print('you finished studying')
    
    
x = threading.Thread(target=eat)
x.start()

y = threading.Thread(target=drink)
y.start()

z = threading.Thread(target=study)
z.start()


print(threading.active_count())
print(threading.enumerate())
print(time.perf_counter())


def timer():# daemon thread
    print()
    print()
    count = 0
    while True:
        time.sleep(1)
        count += 1
        print(f"logged in for: {count} seconds")

x = threading.Thread(target=timer,args=(),daemon=True)
x.start()
print(x.isDaemon())

answer = input("do you wish to exit")# non  daemon thread"""

#multiprocessing = running different tasks on different cpu cores in parallel

"""from multiprocessing import Process, cpu_count
import time

def count(num):
    count = 0
    while count < num:
        count += 1
def main():
    print(cpu_count())

    a = Process(target=count,args=(500000,))
    a.start()
    a.join()
    print(f"finished in: {time.perf_counter()} seconds")
    b = Process(target=count,args=(500000,))
    b.start()
    b.join()

if __name__== '__main__':
    main()
    """


#list comprehension = a way to create a new list with less syntax
                    # can mimic certain lambda functions
                    # list = [expression for item in iterable]


squares = []
for i in range(1,11):
    squares.append(i * 2)
print(squares)

squares = [i * 3 for i in range(1,11)]
print(squares)
students = [100,90,80,70,60,50,40,30,0]
passed_students = [i for i in students if i >= 60]
pass_students = [i if i >= 60 else 'failed' for i in students]
print(passed_students)
print(pass_students)
angles = []

#dict comprehension = {key: expression for (key,value) in iterable}

person_bp = {'favour':100,
             'lucky':90,
             'miracle':80,
             'saviour':70,
             'david':60,
             'christy':50,
             'james':40}
high_bp = {key: value for (key,value) in person_bp.items() if value >= 60 }
print(high_bp)
hi_bp = {key: ("healthy" if value <= 60 else "unhealthy") for (key,value) in person_bp.items()}
print(hi_bp)




