import time
import pyautogui

interval = 0.001  # 100 ms
next_time = time.time()


while True:
    pyautogui.hotkey('ctrl', 't')  
