from machine import Pin
from time import sleep
from keyboard import read_key



led = Pin('LED', Pin.OUT)
while True :
    led.toggle()
    sleep(1)
    if read_key() == 'q' :
        print("Communication Ended.")
        break
    
        
             
print("Ended communication.")