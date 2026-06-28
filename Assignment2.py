import tkinter as tk
from tkinter import messagebox, font

# Assignment 2: Currency Exchange App
# Objective: Build a simple currency exchange app using Tkinter.

# Conversion Rates (as of April 2026):
# 1 USD = 315.0 LKR
# 1 GBP = 435.0 LKR
# 1 AUD = 225.0 LKR

class CurrencyConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Currency Exchange App")
        self.root.geometry("400x350")
        self.root.configure(bg="#f0f4f8")
        self.root.resizable(False, False)

        # Custom Fonts
        self.header_font = font.Font(family="Helvetica", size=18, weight="bold")
        self.label_font = font.Font(family="Helvetica", size=12)
        self.result_font = font.Font(family="Helvetica", size=14, weight="bold")

        # UI Components
        self.create_widgets()

    def create_widgets(self):
        # Header
        header = tk.Label(self.root, text="Currency Converter", font=self.header_font, 
                          bg="#f0f4f8", fg="#2d3436", pady=20)
        header.pack()

        # Input Frame
        input_frame = tk.Frame(self.root, bg="#f0f4f8")
        input_frame.pack(pady=10)

        tk.Label(input_frame, text="Amount in LKR:", font=self.label_font, bg="#f0f4f8").grid(row=0, column=0, padx=5, pady=5)
        self.amount_entry = tk.Entry(input_frame, font=self.label_font, width=15, relief="solid", bd=1)
        self.amount_entry.grid(row=0, column=1, padx=5, pady=5)

        # Dropdown for Currency
        tk.Label(input_frame, text="Target Currency:", font=self.label_font, bg="#f0f4f8").grid(row=1, column=0, padx=5, pady=5)
        
        self.target_currency = tk.StringVar(self.root)
        self.target_currency.set("USD")  # Default value
        
        options = ["GBP", "USD", "AUD"]
        self.option_menu = tk.OptionMenu(input_frame, self.target_currency, *options)
        self.option_menu.config(font=self.label_font, width=12, bg="white", activebackground="#dfe6e9")
        self.option_menu.grid(row=1, column=1, padx=5, pady=5)

        # Convert Button
        self.convert_button = tk.Button(self.root, text="Convert", command=self.perform_conversion, 
                                        font=self.label_font, bg="#0984e3", fg="white", 
                                        padx=20, pady=5, relief="flat", cursor="hand2")
        self.convert_button.pack(pady=20)

        # Result Display
        self.result_label = tk.Label(self.root, text="", font=self.result_font, bg="#f0f4f8", fg="#d63031")
        self.result_label.pack(pady=10)

    def perform_conversion(self):
        try:
            amount_lkr = float(self.amount_entry.get())
            currency = self.target_currency.get()
            
            # Conversion rates
            rates = {
                "USD": 315.0,
                "GBP": 435.0,
                "AUD": 225.0
            }
            
            # Calculate conversion: Result = LKR / Rate
            rate = rates.get(currency)
            converted_amount = amount_lkr / rate
            
            symbol = {"USD": "$", "GBP": "£", "AUD": "A$"}.get(currency, "")
            
            self.result_label.config(text=f"Converted: {symbol}{converted_amount:,.2f}")
            
        except ValueError:
            messagebox.showerror("Input Error", "Please enter a valid numeric amount.")

if __name__ == "__main__":
    root = tk.Tk()
    app = CurrencyConverterApp(root)
    root.mainloop()
