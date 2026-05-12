from tkinter import *
from tkinter import messagebox
# LOGIN FUNCTION


def open_reg_win():
    reg_win = Toplevel(root)
    reg_win.title("Registration Form")
    reg_win.geometry("400x350")
    # to not change the window size (width, height)
    reg_win.resizable(False, False)
    reg_win.grab_set()  # making our root window a modal

    Label(reg_win, text="Registration Form",
          font=("Arial", 16, "bold")).pack(pady=10)

    Label(reg_win, text="Username").pack(pady=5)
    entry_reg_uname = Entry(reg_win, width=30)
    entry_reg_uname.pack()

    Label(reg_win, text="Email").pack(pady=5)
    entry_reg_email = Entry(reg_win, width=30)
    entry_reg_email.pack()

    Label(reg_win, text="Password").pack(pady=5)
    entry_reg_pass = Entry(reg_win, width=30, show="*")
    entry_reg_pass.pack()

    Label(reg_win, text="Confirm Password").pack(pady=5)
    entry_reg_cpass = Entry(reg_win, width=30, show="*")
    entry_reg_cpass.pack()

    def register():
        uname = entry_reg_uname.get()
        email = entry_reg_email.get()
        password = entry_reg_pass.get()
        cpass = entry_reg_cpass.get()

        if uname == "" or email == "" or password == "" or cpass == "":
            messagebox.showerror("Error", "All fields are required!😡")
            return
        if password != cpass:
            messagebox.showerror("Error", "Password do not match!😡")
            return

        try:
            with open("users.txt", "r") as file:
                for line in file:
                    stored_uname = line.strip().split(", ")[0]
                    if uname == stored_uname:
                        messagebox.showerror(
                            "Error", "Username already exists.")
                        return

        except:
            pass

        with open("users.txt", "a") as file:
            file.write(f"{uname}, {email}, {password}\n")

        messagebox.showinfo("Success", "Registration Successful!")
        reg_win.destroy()

    Button(reg_win, text="Register", bg="purple",
           fg="white", command=register).pack(pady=20)


def login():
    uname = entry_login_uname.get()
    password = entry_login_pass.get()

    if uname == "" or password == "":
        messagebox.showerror("Error", "All fields are required.")
        return

    with open("users.txt", "r") as file:
        for line in file:
            stored_uname = line.strip().split(", ")[0]
            stored_pass = line.strip().split(", ")[2]
            if uname == stored_uname and password == stored_pass:
                messagebox.showinfo("Success", "Login Successful!")
                # open_home_win(uname)
                return
        messagebox.showerror("Error", "Invalid Username or Password.")


# MAIN PROGRAM (Login Form)
root = Tk()
root.title("Login Form")
root.geometry("350x250")
root.resizable(False, False)

Label(root, text="Login Form", font=("Arial", 16, "bold")).pack(
    pady=10)  # bold and strong | italic or emphasize

Label(root, text="Username").pack(pady=5)
entry_login_uname = Entry(root, width=30)
entry_login_uname.pack()

Label(root, text="Password").pack(pady=5)
entry_login_pass = Entry(root, width=30, show="*")
entry_login_pass.pack()

# entry_login_pass.configure

Button(root, text="Login", width=15, bg="green",
       fg="white", command=login).pack(pady=10)
Button(root, text="Register", width=15,
       bg="purple", fg="white", command=open_reg_win).pack()

root.mainloop()
