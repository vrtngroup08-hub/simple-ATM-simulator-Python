import tkinter as tk
from tkinter import messagebox, font
import datetime

# Assignment 3: ATM Simulator
# Objective: Build a simple ATM simulator in Tkinter.

class ATMSimulator:
    def __init__(self, root):
        self.root = root
        self.root.title("Secure ATM Simulator")
        self.root.geometry("500x550")
        self.root.configure(bg="#2d3436")
        
        # State
        self.balance = 10000.00  # Initial balance in LKR
        self.pin = "1234"        # Default PIN
        self.history = []
        
        # Fonts 
        self.title_font = font.Font(family="Courier", size=24, weight="bold")
        self.label_font = font.Font(family="Helvetica", size=12)
        self.digit_font = font.Font(family="Courier", size=18, weight="bold")
        
        self.main_container = tk.Frame(self.root, bg="#2d3436", pady=20)
        self.main_container.pack(expand=True, fill="both")
        
        self.show_login_screen()

    def clear_screen(self):
        for widget in self.main_container.winfo_children():
            widget.destroy()

    def show_login_screen(self):
        self.clear_screen()
        
        # Logo/Header
        tk.Label(self.main_container, text="BANK OF PYTHON", font=self.title_font, 
                 bg="#2d3436", fg="#00b894", pady=30).pack()
        
        tk.Label(self.main_container, text="PLEASE ENTER YOUR PIN", font=self.label_font, 
                 bg="#2d3436", fg="white").pack(pady=10)
        
        self.pin_var = tk.StringVar()
        self.pin_entry = tk.Entry(self.main_container, textvariable=self.pin_var, show="*", 
                                  font=self.digit_font, justify="center", width=10, 
                                  relief="flat", bg="#636e72", fg="white")
        self.pin_entry.pack(pady=10)
        self.pin_entry.focus_set()
        
        # Login Button
        tk.Button(self.main_container, text="LOGIN", command=self.validate_pin, 
                  font=self.label_font, bg="#00b894", fg="white", 
                  padx=40, pady=10, relief="flat", cursor="hand2").pack(pady=20)
        
        tk.Label(self.main_container, text="(Default PIN: 1234)", font=("Helvetica", 9), 
                 bg="#2d3436", fg="#b2bec3").pack()

    def validate_pin(self):
        if self.pin_var.get() == self.pin:
            self.show_dashboard()
        else:
            messagebox.showerror("Error", "Invalid PIN. Please try again.")
            self.pin_var.set("")

    def show_dashboard(self):
        self.clear_screen()
        
        # Header
        tk.Label(self.main_container, text="WELCOME BACK", font=("Helvetica", 14, "bold"), 
                 bg="#2d3436", fg="#00b894").pack(pady=10)
        
        # Balance Display
        self.balance_label = tk.Label(self.main_container, text=f"BALANCE: LKR {self.balance:,.2f}", 
                                      font=self.digit_font, bg="#2d3436", fg="white")
        self.balance_label.pack(pady=20)
        
        # Action Buttons Frame
        btn_frame = tk.Frame(self.main_container, bg="#2d3436")
        btn_frame.pack(pady=10)
        
        btn_style = {"font": self.label_font, "bg": "#0984e3", "fg": "white", 
                     "width": 15, "pady": 10, "relief": "flat", "cursor": "hand2"}
        
        tk.Button(btn_frame, text="DEPOSIT", command=self.handle_deposit, **btn_style).grid(row=0, column=0, padx=10, pady=10)
        tk.Button(btn_frame, text="WITHDRAW", command=self.handle_withdraw, **btn_style).grid(row=0, column=1, padx=10, pady=10)
        tk.Button(btn_frame, text="HISTORY", command=self.show_history, **btn_style).grid(row=1, column=0, padx=10, pady=10)
        tk.Button(btn_frame, text="LOGOUT", command=self.show_login_screen, **btn_style, bg="#d63031").grid(row=1, column=1, padx=10, pady=10)

    def handle_deposit(self):
        amount = self.ask_amount("Deposit")
        if amount:
            self.balance += amount
            self.add_to_history("Deposit", amount)
            self.update_balance_ui()
            messagebox.showinfo("Success", f"Deposited LKR {amount:,.2f} successfully.")

    def handle_withdraw(self):
        amount = self.ask_amount("Withdraw")
        if amount:
            if amount > self.balance:
                messagebox.showerror("Insufficient Funds", "You do not have enough balance for this withdrawal.")
            else:
                self.balance -= amount
                self.add_to_history("Withdraw", amount)
                self.update_balance_ui()
                messagebox.showinfo("Success", f"Withdrew LKR {amount:,.2f} successfully.")

    def ask_amount(self, action):
        # Create a small popup for input
        dialog = tk.Toplevel(self.root)
        dialog.title(f"ATM - {action}")
        dialog.geometry("300x150")
        dialog.configure(bg="#2d3436")
        
        tk.Label(dialog, text=f"Enter amount to {action.lower()}:", bg="#2d3436", fg="white").pack(pady=10)
        val_var = tk.StringVar()
        entry = tk.Entry(dialog, textvariable=val_var, justify="center")
        entry.pack(pady=5)
        entry.focus_set()
        
        result = [None]
        
        def on_confirm():
            try:
                val = float(val_var.get())
                if val <= 0: raise ValueError
                result[0] = val
                dialog.destroy()
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid positive number.")
        
        tk.Button(dialog, text="Confirm", command=on_confirm, bg="#00b894", fg="white").pack(pady=10)
        self.root.wait_window(dialog)
        return result[0]

    def add_to_history(self, type, amount):
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append(f"[{timestamp}] {type}: LKR {amount:,.2f}")

    def update_balance_ui(self):
        self.balance_label.config(text=f"BALANCE: LKR {self.balance:,.2f}")

    def show_history(self):
        history_window = tk.Toplevel(self.root)
        history_window.title("Transaction History")
        history_window.geometry("400x400")
        history_window.configure(bg="#2d3436")
        
        tk.Label(history_window, text="TRANSACTION HISTORY", font=("Helvetica", 12, "bold"), 
                 bg="#2d3436", fg="#00b894", pady=10).pack()
        
        txt = tk.Text(history_window, bg="#636e72", fg="white", font=("Courier", 10))
        txt.pack(expand=True, fill="both", padx=10, pady=10)
        
        if not self.history:
            txt.insert("end", "No transactions found.")
        else:
            for item in self.history:
                txt.insert("end", item + "\n")
        txt.config(state="disabled")

if __name__ == "__main__":
    root = tk.Tk()
    app = ATMSimulator(root)
    root.mainloop()
