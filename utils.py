import tkinter as tk

def copy_to_clipboard(root, widget, label="Text"):
    """Copy text from a widget to the clipboard."""
    content = widget.get("1.0", tk.END).strip()
    if not content:
        tk.messagebox.showinfo("Empty", f"No {label} to copy.")
        return
    root.clipboard_clear()
    root.clipboard_append(content)
    root.update()
    tk.messagebox.showinfo("Copied", f"{label} copied to clipboard.")
