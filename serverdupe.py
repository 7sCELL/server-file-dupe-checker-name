import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

def list_files(directory):
    """Return a set of filenames in a directory (recursively)."""
    filenames = set()
    for root, _, files in os.walk(directory):
        for name in files:
            filenames.add(name)
    return filenames

def compare_dirs(dir1, dir2):
    """Compare filenames in two dirs and return duplicates."""
    files1 = list_files(dir1)
    files2 = list_files(dir2)
    return sorted(files1.intersection(files2))

def select_directory(entry):
    path = filedialog.askdirectory()
    if path:
        entry.delete(0, tk.END)
        entry.insert(0, path)

def run_compare(dir1_entry, dir2_entry, output):
    dir1 = dir1_entry.get().strip()
    dir2 = dir2_entry.get().strip()

    if not os.path.isdir(dir1) or not os.path.isdir(dir2):
        messagebox.showerror("Error", "Please select valid directories.")
        return

    output.delete(1.0, tk.END)

    duplicates = compare_dirs(dir1, dir2)

    if duplicates:
        output.insert(tk.END, "Duplicate filenames found:\n\n")
        for name in duplicates:
            output.insert(tk.END, f"{name}\n")
    else:
        output.insert(tk.END, "No duplicate filenames found.")

def main():
    root = tk.Tk()
    root.title("Duplicate Filename Finder")

    frm = tk.Frame(root, padx=10, pady=10)
    frm.pack(fill="both", expand=True)

    tk.Label(frm, text="Directory 1:").grid(row=0, column=0, sticky="w")
    dir1_entry = tk.Entry(frm, width=50)
    dir1_entry.grid(row=0, column=1)
    tk.Button(frm, text="Browse", command=lambda: select_directory(dir1_entry)).grid(row=0, column=2)

    tk.Label(frm, text="Directory 2:").grid(row=1, column=0, sticky="w")
    dir2_entry = tk.Entry(frm, width=50)
    dir2_entry.grid(row=1, column=1)
    tk.Button(frm, text="Browse", command=lambda: select_directory(dir2_entry)).grid(row=1, column=2)

    output = tk.Text(frm, height=20, width=80)
    output.grid(row=2, column=0, columnspan=3)

    tk.Button(frm, text="Compare", command=lambda: run_compare(dir1_entry, dir2_entry, output)).grid(row=3, column=0, columnspan=3, pady=10)

    root.mainloop()

if __name__ == "__main__":
    main()
