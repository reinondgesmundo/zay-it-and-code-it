import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Calculator")
root.geometry("600x600")

# Center window
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

x = (screen_width - 400) // 2
y = (screen_height - 250) // 2

root.geometry(f"275x310+{x}+{y}")

# Lock window size
root.resizable(False, False)


def one():
    entry1.insert(tk.END, "1")
    
def two():
    entry1.insert(tk.END, "2")
    
def three():
    entry1.insert(tk.END, "3")
    
def four():
    entry1.insert(tk.END, "4")
    
def five():
    entry1.insert(tk.END, "5")
    
def six():
    entry1.insert(tk.END, "6")

def seven():
    entry1.insert(tk.END, "7")
    
def eight():
    entry1.insert(tk.END, "8")
 
def nine():
    entry1.insert(tk.END, "9")

def zerozero():
    entry1.insert(tk.END, "00")
 

def zero():
    entry1.insert(tk.END, "0")
    
def plus():
    text = entry1.get()
    if text and text[-1] in "+-*/":
        return
    entry1.insert(tk.END, "+")
    
    
    
def minus():
    text2 = entry1.get()
    if text2 and text2[-1] in "+-*/":
        return
    entry1.insert(tk.END, "-")
    
def times():
    text3 = entry1.get()
    if text3 and text3[-1] in "+-*/":
        return
    entry1.insert(tk.END, "*")
    
def equal():
    result = entry1.get()
    try:
        entry2.delete(0, tk.END)
        entry2.insert(0, eval(result))
    except SyntaxError as e:
        messagebox.showerror("ERROR", "you cant do that.")
        
def clear():
    entry1.delete(0, tk.END)
    entry2.delete(0, tk.END)
    

entry1 = tk.Entry(root, font=("Arial", 18))
entry1.grid(row=0, column=0, padx=5, columnspan=4, pady=5, sticky="nsew")

entry2 = tk.Entry(root, font=("Arial", 18))
entry2.grid(row=1, column=0, padx=5, pady=5, columnspan=4, sticky="nsew")

button1 = tk.Button(root, text=" 1 ", font=("Arial", 18), command=one)
button1.grid(row=2, column=0, padx=5, pady=5, sticky="nsew")

button2 = tk.Button(root, text=" 2 ", font=("Arial", 18), command=two)
button2.grid(row=2, column=1, padx=5, pady=5, sticky="nsew")

button3 = tk.Button(root, text=" 3 ", font=("Arial", 18), command=three)
button3.grid(row=2, column=2, padx=5, pady=5, sticky="nsew")

buttont = tk.Button(root, text=" * ", font=("Arial", 18), command=times)
buttont.grid(row=2, column=3, padx=5, pady=5, sticky="nsew")

#3rd Row
button4 = tk.Button(root, text=" 4 ", font=("Arial", 18), command=four)
button4.grid(row=3, column=0, padx=5, pady=5, sticky="nsew")

button5 = tk.Button(root, text=" 5 ", font=("Arial", 18), command=five)
button5.grid(row=3, column=1, padx=5, pady=5, sticky="nsew")

button6 = tk.Button(root, text=" 6 ", font=("Arial", 18), command=six)
button6.grid(row=3, column=2, padx=5, pady=5, sticky="nsew")

buttonmi = tk.Button(root, text=" - ", font=("Arial", 18), command=minus)
buttonmi.grid(row=3, column=3, padx=5, pady=5, sticky="nsew")

#4th Row
button7 = tk.Button(root, text=" 7 ", font=("Arial", 18), command=seven)
button7.grid(row=4, column=0, padx=5, pady=5, sticky="nsew")

button8 = tk.Button(root, text=" 8 ", font=("Arial", 18), command=eight)
button8.grid(row=4, column=1, padx=5, pady=5, sticky="nsew")

button9 = tk.Button(root, text=" 9 ", font=("Arial", 18), command=nine)
button9.grid(row=4, column=2, padx=5, pady=5, sticky="nsew")

buttonplus = tk.Button(root, text=" + ", font=("Arial", 18), command=plus)
buttonplus.grid(row=4, column=3, padx=5, pady=5, sticky="nsew")

button0 = tk.Button(root, text=" 0 ", font=("Arial", 18), command=zero)
button0.grid(row=5, column=0, padx=5, pady=5, sticky="nsew")

button00 = tk.Button(root, text="00", font=("Arial", 18), command=zerozero)
button00.grid(row=5, column=1, padx=5, pady=5, sticky="nsew")

buttonc = tk.Button(root, text=" C ", font=("Arial", 18), command=clear)
buttonc.grid(row=5, column=2, padx=5, pady=5, sticky="nsew")

buttoneq = tk.Button(root, text=" = ", font=("Arial", 18), command=equal)
buttoneq.grid(row=5, column=3, padx=5, pady=5, sticky="nsew")






root.mainloop()
