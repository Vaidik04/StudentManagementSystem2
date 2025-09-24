def addstudent():
    addroot = Toplevel(master=DataEntryFrame)
    addroot.grab_set()
    addroot.geometry('470x470+220+220')
def searchstudent():
    print('Student Search')
def deletestudent():
    print('Student Delete')
def updatestudent():
    print('Student Update')
def showstudent():
    print('Student Show')
def exportstudent():
    print('Student Export')
def exitstudent():
    res = messagebox.askyesnocancel('Notification','Do you want to exit ?')
    if(res == True):
        root.destroy()

################################################## Connection of Database
def Connectdb():
    dbroot = Toplevel()
    dbroot.grab_set()
    dbroot.geometry('500x300+700+200')
    dbroot.resizable(False,False)
    dbroot.config(bg='blue')
    #---------------------------------------------- Connectdb Labels
    hostlabel = Label(dbroot,text="Enter Host : ",bg='gold2',font=('times',20,'bold'),relief=GROOVE,borderwidth=3,width=11,anchor='w')
    hostlabel.place(x=10,y=10)

    userlabel = Label(dbroot, text="Enter User : ", bg='gold2', font=('times', 20, 'bold'), relief=GROOVE, borderwidth=3,width=11, anchor='w')
    userlabel.place(x=10, y=80)

    passwordlabel = Label(dbroot, text="Enter Password", bg='gold2', font=('times', 20, 'bold'), relief=GROOVE, borderwidth=3,width=11, anchor='w')
    passwordlabel.place(x=10, y=150)

#-------------------------------------------Connectdb Entry
    hostval = StringVar()
    userval = StringVar()
    passwordval = StringVar()

    hostentry = Entry(dbroot,font=('roman',15,'bold'),bd=5,textvariable=hostval)
    hostentry.place(x=245,y=12)

    userentry = Entry(dbroot, font=('roman', 15, 'bold'), bd=5, textvariable=userval)
    userentry.place(x=245, y=82)

    passwordentry = Entry(dbroot, font=('roman', 15, 'bold'), bd=5, textvariable=passwordval)
    passwordentry.place(x=245, y=152)

#----------------------------------- Connectdb Button
    submitbutton = Button(dbroot,text='Submit',font=('roman',15,'bold'),bg='red',bd=5,width=20,activebackground='blue',activeforeground='white')
    submitbutton.place(x=140,y=220)

    dbroot.mainloop()
###########################################
def tick():
    time_string = time.strftime("%H:%M:%S")
    date_string = time.strftime("%d/%m/%y")
    clock.config(text='Date :'+date_string+"\n"+"Time :"+time_string)
    clock.after(200,tick)
########################################### Intro Slider
import random
colors = ['red','green','blue','yellow','pink','red2','gold2']
def IntroLabelColorTick():
    fg = random.choice(colors)
    SliderLabel.config(fg=fg)
    SliderLabel.after(2,IntroLabelColorTick)
def IntroLabelTick():
    global count,text
    if(count>=len(ss)):
        count = 0
        text = ''
        SliderLabel.config(text=text)
    else:
        text = text+ss[count]
        SliderLabel.config(text=text)
        count += 1
    SliderLabel.after(200,IntroLabelTick)


##################################################
from tkinter import *
from tkinter import Toplevel,messagebox
import time
root = Tk()
root.title('Student Management System')
root.config(bg='gold2')
root.geometry('1174x700+100+0')
root.resizable(False,False)
########################################### Frames
##--------------------------------------------- Dateentry Intro
DataEntryFrame = Frame(root,bg='gold2',relief=GROOVE,borderwidth=5)
DataEntryFrame.place(x=10,y=80,width=500,height=600)
##--------------------------------------------- Dateentry Intro
frontLabel = Label(DataEntryFrame,text='---------------Welcome---------------',width=30,font=('arial',22,'italic bold'),bg='gold2')
frontLabel.pack(side=TOP,expand=True)
addbtn = Button(DataEntryFrame,text='1. Add Student',width=23,font=('chiller',17,'bold'),bd=6,bg='skyblue3',activebackground='blue',relief=RIDGE,activeforeground='white',command=addstudent)
addbtn.pack(side=TOP,expand=True)
searchbtn = Button(DataEntryFrame,text='2. Search Student',width=23,font=('chiller',17,'bold'),bd=6,bg='skyblue3',activebackground='blue',relief=RIDGE,activeforeground='white',command=searchstudent)
searchbtn.pack(side=TOP,expand=True)
deletebtn = Button(DataEntryFrame,text='3. Delete Student',width=23,font=('chiller',17,'bold'),bd=6,bg='skyblue3',activebackground='blue',relief=RIDGE,activeforeground='white',command=deletestudent)
deletebtn.pack(side=TOP,expand=True)
updatebtn = Button(DataEntryFrame,text='4. Update Student',width=23,font=('chiller',17,'bold'),bd=6,bg='skyblue3',activebackground='blue',relief=RIDGE,activeforeground='white',command=updatestudent)
updatebtn.pack(side=TOP,expand=True)
showallbtn = Button(DataEntryFrame,text='5. Show All',width=23,font=('chiller',17,'bold'),bd=6,bg='skyblue3',activebackground='blue',relief=RIDGE,activeforeground='white',command=showstudent)
showallbtn.pack(side=TOP,expand=True)
exportbtn = Button(DataEntryFrame,text='6. Export Data',width=23,font=('chiller',17,'bold'),bd=6,bg='skyblue3',activebackground='blue',relief=RIDGE,activeforeground='white',command=exportstudent)
exportbtn.pack(side=TOP,expand=True)
exitbtn = Button(DataEntryFrame,text='7. Exit',width=23,font=('chiller',17,'bold'),bd=6,bg='skyblue3',activebackground='blue',relief=RIDGE,activeforeground='white',command=exitstudent)
exitbtn.pack(side=TOP,expand=True)
##----------------------------------------- Show data frame

ShowDataFrame = Frame(root,bg='gold2',relief=GROOVE,borderwidth=5)
ShowDataFrame.place(x=550,y=80,width=620,height=600)
########################################### Slider
ss = 'Welcome To Student Management System'
count = 0
text = ''
############################
SliderLabel = Label(root,text=ss,font=('chiller',25,'italic bold'),relief=RIDGE,borderwidth=5,width=35,bg='cyan')
SliderLabel.place(x=260,y=0)
IntroLabelTick()
IntroLabelColorTick()
########################################## Clock
clock = Label(root,font=('times',14,'bold'),relief=RIDGE,borderwidth=4,bg='lawn green')
clock.place(x=0,y=0)
tick()
########################################## ConnectDatabaseButton
connectbutton = Button(root,text='Connect To Database',width=17,font=('chiller',19,'italic bold'),relief=RIDGE,borderwidth=4,bg='green2',activebackground='blue',activeforeground='white',command=Connectdb)
connectbutton.place(x=930,y=0)
root.mainloop()