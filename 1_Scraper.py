from playwright.sync_api import sync_playwright
import pyautogui
from playsound import playsound
import time
from datetime import datetime
import pandas as pd
import os
from tkinter import *
from tkinter import ttk

win = Tk()
win.geometry("600x200")
win.minsize(600,200)
win.maxsize(600,200)
win.title("Source Time Scraper")

pwd = os.getcwd()
t = datetime.now().strftime("%d_%m_%Y")

plant_name = ''

def get_button(t):
   global plant_name
   plant_name = t
   win.destroy()

lable1 = Label(win,text = "Remember - Fisrt Login to VPN before selection.").place(x = 10,y = 10)
lable2 = Label(win,text = "Note - After selection Please Wait Peacefully untill process is Done.").place(x = 10,y = 100)
lable2 = Label(win,text = "To Stop Process just close browser").place(x = 10,y = 140)
b1= ttk.Button(win, text= "CV", command= lambda t= "cv": get_button(t))
b1.place(x=150, y=70, anchor= CENTER)
b2= ttk.Button(win, text= "PV", command= lambda t= "pv": get_button(t))
b2.place(x=350, y=70, anchor= CENTER)
win.mainloop()

if plant_name == 'cv' or plant_name == 'pv':
    df = pd.read_excel(f'{pwd}\\data\\links.xlsx')
    link_list = df[f'{plant_name}_list'].tolist()
else:
    exit()

filename = f'{plant_name}_{t}.txt'
path = f'{pwd}\\logs\\{filename}'

def create_textfile():
    f = open(f'{pwd}\\logs\\{filename}','w+')
    f.close()

def open_textfile():
    pyautogui.hotkey('win','s')
    time.sleep(1)
    pyautogui.write(path)
    time.sleep(1)
    pyautogui.press("enter")
    time.sleep(1)
    pyautogui.hotkey('alt','tab')
    time.sleep(1)

def notepad():
    pyautogui.hotkey('win','s')
    time.sleep(1)
    pyautogui.write("notepad")
    time.sleep(1)
    pyautogui.press("enter")
    time.sleep(1)
    pyautogui.hotkey('alt','tab')
    time.sleep(1)

def opensource():
    pyautogui.moveTo(1882,82,1)
    pyautogui.click()
    pyautogui.moveTo(1639,429,1)
    pyautogui.click()
    pyautogui.moveTo(1253,668,1)
    pyautogui.click()

def copysource():
    time.sleep(1)
    pyautogui.hotkey('ctrl','f')
    pyautogui.write("centeringContainer")
    pyautogui.press('enter')
    time.sleep(1)
    pyautogui.moveTo(1315,440,1)
    time.sleep(1)
    pyautogui.click()
    time.sleep(1)
    pyautogui.hotkey('ctrl','c')
    time.sleep(1)
    pyautogui.hotkey('alt','tab')
    time.sleep(1)
    pyautogui.hotkey('ctrl','v')
    time.sleep(1)
    pyautogui.hotkey('ctrl','s')
    time.sleep(1)
    pyautogui.hotkey('alt','tab')
    time.sleep(1)

if __name__ == "__main__":
    try:
        with sync_playwright() as p:
            url = f'https://{plant_name}manu.plant.com/azure/server/index.php'
            browser = p.chromium.launch(headless=False, args=["--start-maximized"])
            page = browser.new_page()
            page.set_default_timeout(100000)
            pyautogui.moveTo(660,35,1)
            pyautogui.doubleClick()
            page.goto(url)
            page.fill('input#i0116','yagnik.patel@example.com')
            page.click('input[type=submit]')

            time.sleep(30)
            create_textfile()
            time.sleep(1)
            opensource()
            time.sleep(1)
            open_textfile()

            for link in link_list:
                page.goto(link,wait_until='networkidle')
                copysource()

            time.sleep(20)
    except Exception as e:
        print(f"ERROR : {e}")
    finally:
        print('Finished Successfuly...')
        playsound(f"{pwd}\\data\\ring.mp3")