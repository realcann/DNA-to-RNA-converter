#!/usr/bin/env python
# coding: utf-8

# In[1]:


import tkinter as tk
window=tk.Tk()
window.title("RNA CONVERTER")
window.minsize(height=80,width=400)


def click(x):
    inp=ent.get().upper()
    dizi2=""
    for baz in inp:
        if baz =="T":
            dizi2 +="A"
        elif baz =="A":
            dizi2 +="U"
        elif baz =="G":
            dizi2 +="C"
        elif baz == "C":
            dizi2 +="G"
    print(dizi2)

lab=tk.Label(text="Dna diziniz Rna'ya çevirildi",font=("arial",30,"italic"))
lab.config(bg="black",fg="white")

ent=tk.Entry(window,bg="black",fg="white")

but=tk.Button(text="bas bana")
but.bind("<Button-1>",click)


lab.pack()
ent.pack()
but.pack()
window.mainloop()


# In[ ]:




