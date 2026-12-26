import tkinter as tk 
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from PIL import Image, ImageTk

import numpy as np

from sklearn.metrics import classification_report

data=pd.read_excel("iris_dataset.xlsx")
train,test=train_test_split(data,test_size=0.2)
train.to_excel("train.xlsx",index=False)
test.to_excel("test.xlsx",index=False)
x=train[["SepalLengthCm"	,"SepalWidthCm",	"PetalLengthCm",	"PetalWidthCm",]]
y=train["Species"]

s100=LogisticRegression()
s100.fit(x,y)

def click():
    global img
    t=float(e1.get())
    h=float(e2.get())
    l=float(e3.get())
    c=float(e4.get())
    pred=s100.predict(np.array([t,h,l,c]).reshape((1,-1)))[0]
    if pred=="versicolor":
        img=ImageTk.PhotoImage(Image.open("versicolor.jpg").resize((80,80)))
        l6=tk.Label(image=img).place(x=100,y=40,anchor="center")

    elif pred =="setosa":
        img=ImageTk.PhotoImage(Image.open("setosa.jfif").resize((80,80)))
        l6=tk.Label(image=img).place(x=200,y=40,anchor="center")

    else:
        img=ImageTk.PhotoImage(Image.open("virginica.jfif").resize((80,80)))
        l6=tk.Label(image=img).place(x=200,y=40,anchor="center")


    
    









############################################################################
screen=tk.Tk()
screen.geometry("400x600")
screen.config(bg="#79CFF4")

e1=tk.Entry()
e1.place(x=200,y=100,anchor="center")
l1=tk.Label(text="SepalLengthCm",bg="#79CFF4").place(x=80,y=100,anchor="center")


e2=tk.Entry()
e2.place(x=200,y=150,anchor="center")
l2=tk.Label(text="SepalWidthCm",bg="#79CFF4").place(x=80,y=150,anchor="center")


e3=tk.Entry()
e3.place(x=200,y=200,anchor="center")
l3=tk.Label(text="PetalLengthCm",bg="#79CFF4").place(x=80,y=200,anchor="center")



e4=tk.Entry()
e4.place(x=200,y=250,anchor="center")
l4=tk.Label(text="PetalWidthCm",bg="#79CFF4").place(x=80,y=250,anchor="center")



b=tk.Button(text="click here",command=click).place(x=200,y=400,anchor="center")



screen.mainloop()