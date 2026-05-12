from tkinter import *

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
       fg="white", command="").pack(pady=10)
Button(root, text="Register", width=15,
       bg="blue", fg="white", command="").pack()

root.mainloop()
