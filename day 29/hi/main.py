from tkinter import *
from password_genarator import passw
from tkinter import messagebox
import pyperclip
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def key():
    print ("press enter")
    print(passw)
    password_entry.insert(index=0,string=passw)
    pyperclip.copy(passw)
# ---------------------------- SAVE PASSWORD ------------------------------- #
def store():
    web=website_entry.get()
    email=email_entry.get()
    password=password_entry.get()
    print(web)
    window.lift()

    if len(web)==0 or len(email)==0 or len(password)==0:
        messagebox.showerror("Error", "Please fill in all fields")
    else:
        is_ok=messagebox.askokcancel(title=web,message=f"These are the details entered: \nEmail : {email}"
                                                 f"\nPassword : {password} \nIsit ok to run")

        if is_ok:
            email_entry.delete(0, END)
            website_entry.delete(0, END)
            password_entry.delete(0, END)
            email_entry.insert(0, 'loksai3012@gmail.com')
            file = open("passwords_storage.txt", 'a')
            file.write(f'{web} | {email} | {password}\n')
            file.close()
    # try:
    #     file=open("passwords_storage.txt",'a')
    # except FileNotFoundError:
    #     file=open("passwords_storage.txt","w")
    #     file.write(f'{web} | {email} | {password}\n')
    # else:
    #     file.write(f'{web} | {email} | {password}\n')
    # finally:
    #     file.close()

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50,pady=50,bg='white')

canvas=Canvas(width=200,height=200,bg='white',highlightthickness=0)
photo=PhotoImage(file="logo.png")
canvas.create_image(100,100,image=photo)
canvas.grid(column=1,row=0)

website_label=Label(text="Website: ",fg="black",bg="white")
website_label.grid(column=0,row=1)

Email_Username_label=Label(text="Email/Username: ",fg="black",bg="white")
Email_Username_label.grid(column=0,row=2)

password_label=Label(text="Password: ",fg="black",bg="white")
password_label.grid(column=0,row=3)

button=Button(text="Generate Password", bg="white", highlightthickness=0,highlightbackground='white',command=key)
button.grid(column=2,row=3,columnspan=2)

button_add=Button(text="Add",width=36,bg="white",highlightthickness=0,highlightbackground='white',command=store)
button_add.grid(column=1,row=4,columnspan=2)

website_entry=Entry(width=38,bg="white",fg='black',highlightthickness=0)
website_entry.grid(column=1,row=1,columnspan=2)
website_entry.focus()

email_entry=Entry(width=38,bg="white",fg='black',highlightthickness=0)
email_entry.grid(column=1,row=2,columnspan=2)
email_entry.insert(0,'loksai3012@gmail.com')


password_entry=Entry(width=21,bg="white",fg='black',highlightthickness=0,)
password_entry.grid(column=1,row=3,columnspan=1)




window.mainloop()