import pyautogui
from time import sleep
sleep(4)
while True:
    a = pyautogui.position()
    a = str(a)
    with open("coordinates.txt",'a') as f:
        f.write(f"\ncopy message{a}\n")
        print("Coordinates receieved!")
    sleep(2)
    # 1639, 1412
    # 1003 237 to 2187 1258
    # 1026 244
    # to 1131 1321