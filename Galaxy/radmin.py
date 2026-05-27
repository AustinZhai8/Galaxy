import pyautogui
import time
import subprocess
from dotenv import load_dotenv
import os

load_dotenv()

username = os.getenv("USERNAME2")
password = os.getenv("PASSWORD")
domain = os.getenv("DOMAIN")

subprocess.run('start cmd', shell=True)
time.sleep(1)

pyautogui.typewrite(domain, interval=0.05)
pyautogui.press('enter')
time.sleep(2)

pyautogui.typewrite(username, interval=0.05)
pyautogui.press('enter')
time.sleep(2)

pyautogui.typewrite(password, interval=0.05)
pyautogui.press('enter')