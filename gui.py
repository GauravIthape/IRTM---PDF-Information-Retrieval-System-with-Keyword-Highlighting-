import tkinter as tk
from tkinter import ttk, messagebox
import os
from search_engine import search_word_detailed

PDF_FOLDER = "pdfs"

def get_pdf_list():
    return [f for f in os.listdir(PDF_FOLDER) if f.endswith(".pdf")]

def detailed_search():
    keyword = entry.get()
    filename = pdf_combo.get()

    if not keyword:
        messagebox.showerror("Error", "Please enter a keyword")
        return

    total, results = search_word_detailed(keyword, filename)

    result_box.config(state="normal")
    result_box.delete(1.0, tk.END)
    result_box.insert(tk.END, f"🔍 Total Occurrences: {total}\n\n")

    for r in results:
        result_box.insert(
            tk.END,
            f"📄 Page: {r['page']} | Line: {r['line_no']} | Count: {r['count']}\n"
            f"{r['line_text']}\n\n"
        )

    result_box.config(state="disabled")


# ---------------- GUI DESIGN ----------------

root = tk.Tk()
root.title("PDF Search Engine with Keyword Locator")
root.geometry("950x650")
root.config(bg="#f4f6f7")

# Title
title = tk.Label(
    root,
    text="PDF Search Engine with Keyword Highlighting",
    font=("Helvetica", 20, "bold"),
    bg="#2c3e50",
    fg="white",
    pady=10
)
title.pack(fill="x")

# Input Frame
input_frame = tk.Frame(root, bg="#f4f6f7", pady=20)
input_frame.pack()

tk.Label(input_frame, text="Enter Keyword:", font=("Arial", 12), bg="#f4f6f7").grid(row=0, column=0, padx=10, pady=5)
entry = tk.Entry(input_frame, width=40, font=("Arial", 12))
entry.grid(row=0, column=1, padx=10)

tk.Label(input_frame, text="Select PDF:", font=("Arial", 12), bg="#f4f6f7").grid(row=1, column=0, padx=10, pady=5)
pdf_combo = ttk.Combobox(input_frame, values=get_pdf_list(), width=38, font=("Arial", 12))
pdf_combo.grid(row=1, column=1, padx=10)

search_btn = tk.Button(
    input_frame,
    text="Search Word",
    font=("Arial", 12, "bold"),
    bg="#27ae60",
    fg="white",
    padx=20,
    command=detailed_search
)
search_btn.grid(row=2, columnspan=2, pady=15)

# Result Frame
result_frame = tk.Frame(root)
result_frame.pack(pady=10, fill="both", expand=True)

scrollbar = tk.Scrollbar(result_frame)
scrollbar.pack(side="right", fill="y")

result_box = tk.Text(
    result_frame,
    wrap="word",
    font=("Consolas", 11),
    yscrollcommand=scrollbar.set,
    state="disabled"
)
result_box.pack(fill="both", expand=True)
scrollbar.config(command=result_box.yview)

root.mainloop()