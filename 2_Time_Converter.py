from bs4 import BeautifulSoup
from datetime import datetime
from tkinter import *
from tkinter import ttk
import os

win = Tk()
win.geometry("300x100")
win.minsize(300,100)
win.maxsize(300,100)
win.title("Final Time Converter")

plant_name = ''

def get_button(t):
   global plant_name
   plant_name = t
   win.destroy()

lable1 = Label(win,text = "Select service name").place(x = 10,y = 10)
b1= ttk.Button(win, text= "CV", command= lambda t= "cv": get_button(t))
b1.place(x=100, y=50, anchor= CENTER)
b2= ttk.Button(win, text= "PV", command= lambda t= "pv": get_button(t))
b2.place(x=200, y=50, anchor= CENTER)
win.mainloop()

t = datetime.now().strftime("%d_%m_%Y")
pwd = os.getcwd()

filename = f'{plant_name}_{t}.txt'
outfile = f'Time_{filename}'
checkfile = f'Check_time_{filename}'
src = ''
with open(f"{pwd}\\logs\\{filename}",'r') as f:
    src = f.read()

def create_textfile():
    f = open(outfile,'w+')
    f.close()

def getdata(product,check):
    soup = BeautifulSoup(src,'html.parser')

    collection = soup.find_all('div', {'class':'tab-textRegion-content tab-selectable'})
    n = 1
    for i in collection:
        data = i.find('span').text
        checkdata = ""
        if not data.isnumeric():
            # print(n," - ",data)
            checkdata = f"{n} - {data}"
            if data.lower().startswith("last"):
                n = n+1
        check.append(checkdata)
        if data.lower().startswith("last"):
            data = data.lower().replace(':','',1).replace('last','').replace('refresh','').replace('update','').replace('updates','').replace('time','').replace('dated','').replace('date','').replace('d','')[2:].lstrip().upper()
            product.append(data)

if __name__ == '__main__':
    products = []
    check = []
    getdata(products,check)
    # print(products)
    # print(check)

    # create_textfile()

    file = open(f"{pwd}\\output\\{outfile}",'w')
    for product in products:
        file.write(product)
        file.write('\n')
    file.close()

    file1 = open(f"{pwd}\\output\\{checkfile}",'w')
    for c in check:
        file1.write(c)
        file1.write('\n')
    file1.close()