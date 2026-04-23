import tkinter as tk
from gui import EncryptoLabGUI

def main():
    root = tk.Tk()
    app = EncryptoLabGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()