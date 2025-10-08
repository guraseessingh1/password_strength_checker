import tkinter as tk
from tkinter import ttk 
from tkinter import messagebox

MIN_LENGTH = 8
SPECIAL_CHARS = "!@#$%^&*()-+=_[]{}|:;\"'<>,./?£" 

def check_password_strength(password):

    feedback = []
    is_secure = True
    strength_score = 0

    if len(password) < MIN_LENGTH:
        feedback.append(f"❌ Must be at least {MIN_LENGTH} characters long.")
        is_secure = False
    else:
        strength_score += 1
        feedback.append(f"✅ Length requirement met.")

    if any(c.isupper() for c in password):
        strength_score += 1
        feedback.append("✅ Contains uppercase letters.")
    else:
        feedback.append("❌ Should include at least one uppercase letter (A-Z).")
        is_secure = False

    if any(c.islower() for c in password):
        strength_score += 1
        feedback.append("✅ Contains lowercase letters.")
    else:
        feedback.append("❌ Should include at least one lowercase letter (a-z).")
        is_secure = False

    if any(c.isdigit() for c in password):
        strength_score += 1
        feedback.append("✅ Contains numbers.")
    else:
        feedback.append("❌ Should include at least one number (0-9).")
        is_secure = False

    if any(c in SPECIAL_CHARS for c in password):
        strength_score += 1
        feedback.append("✅ Contains special characters.")
    else:
        feedback.append("❌ Should include at least one special character (like !@#$%).")
        is_secure = False

    return is_secure, feedback, strength_score

def run_check():
    """
    Retrieves the password, runs the check logic, and updates the Text widget.
    """
    password = password_var.get()
    
    if not password:
        messagebox.showwarning("Input Error", "Please enter a password to check.")
    else:
        is_secure, feedback_list, score = check_password_strength(password)

        output = [f"Password Score: {score} / 5"]
        output.extend(feedback_list)

        if is_secure:
            verdict = "\n\n🎉 GREAT JOB! Your password is considered SECURE!"
            color = 'green'
        else:
            verdict = "\n\n⚠️ UNSAFE! Your password needs improvement. Follow the '❌' suggestions above to make it stronger.\nTip: A strong password is easy for *you* to remember but hard for a computer to guess (e.g., a long phrase)."
            color = 'red'
    
        output.append(verdict)
        
        display_results("\n".join(output), color)

def display_results(content, color):
    """Helper function to clear and insert new content into the Text widget."""
    results_text_widget.config(state=tk.NORMAL) # Enable editing/config
    results_text_widget.delete('1.0', tk.END) # Clear all previous content
    
  
    results_text_widget.insert(tk.END, content) 
    
    results_text_widget.config(fg=color) 
    
    results_text_widget.config(state=tk.DISABLED)

window = tk.Tk()
window.title("🔒 Password Strength Checker")
window.geometry("500x350")
window.columnconfigure(1, weight=1) # Makes the column for the text widget expand

password_var = tk.StringVar()

title_label = ttk.Label(window, text="Python Password Strength Checker", 
                        foreground="black", background="white", font=("Ariel", 20)) 
title_label.grid(column=1, row=1, columnspan=2, padx=10, pady=10, sticky='ew')

password_label = ttk.Label(window, text="Enter Password:", width=15, foreground="black", background="white")
password_label.grid(column=1, row=2, padx=5, pady=10, sticky='w')

password_entry = ttk.Entry(window, textvariable=password_var, show="*")
password_entry.grid(column=2, row=2, padx=10, pady=10, sticky='ew')

check_button = ttk.Button(window, text="Check Strength", width=20, command=run_check)
check_button.grid(column=1, row=3, columnspan=2, pady=10)

report_label = ttk.Label(window, text="--- Strength Report ---", font=('Arial', 10, 'bold'), foreground="black")
report_label.grid(column=1, row=4, columnspan=2, pady=(10, 5), sticky='ew')

results_frame = ttk.Frame(window)
results_frame.grid(column=1, row=5, columnspan=2, padx=10, pady=5, sticky='nsew')
window.rowconfigure(5, weight=1) # Makes the results area expand vertically

scrollbar = ttk.Scrollbar(results_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

results_text_widget = tk.Text(results_frame, height=8, wrap='word', 
                                   yscrollcommand=scrollbar.set, 
                                   font=('Courier New', 10), padx=5, pady=5, 
                                   bg='white', fg='black')
results_text_widget.pack(side=tk.LEFT, fill='both', expand=True)

scrollbar.config(command=results_text_widget.yview)

display_results("Enter a password and click 'Check Strength' to see the report.", 'gray')

if __name__ == "__main__":
    window.mainloop()