from tkinter import*
import tkinter.font as font
import math

root = Tk()
root.title("Kalkulator project pkl")
root["bg"] = "#d1d1d1"
root.geometry("310x400")

myfont  = font.Font(size=15)

e = Entry(root,width=25,borderwidth=0)
e["font"]= myfont
e["bg"] = "#d1d1d1"
e.grid(row = 0,columnspan=4,pady=20,padx=20)


def cetak(nilai):
    current = e.get()
    e.delete(0,END)
    e.insert(0, str(current)+str(nilai))
def tambah():
    nomor_awal = e.get()
    global n_awal
    global math
    math = "penjumlahan"
    n_awal = int(nomor_awal)
    e.delete(0,END)
def kurang():
    nomor_awal = e.get()
    global n_awal
    global math
    math = "pengurangan"
    n_awal = int(nomor_awal)
    e.delete(0,END)
def bagi():
    nomor_awal = e.get()
    global n_awal
    global math
    math = "pembagian"
    n_awal = int(nomor_awal)
    e.delete(0,END)
def kali():
    nomor_awal = e.get()
    global n_awal
    global math
    math = "perkalian"
    n_awal = int(nomor_awal)
    e.delete(0,END)

def sisabagi():
    nomor_awal = e.get()
    global n_awal
    global math
    math = "sisabagi"
    n_awal = int(nomor_awal)
    e.delete(0,END)

def pangkat():
    nomor_awal = e.get()
    global n_awal
    n_awal = int(nomor_awal)
    e.delete(0,END)
    e.insert(0,n_awal **2)

def akar():
    nomor_awal = e.get()
    global n_awal
    n_awal = int(nomor_awal)
    e.delete(0,END)
    e.insert(0,math.sqrt(n_awal))


def hapus():
    e.delete(0,END)
def samadengan():
    nomor_akhir = e.get()
    e.delete(0,END)
    if math == "penjumlahan":
        e.insert(0,n_awal + int(nomor_akhir))
    elif math == "pengurangan":
        e.insert(0,n_awal - int(nomor_akhir))
    elif math == "pembagian":
        try:
            hitung = n_awal / int(nomor_akhir)
            e.insert(0,hitung)
        except ZeroDivisionError:
            e.insert(0,"maaf komputer anda kentang")
            
    elif math == "perkalian":
        e.insert(0,n_awal * int(nomor_akhir))
    elif math == "sisabagi":
        e.insert(0,n_awal % int(nomor_akhir))
    

btn  = Button(root,text="1",padx = 30,bg="#3d3d3d",fg="white", pady = 20,command=lambda:cetak(1))
btn2  = Button(root,text="2",padx = 30,bg="#3d3d3d",fg="white", pady = 20,command=lambda:cetak(2))
btn3  = Button(root,text="3",padx = 30,bg="#3d3d3d",fg="white", pady = 20,command=lambda:cetak(3))
btn4  = Button(root,text="4",padx = 30,bg="#3d3d3d",fg="white", pady = 20,command=lambda:cetak(4))
btn5 = Button(root,text="5",padx = 30,bg="#3d3d3d",fg="white", pady = 20,command=lambda:cetak(5))
btn6  = Button(root,text="6",padx = 30,bg="#3d3d3d",fg="white", pady = 20,command=lambda:cetak(6))
btn7  = Button(root,text="7",padx = 30,bg="#3d3d3d",fg="white", pady = 20,command=lambda:cetak(7))
btn8  = Button(root,text="8",padx = 30,bg="#3d3d3d",fg="white", pady = 20,command=lambda:cetak(8))
btn9  = Button(root,text="9",padx = 30,bg="#3d3d3d",fg="white", pady = 20,command=lambda:cetak(9))
btn0  = Button(root,text="0",padx = 30,bg="#3d3d3d",fg="white", pady = 20,command=lambda:cetak(0))
tambah = Button(root,text="+",padx = 30,bg="#878787",fg="white", pady = 20,command=tambah)
kurang = Button(root,text="-",padx = 30,bg="#878787",fg="white", pady = 20,command=kurang)
bagi  = Button(root,text="/",padx = 30,bg="#878787",fg="white", pady = 20,command=bagi)
kali = Button(root,text="x",padx = 30,bg="#878787",fg="white", pady = 20,command=kali)
pangkat = Button(root,text="x2",padx = 30,bg="#878787",fg="white", pady = 20,command=pangkat)
akar = Button(root,text="sq2",padx = 25,bg="#878787",fg="white", pady = 20,command=akar)
sisabagi = Button(root,text="%",padx = 30,bg="#878787",fg="white", pady = 20,command=sisabagi)
hapus = Button(root,text="C",padx = 30,bg="#878787",fg="white", pady = 20,command=hapus)
equal = Button(root,text="=",padx = 60,bg="skyblue", pady = 20,command=samadengan)


btn.grid(row=3,column=0,pady=2)
btn2.grid(row=3,column=1,pady=2)
btn3.grid(row=3,column=2,pady=2)
btn4.grid(row=2,column=0,pady=2)
btn5.grid(row=2,column=1,pady=2)
btn6.grid(row=2,column=2,pady=2)
btn7.grid(row=1,column=0,pady=2)
btn8.grid(row=1,column=1,pady=2)
btn9.grid(row=1,column=2,pady=2)
btn0.grid(row=4,column=1,pady=2)

tambah.grid(row=1,column=3,pady=2)
kurang.grid(row=2,column=3,pady=2)
bagi.grid(row=3,column=3,pady=2)
kali.grid(row=4,column=3,pady=2)
hapus.grid(row=4,column=0,pady=2)
equal.grid(row=5,column=2,columnspan=2)
pangkat.grid(row =5,column=0,pady=2)
akar.grid(row =5,column=1,pady=2)
sisabagi.grid(row =4,column=2,pady=2)



root.mainloop()