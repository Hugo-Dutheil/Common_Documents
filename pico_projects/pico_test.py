from machine import Pin
from time import sleep


def interrupt(key) -> bool :
    if(key == Key.q) :
        return True
    return False

led = Pin('LED', Pin.OUT)
while True :
    led.toggle()
    sleep(1)
    
    
#     with Listener (on_release = interrupt) as listener :
#         listener.join()
             
print("Ended communication.")