import subprocess
import tkinter as tk
import tkinter.scrolledtext as tksc
from tkinter import filedialog
from tkinter.filedialog import asksaveasfilename

# Global variables for cross-function access
global command_textbox, url_entry

def do_command(command):
    global command_textbox
    
    url_val = url_entry.get()
    if (len(url_val) == 0):
        url_val = "::1"

    command_textbox.delete(1.0, tk.END)
    command_textbox.insert(tk.END, command + " working on " + url_val + "....\n")
    command_textbox.update()

    # Run the system command
    with subprocess.Popen(command + ' ' + url_val, stdout=subprocess.PIPE, bufsize=1, universal_newlines=True) as p:
        for line in p.stdout:
            command_textbox.insert(tk.END, line)
            command_textbox.update()

def mSave():
    filename = asksaveasfilename(defaultextension='.txt', filetypes=(('Text files', '*.txt'),('Python files', '*.py *.pyw'),('All files', '*.*')))
    if not filename:
        return
    with open(filename, mode='w') as file:
        text_to_save = command_textbox.get("1.0", tk.END)
        file.write(text_to_save)

# Function to cler the output textbox
def clear_text():
    command_textbox.delete(1.0, tk.END)

root = tk.Tk()
root.title("Network Shell Utility")
root.configure(bg="black") # Set main window background

# Main Title Label
title_label = tk.Label(root, text="NETWORK SHELL TOOL", font=("comic sans", 20, "bold"), fg="mediumpurple3", bg="black", pady=10)
title_label.pack()

# URL Entry Section
frame_URL = tk.Frame(root, pady=10, bg="black")
frame_URL.pack()

url_label = tk.Label(frame_URL, text="Enter a URL of interest: ", 
    font=("comic sans", 14),
    fg="mediumpurple3",
    bg="black")
url_label.pack(side=tk.LEFT)

url_entry = tk.Entry(frame_URL, font=("comic sans", 14), bg="white")
url_entry.pack(side=tk.LEFT)

# Output Box Section
frame_output = tk.Frame(root, bg="black")
frame_output.pack(pady=10)

command_textbox = tksc.ScrolledText(frame_output, height=12, width=80, font=("consolas", 10))
command_textbox.pack()

# Button Styles
btn_styles = {
    "font": ("comic sans", 10, "bold"),
    "bd": 0,
    "relief": "flat",
    "cursor": "heart",
    "bg": "white",
    "activebackground": "mediumpurple3",
    "width": 40  # Makes all buttons the same width
}

button_frame = tk.Frame(root, bg="black")
button_frame.pack(pady=10)

# Ping Button
ping_btn = tk.Button(button_frame, text="Check if URL is Active (Ping)", command=lambda: do_command("ping"), **btn_styles)
ping_btn.pack(pady=2)

# Tracert Button
tracert_btn = tk.Button(button_frame, text="Check Route to URL (Tracert)", command=lambda: do_command("tracert"), **btn_styles)
tracert_btn.pack(pady=2)

# NSLookup Button
nslookup_btn = tk.Button(button_frame, text="Check DNS Info (NSLookup)", command=lambda: do_command("nslookup"), **btn_styles)
nslookup_btn.pack(pady=2)

# Clear and Save Buttons (Grouped Together)
utility_frame = tk.Frame(root, bg="black")
utility_frame.pack(pady=10)

save_btn = tk.Button(utility_frame, text="Save Log", command=mSave, font=("comic sans", 10), bg="mediumpurple3", fg="white", width=15)
save_btn.pack(side=tk.LEFT, padx=5)

clear_btn = tk.Button(utility_frame, text="Clear Output", command=clear_text, font=("comic sans", 10), bg="gray", fg="white", width=15)
clear_btn.pack(side=tk.LEFT, padx=5)

root.mainloop()