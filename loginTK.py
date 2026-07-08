
import tkinter as tk
from tkinter import messagebox

# تابع بررسی اطلاعات ورود
def login():
    username = entry_user.get()
    password = entry_pass.get()

    if username == "admin" and password == "1234":
        messagebox.showinfo("ورود موفق", "خوش آمدید!")
    else:
        messagebox.showerror("خطا", "نام کاربری یا رمز عبور اشتباه است.")

# پنجره اصلی
root = tk.Tk()
root.title("Glass Login")
root.geometry("420x520")
root.configure(bg="#e8f2ff")
root.resizable(False, False)

# فرم
frame = tk.Frame(root, bg="white", bd=0)
frame.place(relx=0.5, rely=0.5, anchor="center", width=320, height=380)

# عنوان
title = tk.Label(
    frame,
    text="Welcome Back",
    font=("Segoe UI", 18, "bold"),
    bg="white"
)
title.pack(pady=20)

subtitle = tk.Label(
    frame,
    text="Please login to your account",
    font=("Segoe UI", 10),
    bg="white",
    fg="gray"
)
subtitle.pack()

# نام کاربری
tk.Label(
    frame,
    text="Username",
    bg="white"
).pack(anchor="w", padx=30, pady=(20, 5))

entry_user = tk.Entry(frame, font=("Segoe UI", 11))
entry_user.pack(ipady=6, ipadx=40)

# رمز عبور
tk.Label(
    frame,
    text="Password",
    bg="white"
).pack(anchor="w", padx=30, pady=(15, 5))

entry_pass = tk.Entry(
    frame,
    show="*",
    font=("Segoe UI", 11)
)
entry_pass.pack(ipady=6, ipadx=40)

# گزینه Remember me
remember = tk.IntVar()

tk.Checkbutton(
    frame,
    text="Remember me",
    variable=remember,
    bg="white"
).pack(anchor="w", padx=30, pady=10)

# دکمه ورود
btn = tk.Button(
    frame,
    text="Login",
    bg="#4A90E2",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    command=login
)
btn.pack(fill="x", padx=30, pady=10)

root.mainloop()