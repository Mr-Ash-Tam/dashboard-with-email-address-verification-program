#import of module
import tkinter as tk

#creation of window
window = tk.Tk()
window.title("Email address verification")
window.geometry("600x400")

#label
label = tk.Label(window, text="Welcome To Email Address Verification! ", font=("Arial", 18))
label.pack(pady=20)

#first name input
tk.Label(window, text="First Name: ").pack()
first_name_entry = tk.Entry(window)
first_name_entry.pack()

#last name input
tk.Label(window, text="Last Name: ").pack()
last_name_entry = tk.Entry(window)
last_name_entry.pack()

#email input
tk.Label(window, text="Email: ").pack()
email_entry = tk.Entry(window)
email_entry.pack()

#password input
tk.Label(window, text="Password: ").pack()
password_entry = tk.Entry(window, show="*")   # hides password
password_entry.pack()

#pady distance
pady_distance = tk.Label(window)
pady_distance.pack(pady=10)

#output label (for messages)
output_label = tk.Label(window, text="", font=("Arial", 12))
output_label.pack(pady=10)


#dashboard
def open_dashboard():
    window.destroy()   

    dashboard = tk.Tk()
    dashboard.title("Dashboard")
    dashboard.geometry("500x400")

    tk.Label(dashboard, text="Welcome to your Dashboard!", font=("Arial", 16)).pack(pady=20)

    # calculator
    def open_calculator():
        calc = tk.Toplevel(dashboard)
        calc.title("Calculator")
        calc.geometry("400x300")

        tk.Label(calc, text="Enter first number:").pack()
        num1_entry = tk.Entry(calc)
        num1_entry.pack()

        tk.Label(calc, text="Enter second number:").pack()
        num2_entry = tk.Entry(calc)
        num2_entry.pack()

        result_label = tk.Label(calc, text="", font=("Arial", 12))
        result_label.pack(pady=10)

        def calculate():
            try:
                a = int(num1_entry.get())
                b = int(num2_entry.get())
                result = (
                    f"Addition: {a + b}\n"
                    f"Subtraction: {a - b}\n"
                    f"Multiplication: {a * b}\n"
                    f"Division: {a / b}\n"
                    f"Exponent: {a ** b}\n"
                    f"Integer Division: {a // b}"
                )
                result_label.config(text=result)
            except Exception as e:
                result_label.config(text=f"Error: {e}")

        tk.Button(calc, text="Calculate", command=calculate).pack(pady=10)

    #notepad
    def open_notepad():
        note = tk.Toplevel(dashboard)
        note.title("Notepad")
        note.geometry("400x300")

        text_area = tk.Text(note, wrap="word")
        text_area.pack(expand=True, fill="both")
    #timer
    def open_timer():
        timer = tk.Toplevel(dashboard)
        timer.title("Timer")
        timer.geometry("400x400")

        tk.Label(timer, text="Enter time in seconds: ", font=("Arial", 12)).pack(pady=10)
        entry = tk.Entry(timer)
        entry.pack()
        
        label = tk.Label(timer, text="0", font=("Arial", 30))
        label.pack(pady=20)

        def start_timer():
            try:
                total=int(entry.get())
                countdown(total)
            except:
                label.config(text="Invalid Time")

        def countdown(count):
            if count > 0:
                label.config(text=str(count))
                timer.after(1000, countdown, count - 1)
            else:
                label.config(text="time's up!")
        
        tk.Button(timer, text="Start", command=start_timer).pack(pady=10)
        
            

    # Dashboard buttons
    tk.Button(dashboard, text="Open Calculator", command=open_calculator).pack(pady=5)
    tk.Button(dashboard, text="Open Notepad", command=open_notepad).pack(pady=5)
    tk.Button(dashboard, text="Open Timer", command=open_timer).pack(pady=5)
    tk.Button(dashboard, text="Logout", command=dashboard.destroy).pack(pady=5)
    

    dashboard.mainloop()


# verify
def verify():
    first_name = first_name_entry.get()
    last_name = last_name_entry.get()
    email = email_entry.get()
    password = password_entry.get()

    # email
    if email == "ashtam@gmail.com":
        pass
    elif email == "fahmida@gmail.com":
        pass
    elif email == "ibrahimkhan@gmail.com":
        pass
    else:
        output_label.config(text="Sorry, the email address you entered is invalid", fg="red")
        return

    # password check
    if password in ["1211", "9187", "13579"]:
        output_label.config(text="Login successful", fg="green")
        window.after(1000, open_dashboard)  
    else:
        output_label.config(text="Sorry, the password you entered is invalid", fg="red")


#login button
login_button = tk.Button(window, text="LOGIN", command=verify)
login_button.pack(pady=5)

window.mainloop()
