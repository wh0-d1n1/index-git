import time

duration = int(input('how long do you want the timer to last in seconds: '))

def countdown(t):
    while t :
        mins, secs = divmod(t, 60)
        timer = '{:02d}:{:02d}'.format(mins, secs)
        print(timer, end='\r')
        time.sleep(1)
        t -=  1
    print("Fire in the hole!!")  

countdown(int(duration))


