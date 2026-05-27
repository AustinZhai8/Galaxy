import pyautogui
import time
import subprocess
from dotenv import load_dotenv
import os

load_dotenv()

username = os.getenv("USERNAME")
password = os.getenv("PASSWORD")

subprocess.run('start cmd', shell=True)
time.sleep(1)

pyautogui.typewrite(username, interval=0.05)
pyautogui.press('enter')
time.sleep(2)

pyautogui.typewrite(password, interval=0.05)
pyautogui.press('enter')