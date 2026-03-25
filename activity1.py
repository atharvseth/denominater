from tkinter import*
from tkinter import messagebox
from PIL import Image,ImageTk

root = Tk()
root.title("denomination counter")
root.geometry("900x900")

upload = Image.open("ufo.png")
upload = upload.resize((300,300))
image = ImageTk.PhotoImage(upload)

label = Label(root, image=image , bg ="lightblue")
label.place(x=180, y=20)

label1 = Label(
    root,
    text ="Hey user !!! welcome to dinomination counter application.",
    bg = "light blue"
)
label1.place(relx = 0.7, y = 350, anchor = CENTER)

def msg():
    Msgbox = messagebox.showinfo(
        "alert",
        "do you want to calculate the dinomination counter ?"
    )

    if Msgbox == "ok":
        topwin()

button1 = Button(
    root,
    text="let's get started!!!!!!!!!!!!!!!!!!!!!",
    command = msg,
    bg= "brown",
    fg="white"
) 
button1.place(x=260, y=360)

def topwin():
    top = Toplevel()
    top.title("denomination calculator")
    top.configure(bg="light grey")
    top.geometry("600x400+50+50")

    label = Label(top, text="enter total amount " , bg = "light grey")
    entry = Entry(top)

    lbl = Label(
        top, 
        text = "here are numbert of notes for each denomination",
        bg = "light grey"
    )

    l1 = Label(top, text="2000" , bg="light grey")
    l2 = Label(top, text="500" , bg="light grey")
    l3 = Label(top, text="100" , bg="light grey")
   
    t1 = Entry(top)
    t2= Entry(top)
    t3= Entry(top)

    def calculator():
     try:
        amount = int(entry.get())
        note2000 = amount // 2000
        amount %= 2000

        note500 = amount // 500
        amount %= 500

        note100= amount // 100

        t1.delete(0,END)
        t2.delete(0,END)
        t3.delete(0,END)

        t1.insert(END, str(note2000))
        t2.insert(END, str(note500))
        t3.insert(END, str(note100))

     except ValueError:
        messagebox.showerror("ERROR", "please enter a valid number!!") 

    btn = Button(

top,

text="Calculate",

command=calculator,

bg="brown",

fg="white"

)
    
    label.place(x=230, y=50)
    entry.place(x=200, y=80)

    btn.place(x=240, y=120)

    lbl.place(x=140, y=170)

    l1.place(x=180, y=200)

    l2.place(x=180, y=230)

    l3.place(x=180, y=260)

    t1.place(x=270, y=200)

    t2.place(x=270, y=230)

    t3.place(x=270, y=260)

    top.mainloop()
root.mainloop()





