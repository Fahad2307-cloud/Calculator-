import tkinter as tk
from tkinter import messagebox
import math

class ScientificCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Gemini Sci-Calc Pro")
        self.root.geometry("400x620")
        self.root.configure(bg="#1e1e1e")

        self.expression = ""
        self.display_var = tk.StringVar()

        # --- Display ---
        self.display = tk.Entry(root, textvariable=self.display_var, font=("Arial", 28), 
                                bg="#2d2d2d", fg="#ffffff", bd=0, justify="right", insertbackground="white")
        self.display.pack(expand=True, fill="both", padx=10, pady=20)

        # --- Button Frame ---
        self.btn_frame = tk.Frame(root, bg="#1e1e1e")
        self.btn_frame.pack(expand=True, fill="both")

        self.setup_buttons()

    def setup_buttons(self):
        # Layout: Scientific functions top, numbers bottom
        buttons = [
            'sin', 'cos', 'tan', 'exp',
            '√', 'x²', '(', ')',
            'AC', 'Del', '/', '*',
            '7', '8', '9', '-',
            '4', '5', '6', '+',
            '1', '2', '3', '=',
            '0', '.', 'π', 'log'
        ]

        row, col = 0, 0
        for btn_text in buttons:
            # Color styling
            bg_color = "#333333" # Default
            if btn_text in ['AC', 'Del']: bg_color = "#ff5555" # Red for clearing
            elif btn_text == '=': bg_color = "#4caf50" # Green for result
            elif not btn_text.isdigit() and btn_text != '.': bg_color = "#444444" # Function keys

            btn = tk.Button(self.btn_frame, text=btn_text, font=("Arial", 14, "bold"),
                            bg=bg_color, fg="white", bd=0, relief="flat",
                            command=lambda x=btn_text: self.on_click(x))
            btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
            
            col += 1
            if col > 3:
                col = 0
                row += 1

        # Configure grid weights so buttons resize
        for i in range(7): self.btn_frame.rowconfigure(i, weight=1)
        for i in range(4): self.btn_frame.columnconfigure(i, weight=1)

    def on_click(self, char):
        if char == 'AC':
            self.expression = ""
        elif char == 'Del':
            self.expression = self.expression[:-1]
        elif char == '=':
            try:
                # Mapping symbols to math library
                expr = self.expression.replace('√', 'math.sqrt(').replace('π', 'math.pi')
                expr = expr.replace('sin', 'math.sin(math.radians(').replace('cos', 'math.cos(math.radians(')
                expr = expr.replace('tan', 'math.tan(math.radians(').replace('log', 'math.log10(')
                expr = expr.replace('x²', '**2').replace('exp', '**')
                
                # Check for unclosed parentheses in trig/sqrt conversions
                open_count = expr.count('(')
                close_count = expr.count(')')
                if open_count > close_count:
                    expr += ')' * (open_count - close_count)

                self.expression = str(round(eval(expr), 8))
            except Exception:
                messagebox.showerror("Error", "Check your syntax!")
                self.expression = ""
        else:
            self.expression += str(char)
        
        self.display_var.set(self.expression)

if __name__ == "__main__":
    root = tk.Tk()
    ScientificCalculator(root)
    root.mainloop()
