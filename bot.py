import pyautogui
import pyperclip
from time import sleep
import ollama
from server import is_ollama_running
import subprocess
from gui import Gui
import cv2
import numpy as np
class Locate:
    def __init__(self,image_path):
        self.image_path = image_path
    def locate_object(self):
        screenshot = pyautogui.screenshot()
        screen = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
        template = cv2.imread(self.image_path, cv2.IMREAD_COLOR)
        res = cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)
        if max_val > 0.8:
            print(f"Match found at {max_loc}")
            pyautogui.click(max_loc)
        else:
            print("Not Found that object")
            return '$notfound$'
def checking_unread():
    try:
        dot = Locate('whatdot.png')
        checking = dot.locate_object()
        if checking == '$notfound$':
            pyautogui.alert("No unread chat found.","OWhatBot")
            print("Bot sleeping for 30 minutes...")
            sleep(1800)
            checking_unread()
    except pyautogui.ImageNotFoundException:
        print("Unread icon not found.")
        
contact = Gui()
is_ollama_running()
subprocess.Popen('start shell:AppsFolder\\5319275A.WhatsAppDesktop_cv1g1gvanyjgm!App', shell=True)
sleep(7)
if contact == '$checkunread$':
    print("Checking Unread Messages")
    checking_unread()
else:
    # Open search box and find contact
    pyautogui.hotkey("ctrl", "F")
    sleep(1)
    pyperclip.copy(contact)
    pyautogui.hotkey('ctrl', 'v')
    sleep(3)
    pyautogui.click(x=225, y=191)
    sleep(2)

def get_sender_last_message():
    pyperclip.copy("")
    pyautogui.rightClick(x=472, y=636)
    sleep(2)
    copy = Locate('copy.png')
    copy.locate_object()
    sleep(2.5)
    # pyautogui.click(x=526, y=325)
    # sleep(1)
    pyautogui.click(x=732, y=698)
    sleep(2)
    # pyautogui.click(x=732, y=698)
    # sleep(1)
    return pyperclip.paste()

def generate_response(receiver_message):
    final_response = ""
    try:
        message = [
            {"role": "system", "content": "Your name is Oyan AI who speaks English. You are from Pakistan and you act like a neutral human. You analyze chat history and roast people in a funny way. Output should be the next chat response (text message only)"},
            {"role": "user", "content": receiver_message}
        ]
        response = ollama.chat(
            model='llama3.2:1b',
            messages=message,
            options=dict(num_predict=60)
        )
        final_response = response.message.content
        print(final_response)
    except Exception as e:
        print(e)
        return
    
    with open("History/history.txt", "a",encoding="utf-8") as f:
        f.write(final_response + "\n")
        print("History Saved Successfully")
    
    pyperclip.copy(final_response)
    sleep(1)
    pyautogui.hotkey('ctrl', 'v')
    sleep(1)
    pyautogui.press('enter')

attempts = 0
while True:
    sleep(20)
    receiver_msg = get_sender_last_message()
    if receiver_msg != "":
        generate_response(receiver_msg)
        attempts = 0
    else:
        print("No Reply Received!")
        attempts += 1
        sleep(15)
        if attempts >= 5:
            pyautogui.alert("No Reply Received So App is Close Now", "OWhatBot")
            break
