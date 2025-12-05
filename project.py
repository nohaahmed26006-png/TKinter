import tkinter as tk
import webbrowser

def open_link():
    """
    تقوم بقراءة الرابط المدخل وفتحه في المتصفح الافتراضى
    """
    link = link_entry.get()
    
    webbrowser.open(link)


app_frame = tk.Tk()
app_frame.title("مشغل روابط الوسائط - Tkinter") 
app_frame.geometry("400x200")                     
app_frame.config(bg="#f0f0f0")                   

title_label = tk.Label(
    app_frame, 
    text="أدخل رابط الفيديو/الويب:", 
    font="Tahoma 14 bold",
    bg="#f0f0f0"
)
title_label.pack(pady=(20, 5))

link_entry = tk.Entry(
    app_frame, 
    width=50, 
    bd=2, 
    relief=tk.SUNKEN 
)
link_entry.pack(pady=5)
link_entry.insert(0, "https://www.youtube.com")

open_button = tk.Button(
    app_frame, 
    text="انتقال إلى الرابط", 
    fg="white",  
    bg="#c4302b", 
    font="Helvetica 10 bold", 
    padx=10, 
    pady=5,
    command=open_link 
)
open_button.pack(pady=10)

app_frame.mainloop()
