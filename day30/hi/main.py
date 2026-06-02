from tkinter import *
import password_genarator
from tkinter import messagebox
import pyperclip
import json
def find_password():

    website=website_entry.get()
    try:
        file=json.load(open("add.json"))
    except FileNotFoundError:
        messagebox.showerror("Error", "No such file")
    else:
        try:
            data=file[website]['email']
            data2=file[website]['password']
        except KeyError:
            messagebox.showinfo("Password Found", "No password related to website:")
        else:
            messagebox.showinfo("Password Found",f"Email: {data}\nPassword: {data2}")

        finally:
            file.close()
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def key():
    print ("press enter")
    print()
    password_entry.insert(index=0,string=password_genarator.passw)
    pyperclip.copy(password_genarator.passw)
# ---------------------------- SAVE PASSWORD ------------------------------- #
def store():
    web=website_entry.get()
    email=email_entry.get()
    password=password_entry.get()
    print(web)
    new_data={
        web:{
        'email':email,
        "password":password,
        }
    }

    if len(web)==0 or len(email)==0 or len(password)==0:
        messagebox.showerror("Error", "Please fill in all fields")
    else:
        is_ok=messagebox.askokcancel(title=web,message=f"These are the details entered: \nEmail : {email}"
                                                 f"\nPassword : {password} \nIsit ok to run")

        if is_ok:
            try:
                file = open('add.json', 'r')
                data=json.load(file)
            except FileNotFoundError:
                file = open('add.json', 'w')
                json.dump(new_data,file)
            else:
                data.update(new_data)
                file = open('add.json', 'w')
                json.dump(new_data,file)
            finally:
                email_entry.delete(0, END)
                website_entry.delete(0, END)
                password_entry.delete(0, END)
                email_entry.insert(0, 'loksai3012@gmail.com')


            # print(data)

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

search_button=Button(text="Search",width=14,bg="white",highlightbackground='white',command=find_password)
search_button.grid(column=2,row=1)

website_entry=Entry(width=21,bg="white",fg='black',highlightthickness=0)
website_entry.grid(column=1,row=1,)
website_entry.focus()

email_entry=Entry(width=39,bg="white",fg='black',highlightthickness=0)
email_entry.grid(column=1,row=2,columnspan=2)
email_entry.insert(0,'loksai3012@gmail.com')


password_entry=Entry(width=21,bg="white",fg='black',highlightthickness=0,)
password_entry.grid(column=1,row=3,columnspan=1)




window.mainloop()