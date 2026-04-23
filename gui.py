import tkinter as tk
from tkinter import messagebox, filedialog
from cipher_logic import *
from PIL import Image, ImageTk
import os
import datetime

class EncryptoLabGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("EncryptoLab 1.0")
        self.root.state('zoomed')
        self.root.configure(bg="#1e2921")

        # Styling constants
        self.FONT = ("Segoe UI", 13, "bold")
        self.TITLE_FONT = ("Segoe UI", 35, "bold")
        self.SUB_FONT = ("Segoe UI", 17, "bold", "italic")
        self.BG = "#1e1f29"
        self.SECONDARY_BG = "#2a2d3a"
        self.BTN_BG = "#5b5f97"
        self.TEXT_FG = "#e4ebeb"
        self.ACCENT = "#42f10c"
        self.HIGHLIGHT_BG = "#5b5f97"
        self.DESC_BG = "#47B127"

        # Cipher and utility instances
        self.ciphers = {
            "Caesar": CaesarCipher(),
            "Vigenère": VigenereCipher(),
            "Atbash": AtbashCipher(),
            "XOR": XORCipher(),
            "Substitution": SubstitutionCipher(),
            "Affine": AffineCipher(),
            "ROT13": ROT13Cipher()
        }
        self.image_cipher = ImageCipher()
        self.file_cipher = FileCipher()
        self.cryptanalysis = Cryptanalysis()

        # Icon paths for welcome screen
        self.icon_paths = {
            "Text Ciphers": "Images/encryption.png",
            "Image Encryption": "Images/text-to-image.png",
            "File Encryption": "Images/encrypted.png",
            "Cryptanalysis": "Images/secuirty.png",
            "Help": "Images/problem-solving.png",
            "Brute-Force": "Images/pentesting.png",
            "About": "Images/about.png",
            "New": "Images/sign_14026986.png",
        }

        # Log file setup
        self.log_file_path = "encrypto_lab_log.txt"
        with open(self.log_file_path, 'a', encoding='utf-8') as f:
            f.write(f"\n--- Session Started: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ---\n")

        # Bind mouse wheel for scrolling
        self.root.bind_all("<MouseWheel>", self._on_mousewheel)

        # Setup the welcome screen
        self.setup_welcome_screen()

    def _on_mousewheel(self, event):
        """Handle mouse wheel scrolling for specific widgets."""
        widget = self.root.winfo_containing(event.x_root, event.y_root)
        current_feature = self.current_feature.get()
        if current_feature == "Text Ciphers" and hasattr(self, 'cipher_canvas') and widget == self.cipher_canvas:
            self.cipher_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        elif hasattr(self, 'explain_text') and widget == self.explain_text:
            self.explain_text.yview_scroll(int(-1 * (event.delta / 120)), "units")
        elif hasattr(self, 'output_box') and widget == self.output_box:
            self.output_box.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def setup_welcome_screen(self):
        """Setup the welcome screen with feature cards."""
        if hasattr(self, 'feature_frame'):
            self.feature_frame.destroy()
        self.welcome_frame = tk.Frame(self.root, bg=self.BG)
        self.welcome_frame.pack(fill="both", expand=True)

        title_frame = tk.Frame(self.welcome_frame, bg=self.BG)
        title_frame.pack(fill="x", pady=(20, 10))
        tk.Label(
            title_frame,
            text="EncryptoLab 1.0",
            font=self.TITLE_FONT,
            bg=self.BG,
            fg="#39FF14"  
        ).pack(expand=True)

        
        tk.Label(
            title_frame,
                text="Master ciphers and encryption techniques, inspired by CrypTool",
                font=self.SUB_FONT,
                bg=self.BG,
                fg="#E6F7FF"
            ).pack(expand=True, pady=(0, 20))
       

        self.icon_frame = tk.Frame(self.welcome_frame, bg=self.BG)
        self.icon_frame.pack()

        options = [
            ("Text Ciphers", lambda: self.show_feature_tab("Text Ciphers")),
            ("Image Encryption", lambda: self.show_feature_tab("Image Encryption")),
            ("File Encryption", lambda: self.show_feature_tab("File Encryption")),
            ("Cryptanalysis", lambda: self.show_feature_tab("Cryptanalysis")),
            ("Brute-Force", lambda: self.show_feature_tab("Brute-Force")),
            ("Help", lambda: self.show_feature_tab("Help")),
            ("About", lambda: self.show_feature_tab("About")),
            ("New", lambda: self.show_feature_tab("New")),
        ]

        for idx, (label, command) in enumerate(options):
            row = idx // 4
            column = idx % 4
            self.create_icon_card(self.icon_frame, label, command, row=row, column=column)

    def create_icon_card(self, parent, label, command, row, column):
        """Create an icon card for the welcome screen."""
        frame = tk.Frame(parent, bg="#2a2d3a", bd=2, relief="raised")
        frame.grid(row=row, column=column, padx=30, pady=20)

        image_path = self.icon_paths.get(label, "")
        if os.path.exists(image_path):
            img = Image.open(image_path).resize((80, 80))
            photo = ImageTk.PhotoImage(img)
            icon_label = tk.Label(frame, image=photo, bg="#2a2d3a")
            icon_label.image = photo
            icon_label.pack(padx=10, pady=10)
        else:
            icon_label = tk.Label(frame, text="❔", font=("Segoe UI", 40), bg="#2a2d3a", fg=self.TEXT_FG)
            icon_label.pack(padx=10, pady=10)

        text_label = tk.Label(frame, text=label, font=self.FONT, bg="#2a2d3a", fg=self.TEXT_FG)
        text_label.pack(padx=10, pady=(0, 10))

        frame.bind("<Button-1>", lambda e: command())
        icon_label.bind("<Button-1>", lambda e: command())
        text_label.bind("<Button-1>", lambda e: command())

        def on_enter(e):
            frame.config(bg=self.HIGHLIGHT_BG)
            text_label.config(bg=self.HIGHLIGHT_BG)
            icon_label.config(bg=self.HIGHLIGHT_BG)

        def on_leave(e):
            frame.config(bg="#2a2d3a")
            text_label.config(bg="#2a2d3a")
            icon_label.config(bg="#2a2d3a")

        for widget in [frame, icon_label, text_label]:
            widget.bind("<Enter>", on_enter)
            widget.bind("<Leave>", on_leave)

    def show_feature_tab(self, feature):
        """Show the selected feature tab."""
        if hasattr(self, 'welcome_frame'):
            self.welcome_frame.destroy()
        if hasattr(self, 'feature_frame'):
            self.feature_frame.destroy()

        self.feature_frame = tk.Frame(self.root, bg=self.BG)
        self.feature_frame.pack(fill="both", expand=True)

        title_frame = tk.Frame(self.feature_frame, bg=self.BG)
        title_frame.pack(fill="x", pady=(20, 10))
        tk.Label(title_frame, text=f"{feature}", font=self.TITLE_FONT, bg=self.BG, fg=self.ACCENT).pack(expand=True)
        tk.Label(title_frame, text=f"{self.get_subtitle(feature)}", font=self.SUB_FONT, bg=self.BG, fg=self.TEXT_FG).pack(expand=True, pady=(0, 20))

        sidebar = tk.Frame(self.feature_frame, bg=self.SECONDARY_BG, width=150)
        sidebar.pack(side="left", fill="y", padx=5)
        tk.Label(sidebar, text="TOOLS", font=self.TITLE_FONT, bg=self.SECONDARY_BG, fg=self.ACCENT).pack(pady=10)
        tk.Button(sidebar, text="Back to Start", command=self.setup_welcome_screen,
                  bg=self.BTN_BG, fg=self.TEXT_FG, font=self.FONT).pack(pady=10)

        self.current_feature = tk.StringVar(value=feature)
        for f in ["Text Ciphers", "Image Encryption", "File Encryption", "Cryptanalysis", "Brute-Force", "Help", "About", "New"]:
            rb = tk.Radiobutton(sidebar, text=f, value=f, variable=self.current_feature,
                                command=lambda x=f: self.show_feature_tab(x), bg=self.SECONDARY_BG,
                                fg=self.TEXT_FG, font=self.FONT, selectcolor=self.HIGHLIGHT_BG,
                                activebackground=self.SECONDARY_BG, activeforeground=self.ACCENT)
            rb.pack(anchor="w", padx=10, pady=5)

        content_frame = tk.Frame(self.feature_frame, bg=self.BG)
        content_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        explain_frame = tk.Frame(self.feature_frame, bg=self.SECONDARY_BG, width=300)
        explain_frame.pack(side="right", fill="y", padx=5)
        tk.Label(explain_frame, text="Explanation Log", font=self.SUB_FONT, bg=self.SECONDARY_BG, fg=self.ACCENT).pack(pady=5)
        self.explain_text = tk.Text(explain_frame, height=20, width=20, bg=self.SECONDARY_BG,
                                    fg=self.TEXT_FG, font=self.FONT, wrap="word")
        explain_scrollbar = tk.Scrollbar(explain_frame, orient="vertical", command=self.explain_text.yview)
        self.explain_text.configure(yscrollcommand=explain_scrollbar.set)
        self.explain_text.pack(side="left", pady=5, padx=(5, 0), fill="y")
        explain_scrollbar.pack(side="right", fill="y")

        main_area = tk.Frame(content_frame, bg=self.BG)
        main_area.pack(fill="both", expand=True)

        if feature == "New":
            tk.Label(main_area, text="Please select an option from the TOOLS sidebar",
                     font=self.SUB_FONT, bg=self.BG, fg=self.TEXT_FG).pack(pady=20)
            self.current_feature.set("")
            self.update_explanation("Opened TOOLS sidebar. Please select an option to proceed")
        else:
            if feature == "Text Ciphers":
                self.setup_text_ciphers(main_area)
            elif feature == "Image Encryption":
                self.setup_image_encryption(main_area)
            elif feature == "File Encryption":
                self.setup_file_encryption(main_area)
            elif feature == "Cryptanalysis":
                self.setup_cryptanalysis(main_area)
            elif feature == "Brute-Force":
                self.setup_brute_force_direct(main_area)
            elif feature == "Help":
                self.setup_help(main_area)
            elif feature == "About":
                self.setup_about(main_area)

    def get_subtitle(self, feature):
        """Return the subtitle for a given feature."""
        subtitles = {
            "Text Ciphers": "Encrypt or decrypt text using various ciphers like Caesar, Vigenère, etc",
            "Image Encryption": "Encrypt or decrypt images by XORing pixel values with a key or using Enhanced ROT13 methods",
            "File Encryption": "Encrypt or decrypt files using AES with a password. Supports compression",
            "Cryptanalysis": "Analyze encrypted text using Known-Plaintext Attack or frequency analysis to uncover keys or patterns",
            "Brute-Force": "Perform brute-force decryption on various ciphers like Caesar, Vigenère, Image, File, etc",
            "Help": "Detailed guide on using EncryptoLab and its features",
            "About": "Learn about EncryptoLab 1.0, its purpose, and creators",
            "New": "Start a new task by selecting an option from the TOOLS sidebar"
        }
        return subtitles.get(feature, "")

    def add_description_block(self, parent, description):
        """Add a description block to the UI."""
        desc_frame = tk.Frame(parent, bg=self.DESC_BG, bd=1, relief="solid")
        desc_frame.pack(fill="x", pady=(0, 10), padx=5)
        desc_text = tk.Text(desc_frame, height=2, bg=self.DESC_BG, fg=self.TEXT_FG, font=self.FONT, wrap="word", borderwidth=0)
        desc_text.insert(tk.END, description)
        desc_text.config(state="disabled")
        desc_text.pack(padx=5, pady=5)

    def update_key_input(self, cipher_area):
        """Update the key input area based on the selected cipher."""
        if hasattr(self, 'key_frame'):
            self.key_frame.destroy()

        self.key_frame = tk.Frame(cipher_area, bg=self.BG)
        self.key_frame.pack(fill="x", pady=5)

        cipher_name = self.cipher_var.get()
        self.update_explanation(f"Updating key input for {cipher_name} cipher.")

        if cipher_name in ["Atbash", "ROT13"]:
            tk.Label(self.key_frame, text="Key: (Not required)", bg=self.BG, fg=self.TEXT_FG,
                     font=self.FONT).pack(anchor="w", pady=2)
        elif cipher_name == "Caesar":
            tk.Label(self.key_frame, text="Shift Value:", bg=self.BG, fg=self.TEXT_FG,
                     font=self.FONT).pack(anchor="w", pady=2)
            self.key_entry = tk.Entry(self.key_frame, width=20, bg=self.SECONDARY_BG, fg=self.TEXT_FG)
            self.key_entry.insert(0, "3")
            self.key_entry.pack(anchor="w", pady=2)
        elif cipher_name in ["Vigenère", "XOR"]:
            label_text = "Key (word, e.g., KEY for Vigenère, secret for XOR):"
            tk.Label(self.key_frame, text=label_text, bg=self.BG, fg=self.TEXT_FG,
                     font=self.FONT).pack(anchor="w", pady=2)
            self.key_entry = tk.Entry(self.key_frame, width=20, bg=self.SECONDARY_BG, fg=self.TEXT_FG)
            self.key_entry.pack(anchor="w", pady=2)
        elif cipher_name == "Substitution":
            tk.Label(self.key_frame, text="Key (26 unique letters, e.g., ZYXWV...):", bg=self.BG, fg=self.TEXT_FG,
                     font=self.FONT).pack(anchor="w", pady=2)
            self.key_entry = tk.Entry(self.key_frame, width=40, bg=self.SECONDARY_BG, fg=self.TEXT_FG)
            self.key_entry.insert(0, "ZYXWVUTSRQPONMLKJIHGFEDCBA")
            self.key_entry.pack(anchor="w", pady=2)
        elif cipher_name == "Affine":
            tk.Label(self.key_frame, text="Key (a, b integers, e.g., 5, 8; a must be coprime with 26):",
                     bg=self.BG, fg=self.TEXT_FG, font=self.FONT).pack(anchor="w", pady=2)
            key_subframe = tk.Frame(self.key_frame, bg=self.BG)
            key_subframe.pack(anchor="w")
            self.key_a_entry = tk.Entry(key_subframe, width=10, bg=self.SECONDARY_BG, fg=self.TEXT_FG)
            self.key_a_entry.insert(0, "5")
            self.key_a_entry.pack(side="left", padx=(0, 5), pady=2)
            tk.Label(key_subframe, text=",", bg=self.BG, fg=self.TEXT_FG, font=self.FONT).pack(side="left")
            self.key_b_entry = tk.Entry(key_subframe, width=10, bg=self.SECONDARY_BG, fg=self.TEXT_FG)
            self.key_b_entry.insert(0, "8")
            self.key_b_entry.pack(side="left", padx=(5, 0), pady=2)

    def setup_text_ciphers(self, main_area):
        """Setup the Text Ciphers section."""
        # Clear existing canvas if it exists
        if hasattr(self, 'cipher_canvas'):
            self.cipher_canvas.destroy()
            del self.cipher_canvas

        cipher_canvas = tk.Canvas(main_area, bg=self.BG, highlightthickness=0, height=600)
        cipher_scrollbar = tk.Scrollbar(main_area, orient="vertical", command=cipher_canvas.yview)
        cipher_area = tk.Frame(cipher_canvas, bg=self.BG)
        cipher_area.bind(
            "<Configure>",
            lambda e: cipher_canvas.configure(scrollregion=cipher_canvas.bbox("all"))
        )
        cipher_canvas.create_window((0, 0), window=cipher_area, anchor="nw")
        cipher_canvas.configure(yscrollcommand=cipher_scrollbar.set)
        cipher_canvas.pack(side="left", fill="both", expand=True)
        cipher_scrollbar.pack(side="right", fill="y")
        self.cipher_canvas = cipher_canvas

        self.add_description_block(cipher_area, "Text Ciphers: ✓ Encrypt or decrypt plain text using a variety of classical cipher techniques such as Caesar, Vigenère, Atbash, and more")

        cipher_frame = tk.Frame(cipher_area, bg=self.BG, bd=1, relief="groove")
        cipher_frame.pack(fill="x", pady=(5, 10))
        tk.Label(cipher_frame, text="Select Cipher:", bg=self.BG, fg=self.TEXT_FG,
                 font=(self.FONT[0], 12, "bold")).pack(anchor="w", padx=5, pady=2)

        canvas = tk.Canvas(cipher_frame, bg=self.BG, height=40, highlightthickness=0)
        scrollbar = tk.Scrollbar(cipher_frame, orient="horizontal", command=canvas.xview)
        cipher_scroll_frame = tk.Frame(canvas, bg=self.BG)
        cipher_scroll_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        canvas.create_window((0, 0), window=cipher_scroll_frame, anchor="nw")
        canvas.configure(xscrollcommand=scrollbar.set)
        canvas.pack(side="top", fill="x", padx=5, pady=2)
        scrollbar.pack(side="bottom", fill="x")

        cipher_tooltips = {
            "Caesar": "Shifts letters by a fixed number. Key: Integer (e.g., 3)",
            "Vigenère": "Uses a keyword for variable shifts. Key: Word (e.g., KEY)",
            "Atbash": "Reverses the alphabet (e.g., “A” → “Z”, “B” → “Y”). No key required.",
            "XOR": "Applies XOR with a key to each byte. Key: String (e.g., secret)",
            "Substitution": "Maps each letter to another. Key: 26 unique letters (e.g., ZYXWV...)",
            "Affine": "Uses E(x) = (ax + b) mod 26. Key: Two integers (e.g., 5, 8)",
            "ROT13": "Special Caesar with shift 13. No key required."
        }

        self.cipher_var = tk.StringVar(value="Caesar")
        for idx, cipher in enumerate(self.ciphers.keys()):
            rb = tk.Radiobutton(cipher_scroll_frame, text=cipher, value=cipher, variable=self.cipher_var,
                                command=lambda x=cipher: self.update_key_input(cipher_area),
                                bg=self.BG, fg=self.TEXT_FG, font=self.FONT, selectcolor=self.HIGHLIGHT_BG,
                                activebackground=self.BG, activeforeground=self.ACCENT)
            rb.grid(row=0, column=idx, padx=10, pady=5)
            tooltip_text = cipher_tooltips.get(cipher, "No description available.")
            rb.bind("<Enter>", lambda e, text=tooltip_text: self.show_tooltip(e, text))
            rb.bind("<Leave>", lambda e: self.hide_tooltip())

        upload_frame = tk.Frame(cipher_area, bg=self.BG)
        upload_frame.pack(fill="x", pady=5)
        tk.Button(upload_frame, text="Upload (.txt or .docx)", command=self.upload_file,
                  bg=self.BTN_BG, fg=self.TEXT_FG, font=self.FONT).pack(pady=5)
        tk.Label(upload_frame, text="Supported: .txt, .docx", bg=self.BG, fg=self.TEXT_FG,
                 font=self.FONT).pack(pady=2)

        input_frame = tk.Frame(cipher_area, bg=self.BG, bd=1, relief="groove")
        input_frame.pack(fill="x", pady=5)
        tk.Label(input_frame, text="Input Text:", bg=self.BG, fg=self.TEXT_FG,
                 font=(self.FONT[0], 12, "bold")).pack(anchor="w", padx=5, pady=2)
        self.input_box = tk.Text(input_frame, height=4, width=50, bg=self.SECONDARY_BG, fg=self.TEXT_FG,
                                 font=("Consolas", 10))
        self.input_box.pack(pady=2)

        self.char_count_var = tk.StringVar(value="Characters:0")
        tk.Label(input_frame, textvariable=self.char_count_var, bg=self.BG, fg=self.TEXT_FG,
                 font=self.FONT).pack(anchor="e", pady=2)
        self.input_box.bind("<KeyRelease>", lambda e: self.update_char_count())

        input_button_frame = tk.Frame(input_frame, bg=self.BG)
        input_button_frame.pack(fill="x", pady=5)
        tk.Button(input_button_frame, text="Copy Input", command=lambda: self.copy_to_clipboard(self.input_box, "Input"),
                  bg=self.BTN_BG, fg=self.TEXT_FG, font=self.FONT).pack(side="left", padx=5)
        tk.Button(input_button_frame, text="Clear", command=self.clear_text_boxes,
                  bg=self.BTN_BG, fg=self.TEXT_FG, font=self.FONT).pack(side="left", padx=5)

        self.update_key_input(cipher_area)

        mode_frame = tk.Frame(cipher_area, bg=self.BG, bd=1, relief="groove")
        mode_frame.pack(fill="x", pady=5)
        self.mode_var = tk.StringVar(value="Encrypt")
        tk.Radiobutton(mode_frame, text="Encrypt", value="Encrypt", variable=self.mode_var,
                       bg=self.BG, fg=self.TEXT_FG, font=self.FONT, selectcolor=self.HIGHLIGHT_BG).pack(side="left", padx=5, pady=5)
        tk.Radiobutton(mode_frame, text="Decrypt", value="Decrypt", variable=self.mode_var,
                       bg=self.BG, fg=self.TEXT_FG, font=self.FONT, selectcolor=self.HIGHLIGHT_BG).pack(side="left", padx=5, pady=5)
        tk.Button(mode_frame, text="Run", command=self.run_cipher,
                  bg=self.BTN_BG, fg=self.TEXT_FG, font=self.FONT).pack(side="left", padx=5, pady=5)
        tk.Button(mode_frame, text="Save", command=self.save_output,
                  bg=self.BTN_BG, fg=self.TEXT_FG, font=self.FONT).pack(side="left", padx=5, pady=5)

        output_frame = tk.Frame(cipher_area, bg=self.BG, bd=1, relief="groove")
        output_frame.pack(fill="x", pady=5)
        tk.Label(output_frame, text="Output:", bg=self.BG, fg=self.TEXT_FG,
                 font=(self.FONT[0], 12, "bold")).pack(anchor="w", padx=5, pady=2)
        output_subframe = tk.Frame(output_frame, bg=self.BG)
        output_subframe.pack(fill="x", padx=5)
        self.output_box = tk.Text(output_subframe, height=4, width=50, bg=self.SECONDARY_BG, fg="#f472b6", wrap="word")
        output_scrollbar = tk.Scrollbar(output_subframe, orient="vertical", command=self.output_box.yview)
        self.output_box.configure(yscrollcommand=output_scrollbar.set)
        self.output_box.pack(side="left", fill="both", expand=True, pady=2)
        output_scrollbar.pack(side="right", fill="y")
        self.output_box.config(state="disabled")

        output_button_frame = tk.Frame(output_frame, bg=self.BG)
        output_button_frame.pack(fill="x", pady=5)
        tk.Button(output_button_frame, text="Copy Output", command=lambda: self.copy_to_clipboard(self.output_box, "Output"),
                  bg=self.BTN_BG, fg=self.TEXT_FG, font=self.FONT).pack(side="right", padx=5)

        self.update_explanation("Text Ciphers section loaded with dedicated scrollbar for cipher components")

    def setup_image_encryption(self, parent):
        """Setup the image encryption/decryption UI."""
        self.add_description_block(parent, "Encrypt or decrypt images by XORing pixel values with a key or using Enhanced ROT13 methods with a key.")
        cipher_area = tk.Frame(parent, bg=self.BG)
        cipher_area.pack(fill="both", expand=True, padx=10, pady=10)

        # Input frame
        input_frame = tk.Frame(cipher_area, bg=self.BG)
        input_frame.pack(fill="x", pady=5)
        tk.Label(input_frame, text="Select Image:", font=self.FONT, bg=self.BG, fg=self.TEXT_FG).pack(side="left", padx=5)
        self.image_path_var = tk.StringVar()
        tk.Entry(input_frame, textvariable=self.image_path_var, width=50, font=self.FONT).pack(side="left", padx=5)
        tk.Button(input_frame, text="Browse", command=self.browse_image, bg=self.BTN_BG, fg=self.TEXT_FG, font=self.FONT).pack(side="left", padx=5)

        # Key frame
        key_frame = tk.Frame(cipher_area, bg=self.BG)
        key_frame.pack(fill="x", pady=5)
        tk.Label(key_frame, text="Key:", font=self.FONT, bg=self.BG, fg=self.TEXT_FG).pack(side="left", padx=5)
        self.image_key_entry = tk.Entry(key_frame, width=20, font=self.FONT)
        self.image_key_entry.pack(side="left", padx=5)

        # Method selection frame
        method_frame = tk.Frame(cipher_area, bg=self.BG)
        method_frame.pack(fill="x", pady=5)
        tk.Label(method_frame, text="Method:", font=self.FONT, bg=self.BG, fg=self.TEXT_FG).pack(side="left", padx=5)
        self.image_method_var = tk.StringVar(value="XOR")  # Default method is XOR
        tk.Radiobutton(method_frame, text="XOR", value="XOR", variable=self.image_method_var,
                       command=lambda: self.update_explanation(f"Method set to XOR"),
                       bg=self.BG, fg=self.TEXT_FG, font=self.FONT).pack(side="left", padx=5)
        tk.Radiobutton(method_frame, text="ROT13", value="ROT13", variable=self.image_method_var,
                       command=lambda: self.update_explanation(f"Method set to ROT13"),
                       bg=self.BG, fg=self.TEXT_FG, font=self.FONT).pack(side="left", padx=5)

        # Mode selection frame
        mode_frame = tk.Frame(cipher_area, bg=self.BG)
        mode_frame.pack(fill="x", pady=5)
        tk.Label(mode_frame, text="Mode:", font=self.FONT, bg=self.BG, fg=self.TEXT_FG).pack(side="left", padx=5)
        self.image_mode_var = tk.StringVar(value="encrypt")  # Default mode is encrypt
        tk.Radiobutton(mode_frame, text="Encrypt", value="encrypt", variable=self.image_mode_var,
                       command=lambda: self.update_explanation(f"Mode set to Encrypt"),
                       bg=self.BG, fg=self.TEXT_FG, font=self.FONT).pack(side="left", padx=5)
        tk.Radiobutton(mode_frame, text="Decrypt", value="decrypt", variable=self.image_mode_var,
                       command=lambda: self.update_explanation(f"Mode set to Decrypt"),
                       bg=self.BG, fg=self.TEXT_FG, font=self.FONT).pack(side="left", padx=5)

        # Run button
        tk.Button(cipher_area, text="Run", command=self.run_image_encryption,
                  bg=self.BTN_BG, fg=self.TEXT_FG, font=self.FONT).pack(pady=10)

        # Output frame
        output_frame = tk.Frame(cipher_area, bg=self.BG)
        output_frame.pack(fill="both", expand=True)
        tk.Label(output_frame, text="Output Image Preview:", font=self.FONT, bg=self.BG, fg=self.TEXT_FG).pack(anchor="w", padx=5)
        self.output_image_label = tk.Label(output_frame, bg=self.SECONDARY_BG)
        self.output_image_label.pack(fill="both", expand=True, padx=5, pady=5)
        tk.Button(output_frame, text="Save Output Image", command=self.save_output_image,
                  bg=self.BTN_BG, fg=self.TEXT_FG, font=self.FONT).pack(pady=5)

    def browse_image(self):
        """Open a file dialog to select an image and set self.image_path."""
        file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp")])
        if file_path:
            self.image_path = file_path
            self.image_path_var.set(file_path)  # Update the entry field
            self.update_explanation(f"Selected image: {os.path.basename(file_path)}")

    def save_output_image(self):
        """Save the processed image to a file."""
        if hasattr(self, 'current_output_image'):
            save_path = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg *.jpeg")],
                title="Save Processed Image"
            )
            if save_path:
                self.current_output_image.save(save_path)
                self.update_explanation(f"Image saved to {os.path.basename(save_path)}")
        else:
            messagebox.showwarning("Warning", "No image to save. Process an image first.")
            self.update_explanation("No image processed yet, save aborted.")

    def setup_file_encryption(self, main_area):
        """Setup the File Encryption section."""
        self.add_description_block(main_area, "File Encryption:✓ Encrypt or decrypt any type of file using AES encryption with a password, with optional file compression support")

        upload_btn = tk.Button(main_area, text="Upload File", command=self.upload_file_for_encryption,
                               bg=self.BTN_BG, fg=self.TEXT_FG, font=self.FONT)
        upload_btn.pack(pady=5)
        upload_btn.bind("<Enter>", lambda e: self.show_tooltip(e, "Upload any file for encryption/decryption"))
        upload_btn.bind("<Leave>", lambda e: self.hide_tooltip())

        tk.Label(main_area, text="Password:", bg=self.BG, fg=self.TEXT_FG, font=self.FONT).pack(anchor="w", pady=5)
        self.file_password_entry = tk.Entry(main_area, width=20, bg=self.SECONDARY_BG, fg=self.TEXT_FG, show="*")
        self.file_password_entry.pack(pady=5)

        mode_frame = tk.Frame(main_area, bg=self.BG)
        mode_frame.pack(fill="x", pady=5)
        self.file_mode_var = tk.StringVar(value="Encrypt")
        tk.Radiobutton(mode_frame, text="Encrypt", value="Encrypt", variable=self.file_mode_var,
                       bg=self.BG, fg=self.TEXT_FG, font=self.FONT, selectcolor=self.HIGHLIGHT_BG).pack(side="left", padx=5)
        tk.Radiobutton(mode_frame, text="Decrypt", value="Decrypt", variable=self.file_mode_var,
                       bg=self.BG, fg=self.TEXT_FG, font=self.FONT, selectcolor=self.HIGHLIGHT_BG).pack(side="left", padx=5)

        compress_frame = tk.Frame(main_area, bg=self.BG)
        compress_frame.pack(fill="x", pady=5)
        self.compress_var = tk.BooleanVar(value=True)
        compress_check = tk.Checkbutton(compress_frame, text="Enable Compression", variable=self.compress_var,
                                        bg=self.BG, fg=self.TEXT_FG, font=self.FONT, selectcolor=self.HIGHLIGHT_BG)
        compress_check.pack(side="left", padx=5)
        compress_check.bind("<Enter>", lambda e: self.show_tooltip(e, "Compress the file before encryption to reduce size"))
        compress_check.bind("<Leave>", lambda e: self.hide_tooltip())

        tk.Button(main_area, text="Run", command=self.run_file_encryption,
                  bg=self.BTN_BG, fg=self.TEXT_FG, font=self.FONT).pack(pady=5)

    def setup_cryptanalysis(self, main_area):
        """Setup the Cryptanalysis section with a scrollbar."""
        self.add_description_block(main_area, "Cryptanalysis:✓ Analyze encrypted text using tools like Known-Plaintext Attack and frequency analysis to uncover keys or patterns")

        # Create a canvas and scrollbar
        canvas = tk.Canvas(main_area, bg=self.BG, highlightthickness=0)
        scrollbar = tk.Scrollbar(main_area, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.BG)

        # Configure canvas and scrollbar
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Pack canvas and scrollbar
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Add widgets to scrollable_frame
        tk.Label(scrollable_frame, text="Ciphertext:", bg=self.BG, fg=self.TEXT_FG, font=self.FONT).pack(anchor="w", pady=5)
        self.crypt_input_box = tk.Text(scrollable_frame, height=8, width=70, bg=self.SECONDARY_BG, fg=self.TEXT_FG,
                                       font=("Consolas", 10))
        self.crypt_input_box.pack(pady=5)

        tk.Label(scrollable_frame, text="Known Plaintext:", bg=self.BG, fg=self.TEXT_FG, font=self.FONT).pack(anchor="w", pady=5)
        self.crypt_plaintext_box = tk.Text(scrollable_frame, height=4, width=100, bg=self.SECONDARY_BG, fg=self.TEXT_FG,
                                           font=("Consolas", 10))
        self.crypt_plaintext_box.pack(pady=5)

        tk.Label(scrollable_frame, text="Select Cipher:", bg=self.BG, fg=self.TEXT_FG, font=self.FONT).pack(anchor="w", pady=5)
        self.crypt_cipher_var = tk.StringVar(value="Caesar")
        cipher_options = ["Caesar", "Vigenère", "XOR", "Affine"]
        cipher_frame = tk.Frame(scrollable_frame, bg=self.BG)
        cipher_frame.pack(fill="x", pady=5)
        for idx, cipher in enumerate(cipher_options):
            rb = tk.Radiobutton(cipher_frame, text=cipher, value=cipher, variable=self.crypt_cipher_var,
                                bg=self.BG, fg=self.TEXT_FG, font=self.FONT, selectcolor=self.HIGHLIGHT_BG,
                                activebackground=self.BG, activeforeground=self.ACCENT)
            rb.grid(row=0, column=idx, padx=5, pady=5)

        tk.Button(scrollable_frame, text="Known-Plaintext Attack", command=self.run_known_plaintext_attack,
                  bg=self.BTN_BG, fg=self.TEXT_FG, font=self.FONT).pack(pady=5)
        tk.Button(scrollable_frame, text="Frequency Analysis", command=self.run_frequency_analysis,
                  bg=self.BTN_BG, fg=self.TEXT_FG, font=self.FONT).pack(pady=5)

        tk.Label(scrollable_frame, text="Output:", bg=self.BG, fg=self.TEXT_FG, font=self.FONT).pack(anchor="w", pady=5)
        self.crypt_output_box = tk.Text(scrollable_frame, height=20, width=60, bg=self.SECONDARY_BG, fg="#14e914", state="disabled")
        self.crypt_output_box.pack(pady=5)

        # Enable mouse wheel scrolling
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        canvas.bind_all("<MouseWheel>", _on_mousewheel)  # Windows
        canvas.bind_all("<Button-4>", lambda e: canvas.yview_scroll(-1, "units"))  # Linux
        canvas.bind_all("<Button-5>", lambda e: canvas.yview_scroll(1, "units"))  # Linux

    def setup_brute_force_direct(self, main_area):
        """Setup the Brute-Force section."""
        self.add_description_block(main_area, "✓ Automatically attempt to decrypt content encrypted with various ciphers—no key required")

        tk.Label(main_area, text="Select Cipher:", bg=self.BG, fg="#46e914",
                 font=(self.FONT[0], 12, "bold")).pack(anchor="w", pady=5)
        self.brute_cipher_var = tk.StringVar(value="Caesar")
        cipher_options = ["Caesar", "Vigenère", "Atbash", "XOR", "Substitution", "Affine", "ROT13", "ImageCipher", "FileCipher"]
        cipher_frame = tk.Frame(main_area, bg=self.BG)
        cipher_frame.pack(fill="x", pady=5)
        for idx, cipher in enumerate(cipher_options):
            rb = tk.Radiobutton(cipher_frame, text=cipher, value=cipher, variable=self.brute_cipher_var,
                                command=self.update_brute_input_area,
                                bg=self.BG, fg=self.TEXT_FG, font=self.FONT, selectcolor=self.HIGHLIGHT_BG,
                                activebackground=self.BG, activeforeground=self.ACCENT)
            rb.grid(row=0, column=idx, padx=5, pady=5)

        self.brute_input_frame = tk.Frame(main_area, bg=self.BG)
        self.brute_input_frame.pack(fill="x", pady=5)
        self.update_brute_input_area()

        tk.Button(main_area, text="Run Brute-Force", command=self.run_brute_force_direct,
                  bg=self.BTN_BG, fg=self.TEXT_FG, font=self.FONT).pack(pady=5)

        tk.Label(main_area, text="Output:", bg=self.BG, fg=self.TEXT_FG, font=self.FONT).pack(anchor="w", pady=5)
        output_subframe = tk.Frame(main_area, bg=self.BG)
        output_subframe.pack(fill="x", pady=5)
        self.brute_output_box = tk.Text(output_subframe, height=20, width=50, bg=self.SECONDARY_BG, fg="#14e914", state="disabled", wrap="word")
        output_scrollbar = tk.Scrollbar(output_subframe, orient="vertical", command=self.brute_output_box.yview)
        self.brute_output_box.configure(yscrollcommand=output_scrollbar.set)
        self.brute_output_box.pack(side="left", fill="both", expand=True, pady=5)
        output_scrollbar.pack(side="right", fill="y")

    def update_brute_input_area(self):
        """Update the input area for brute-force based on the selected cipher."""
        for widget in self.brute_input_frame.winfo_children():
            widget.destroy()

        cipher_type = self.brute_cipher_var.get()
        if cipher_type in ["Caesar", "Vigenère", "Atbash", "XOR", "Substitution", "Affine", "ROT13"]:
            tk.Label(self.brute_input_frame, text="Encrypted Text:", bg=self.BG, fg=self.TEXT_FG, font=self.FONT).pack(anchor="w", pady=5)
            self.brute_input_box = tk.Text(self.brute_input_frame, height=8, width=50, bg=self.SECONDARY_BG, fg=self.TEXT_FG,
                                           font=("Consolas", 10))
            self.brute_input_box.pack(pady=5)
        else:
            tk.Label(self.brute_input_frame, text=f"Upload {'Image' if cipher_type == 'ImageCipher' else 'File'}:",
                     bg=self.BG, fg=self.TEXT_FG, font=self.FONT).pack(anchor="w", pady=5)
            tk.Button(self.brute_input_frame, text="Upload",
                      command=self.upload_image_for_brute if cipher_type == "ImageCipher" else self.upload_file_for_brute,
                      bg=self.BTN_BG, fg=self.TEXT_FG, font=self.FONT).pack(anchor="w", pady=5)
            self.brute_file_label = tk.Label(self.brute_input_frame, text="No file uploaded", bg=self.BG, fg=self.TEXT_FG, font=self.FONT)
            self.brute_file_label.pack(anchor="w", pady=5)

    def upload_image_for_brute(self):
        """Upload an image for brute-force decryption."""
        file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png *.jpg *.jpeg")])
        if file_path:
            self.brute_file_path = file_path
            self.brute_file_label.config(text=f"Loaded: {os.path.basename(file_path)}")
            self.update_explanation(f"Loaded image: {os.path.basename(file_path)} for brute force.")

    def upload_file_for_brute(self):
        """Upload a file for brute-force decryption."""
        file_path = filedialog.askopenfilename()
        if file_path:
            self.brute_file_path = file_path
            self.brute_file_label.config(text=f"Loaded: {os.path.basename(file_path)}")
            self.update_explanation(f"Loaded file: {os.path.basename(file_path)} for brute force.")

    def setup_help(self, main_area):
        """Setup the Help section."""
        self.add_description_block(main_area, "Help: ✓ Access a detailed guide explaining how to use each feature in EncryptoLab step-by-step")

        help_text = """
                                                   EncryptoLab Help & Information
1. Overview

✅ What is EncryptoLab 1.0?
✓ EncryptoLab 1.0 is a cryptographic tool designed to help users learn and experiment with various encryption and decryption techniques.

✓ Inspired by CrypTool, it offers a user-friendly interface for exploring cryptography.

✓ You can perform tasks like encrypting/decrypting text, images, and files.

✓ It also allows you to try breaking ciphers using cryptanalysis tools.

✓ It’s an educational app that makes it easy and interactive to understand how different encryption and decryption methods work.

2. Text Ciphers
Use this to:
Encrypt or decrypt simple text using classic cipher methods.

Available Cipher Types (With Easy Examples):

Caesar Cipher: Shifts letters by a number (e.g., +3: “A” → “D”).

Vigenère Cipher: Uses a word as a key (e.g., key = "KEY", “A” → “K”).

Atbash Cipher: Reverses the alphabet (e.g., “A” → “Z”, “B” → “Y”).

XOR Cipher: Encrypts text by comparing characters with a secret word, giving a result in codes like hex.

Substitution Cipher: Replaces every letter with another based on a custom alphabet.

Affine Cipher: Uses a formula to change letters (e.g., E(x) = (5x + 8) mod 26).

ROT13: Like Caesar but always shifts by 13 letters.

How to Use:

 1.Choose a cipher type.

 2.Type or upload your text file (.txt or .docx).

 3.Enter the key (if needed).

 4.Click Encrypt or Decrypt → then Run.

 5.Copy or save the result.

3. Image Encryption
Use this to:
Protect your images using a secret key by changing pixel values.

How to Use:

 1.Upload an image (.png, .jpg, .jpeg).

 2.Type a secret key (like “mypassword”).

 3.Choose method (XOR or ROT13).

 4.Click Encrypt or Decrypt → then Run.

 5.Download the new image.

Important: Use the exact same key and method to decrypt the image you encrypted.

4. File Encryption
Use this to:
Encrypt or decrypt any kind of file (PDF, DOCX, ZIP, etc.) using strong AES encryption.

Features:

Keeps the original file type after decryption.

Can reduce file size using compression.

How to Use:

 1.Upload a file (any type).

 2.Set a password.

 3.Choose if you want compression.

 4.Click Encrypt or Decrypt → then Run.

 5.Save your file:

 6.Encrypted files = .enc

 7.Decrypted files = original format (e.g., .pdf)

Tip: Use the same password and compression setting to decrypt correctly.

5. Cryptanalysis
Use this to:
Try to figure out the key or original message from encrypted text using known information or patterns.

Tools Included:

Known-Plaintext Attack: Uses a known plaintext-ciphertext pair to deduce the key.
                       Supports Caesar, Vigenère, XOR, Affine, and Substitution ciphers.
                       Enter the ciphertext and a known plaintext fragment, select the cipher, and view the deduced key and decrypted text.

Frequency Analysis: Displays letter frequencies to identify patterns.
                    Shows how often each letter appears to help decode.

How to Use:

 1.Paste the encrypted message in the Ciphertext box.
 2.Enter a known plaintext fragment in the Known Plaintext box.
 3.Select the cipher type (e.g., Caesar, Vigenère).
 4.Click Known-Plaintext Attack or Frequency Analysis.
 5.Check results in the output box.

6. Brute-Force
Use this to:
Automatically try to decode any cipher without needing the key.

Works With:
All supported ciphers: Caesar, Vigenère, Atbash, XOR, Substitution, Affine, ROT13, Image and File encryption.

How to Use:

 1.Choose a cipher.

 2.Upload the encrypted text, image, or file.

 3.Click “Run Brute-Force”.

This shows the best guesses; images/files are saved temporarily.

7. Navigation and Interface
Main Layout:

Welcome Screen: The homepage with buttons/icons to access each tool.

Sidebar (TOOLS): Left menu for fast switching between features.

Explanation Log: Right panel that shows messages, errors, and updates.

Scrolling: Use your mouse to scroll through content and logs.

8. About EncryptoLab
Click this section to learn more about the tool's purpose, details about the tool and creators, how it was built, and who created it.

9. New
Opens the TOOLS sidebar to select any feature.

A shortcut button that opens the sidebar so you can choose any tool quickly.

10. Tips
Make sure the following libraries are installed: python-docx, Pillow, and pycryptodome.

Watch the Explanation Log for helpful messages or error alerts.

Use "Copy Input" or "Copy Output" buttons to copy text easily

"""
        help_box = tk.Text(main_area, height=40, width=80, bg=self.SECONDARY_BG, fg=self.TEXT_FG, font=self.FONT, wrap="word")
        help_box.insert(tk.END, help_text)
        help_box.config(state="disabled")
        help_box.pack(fill="both", expand=True, pady=10)
        self.update_explanation("Help section loaded.")

    def setup_about(self, main_area):
        """Setup the About section."""
        self.add_description_block(main_area, "✓ Learn about EncryptoLab 1.0, its mission, features, and the creators behind the project.")

        about_text = """
About EncryptoLab 1.0

EncryptoLab 1.0 is a cryptographic tool developed as part of a university project for the CSC 232 Information Security course at COMSATS University Islamabad.

It was created by Maaz Ansari & Co-Members to provide an educational platform for learning and experimenting with cryptographic techniques.

Purpose:
- To help students and enthusiasts understand classical and modern encryption methods.
- To provide hands-on experience with text ciphers, image encryption, file encryption, and cryptanalysis.
- To serve as an inspired alternative to tools like CrypTool, with a user-friendly interface.

Version: 1.0
Created: May 2025

Creators:
  Maaz Amin Ansari       
  

Contact at: https://maazansari.vercel.app/contact

Feel free to send us your feedback!

Thanks!
"""
        about_box = tk.Text(main_area, height=20, width=80, bg=self.SECONDARY_BG, fg=self.TEXT_FG, font=self.FONT, wrap="word")
        about_box.insert(tk.END, about_text)
        about_box.config(state="disabled")
        about_box.pack(fill="both", expand=True, pady=10)
        self.update_explanation("About section loaded.")

    def upload_file(self):
        """Upload a text file (.txt or .docx) for text ciphers."""
        file_path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt"), ("Word files", "*.docx")])
        if file_path:
            try:
                if file_path.endswith(".docx"):
                    from docx import Document
                    doc = Document(file_path)
                    text = "\n".join([para.text for para in doc.paragraphs])
                else:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        text = f.read()
                self.input_box.delete("1.0", tk.END)
                self.input_box.insert(tk.END, text)
                self.update_explanation(f"Loaded file: {os.path.basename(file_path)}")
            except Exception as e:
                messagebox.showerror("Error", str(e))
                self.update_explanation(f"Error loading file: {str(e)}")

    def upload_image(self):
        """Upload an image for image encryption."""
        file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png *.jpg *.jpeg")])
        if file_path:
            self.image_path = file_path
            self.update_explanation(f"Loaded image: {os.path.basename(file_path)}")

    def upload_file_for_encryption(self):
        """Upload a file for file encryption."""
        file_path = filedialog.askopenfilename()
        if file_path:
            self.file_path = file_path
            self.original_file_extension = os.path.splitext(file_path)[1]
            self.update_explanation(f"Loaded file: {os.path.basename(file_path)} with extension {self.original_file_extension}")

    def copy_to_clipboard(self, widget, label):
        """Copy text from a widget to the clipboard."""
        try:
            text = widget.get("1.0", tk.END).strip()
            if not text:
                messagebox.showwarning("Warning", f"{label} is empty. Nothing to copy.")
                return
            self.root.clipboard_clear()
            self.root.clipboard_append(text)
            self.update_explanation(f"{label} copied to clipboard.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
            self.update_explanation(f"Error copying {label.lower()}: {str(e)}")

    def run_cipher(self):
        """Run the selected text cipher (encrypt/decrypt)."""
        try:
            text = self.input_box.get("1.0", tk.END).strip()
            if not text:
                raise ValueError("Input text cannot be empty.")
            cipher_name = self.cipher_var.get()
            cipher = self.ciphers[cipher_name]
            key = None
            if cipher_name not in ["Atbash", "ROT13"]:
                if cipher_name == "Caesar":
                    key_str = self.key_entry.get().strip()
                    if not key_str.isdigit():
                        raise ValueError("Caesar key must be an integer.")
                    key = int(key_str)
                elif cipher_name in ["Vigenère", "XOR"]:
                    key = self.key_entry.get().strip()
                    self.update_explanation(f"Using key: {key}")  # Log the key
                    if not key:
                        raise ValueError(f"{cipher_name} key cannot be empty.")
                elif cipher_name == "Substitution":
                    key = self.key_entry.get().strip().upper()
                    if len(key) != 26 or not key.isalpha() or len(set(key)) != 26:
                        raise ValueError("Substitution key must be 26 unique letters.")
                elif cipher_name == "Affine":
                    a_str = self.key_a_entry.get().strip()
                    b_str = self.key_b_entry.get().strip()
                    if not (a_str.isdigit() and b_str.isdigit()):
                        raise ValueError("Affine keys (a, b) must be integers.")
                    a, b = int(a_str), int(b_str)
                    if GCD(a, 26) != 1:
                        raise ValueError("Affine key 'a' must be coprime with 26.")
                    key = (a, b)
            mode = self.mode_var.get().lower()
            self.update_explanation(f"Processing {mode} with {cipher_name}...")
            result = cipher.encrypt(text, key) if mode == "encrypt" else cipher.decrypt(text, key)
            self.output_box.config(state="normal")
            self.output_box.delete("1.0", tk.END)
            self.output_box.insert(tk.END, result)
            self.output_box.config(state="disabled")
            self.update_explanation(f"{mode.capitalize()}ed with {cipher_name} complete.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
            self.update_explanation(f"Error: {str(e)}")

    def run_image_encryption(self):
        """Run image encryption or decryption."""
        try:
            if not hasattr(self, 'image_path'):
                raise ValueError("No image uploaded. Please use the Browse button to select an image.")
            key = self.image_key_entry.get().strip()
            if not key:
                raise ValueError("Key is required.")
            mode = self.image_mode_var.get().lower()
            method = self.image_method_var.get()
            self.update_explanation(f"Processing {mode} of image with {method} method...")
            img = Image.open(self.image_path)
            if method == "ROT13":
                result = self.image_cipher.rot13_encrypt_decrypt(img, key)  # Use ROT13 method
                self.update_explanation(f"Image {mode}ed using Enhanced ROT13 with key '{key}'")
            else:  # Default to XOR
                result = self.image_cipher.encrypt(img, key)  # XOR method
                self.update_explanation(f"Image {mode}ed using XOR with key '{key}'")
            save_path = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg *.jpeg")],
                title=f"Save {'Encrypted' if mode == 'encrypt' else 'Decrypted'} Image"
            )
            if save_path:
                result.save(save_path)
                self.update_explanation(f"Image {mode}ed and saved to {os.path.basename(save_path)}.")
            # Update preview
            result.thumbnail((300, 300))
            photo = ImageTk.PhotoImage(result)
            self.output_image_label.configure(image=photo)
            self.output_image_label.image = photo
            self.current_output_image = result  # Store for saving
        except Exception as e:
            messagebox.showerror("Error", f"Failed to process image: {str(e)}")
            self.update_explanation(f"Error: {str(e)}")

    def run_file_encryption(self):
        """Run file encryption or decryption."""
        try:
            if not hasattr(self, 'file_path'):
                raise ValueError("No file uploaded.")
            password = self.file_password_entry.get().strip()
            if not password:
                raise ValueError("Password is required.")
            mode = self.file_mode_var.get().lower()
            compress = self.compress_var.get()
            self.update_explanation(f"Processing {mode} of file{' with compression' if compress else ' without compression'}...")
            with open(self.file_path, 'rb') as f:
                file_data = f.read()
            if mode == "encrypt":
                result = self.file_cipher.encrypt(file_data, password, self.original_file_extension, compress=compress)
                save_path = filedialog.asksaveasfilename(
                    defaultextension=".enc",
                    filetypes=[("Encrypted files", "*.enc"), ("All files", "*.*")],
                    title="Save Encrypted File"
                )
            else:
                result, ext = self.file_cipher.decrypt(file_data, password, decompress=compress)
                default_ext = ext if ext else ".bin"
                common_filetypes = [
                    ("Original format", f"*{default_ext}"),
                    ("Text files", "*.txt"),
                    ("Image files", "*.jpg;*.jpeg;*.png"),
                    ("PDF files", "*.pdf"),
                    ("Video files", "*.mp4;*.avi"),
                    ("Audio files", "*.mp3;*.wav"),
                    ("All files", "*.*")
                ]
                save_path = filedialog.asksaveasfilename(
                    defaultextension=default_ext,
                    filetypes=common_filetypes,
                    title=f"Save Decrypted File (Original extension: {default_ext})"
                )
            if save_path:
                with open(save_path, 'wb') as f:
                    f.write(result)
                self.update_explanation(f"File {mode}ed and saved to {os.path.basename(save_path)} with extension {os.path.splitext(save_path)[1]}.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
            self.update_explanation(f"Error: {str(e)}")

    def run_brute_force(self):
        """Run brute-force analysis for Caesar Cipher."""
        try:
            text = self.crypt_input_box.get("1.0", tk.END).strip()
            if not text:
                raise ValueError("Input text cannot be empty.")
            self.update_explanation("Running brute-force on Caesar Cipher...")
            results = self.cryptanalysis.brute_force_caesar(text)
            output = "Brute-Force Results (Top 50):\n"
            for shift, decrypted, score in results[:50]:
                output += f"Shift {shift}: {decrypted[:50]}... (Score: {score:.2f})\n"
            self.crypt_output_box.config(state="normal")
            self.crypt_output_box.delete("1.0", tk.END)
            self.crypt_output_box.insert(tk.END, output)
            self.crypt_output_box.config(state="disabled")
            self.update_explanation("Brute-force complete.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
            self.update_explanation(f"Error: {str(e)}")

    def run_frequency_analysis(self):
        """Run frequency analysis on the input text."""
        try:
            text = self.crypt_input_box.get("1.0", tk.END).strip()
            if not text:
                raise ValueError("Input text cannot be empty.")
            self.update_explanation("Running frequency analysis...")
            freq = self.cryptanalysis.frequency_analysis(text)
            output = "Frequency Analysis (%):\n"
            for letter, percentage in sorted(freq.items()):
                output += f"{letter}: {percentage:.2f}%\n"
            self.crypt_output_box.config(state="normal")
            self.crypt_output_box.delete("1.0", tk.END)
            self.crypt_output_box.insert(tk.END, output)
            self.crypt_output_box.config(state="disabled")
            self.update_explanation("Frequency analysis complete.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
            self.update_explanation(f"Error: {str(e)}")
    def run_known_plaintext_attack(self):
        """Run known-plaintext attack to deduce the key and decrypt the ciphertext."""
        try:
            ciphertext = self.crypt_input_box.get("1.0", tk.END).strip()
            plaintext = self.crypt_plaintext_box.get("1.0", tk.END).strip()
            cipher_type = self.crypt_cipher_var.get()
            if not ciphertext or not plaintext:
                raise ValueError("Ciphertext and plaintext cannot be empty.")
            self.update_explanation(f"Running known-plaintext attack on {cipher_type}...")
            key, decrypted = self.cryptanalysis.known_plaintext_attack(ciphertext, plaintext, cipher_type)
            output = f"Known-Plaintext Attack Results for {cipher_type}:\n"
            if isinstance(key, tuple):
                    output += f"Key: {key[0]} (Note: {key[1]})\n"
            else:
                    output += f"Key: {key}\n"
            output += f"Decrypted Text: {decrypted}\n"
            self.crypt_output_box.config(state="normal")
            self.crypt_output_box.delete("1.0", tk.END)
            self.crypt_output_box.insert(tk.END, output)
            self.crypt_output_box.config(state="disabled")
            self.update_explanation(f"Known-plaintext attack on {cipher_type} complete.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
            self.update_explanation(f"Error: {str(e)}")
            
    def run_brute_force_direct(self):
        """Run brute-force decryption for the selected cipher."""
        try:
            cipher_type = self.brute_cipher_var.get()
            self.update_explanation(f"Running brute-force on {cipher_type}...")

            if cipher_type in ["Caesar", "Vigenère", "Atbash", "XOR", "Substitution", "Affine", "ROT13"]:
                if not hasattr(self, 'brute_input_box'):
                    raise ValueError("Input area not properly initialized.")
                text = self.brute_input_box.get("1.0", tk.END).strip()
                if not text:
                    raise ValueError("Encrypted text cannot be empty.")
                results = self.cryptanalysis.brute_force(text, cipher_type)
                output = f"Brute-Force Results for {cipher_type} (Top 20+):\n"
                for key, decrypted, score in results[:27]:
                    key_str = str(key) if key else "None"
                    output += f"Key: {key_str}, Decrypted: {decrypted[:50]}... (Score: {score:.2f})\n"
            else:
                if not hasattr(self, 'brute_file_path'):
                    raise ValueError(f"No {'image' if cipher_type == 'ImageCipher' else 'file'} uploaded.")
                if cipher_type == "ImageCipher":
                    img = Image.open(self.brute_file_path)
                    results = self.cryptanalysis.brute_force(img, cipher_type)
                    output = f"Brute-Force Results for {cipher_type}:\n"
                    if not results:
                        output += "No successful decryption found with common keys.\n"
                    else:
                        for key, decrypted, score in results:
                            temp_path = f"temp_decrypted_image_{key}.png"
                            decrypted.save(temp_path)
                            output += f"Key: {key}, Decrypted image saved as {temp_path} (Score: {score:.2f})\n"
                else:
                    with open(self.brute_file_path, 'rb') as f:
                        data = f.read()
                    results = self.cryptanalysis.brute_force(data, cipher_type)
                    output = f"Brute-Force Results for {cipher_type}:\n"
                    if not results or results[0][2] == 0:
                        output += "No successful decryption found with common passwords.\n"
                    else:
                        for key, decrypted, score in results:
                            temp_path = f"temp_decrypted_file_{key}.bin"
                            with open(temp_path, 'wb') as f:
                                f.write(decrypted)
                            output += f"Password: {key}, Decrypted file saved as {temp_path} (Score: {score:.2f})\n"

            self.brute_output_box.config(state="normal")
            self.brute_output_box.delete("1.0", tk.END)
            self.brute_output_box.insert(tk.END, output)
            self.brute_output_box.config(state="disabled")
            self.update_explanation(f"Brute-force on {cipher_type} complete.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
            self.update_explanation(f"Error: {str(e)}")

    def update_explanation(self, text):
        """Update the explanation log with a timestamped message."""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_message = f"[{timestamp}] {text}\n"
        self.explain_text.insert(tk.END, log_message)
        self.explain_text.see(tk.END)
        with open(self.log_file_path, 'a', encoding='utf-8') as f:
            f.write(log_message)

    def show_tooltip(self, event, text):
        """Show a tooltip with the given text."""
        if not hasattr(self, 'tooltip'):
            self.tooltip = tk.Toplevel(self.root)
            self.tooltip.wm_overrideredirect(True)
            self.tooltip.wm_geometry(f"+{event.x_root + 20}+{event.y_root + 20}")
            label = tk.Label(self.tooltip, text=text, bg="#FFFF99", fg="black",
                             font=self.FONT, borderwidth=1, relief="solid")
            label.pack()

    def hide_tooltip(self):
        """Hide the tooltip if it exists."""
        if hasattr(self, 'tooltip'):
            self.tooltip.destroy()
            del self.tooltip

    def update_char_count(self):
        """Update the character count for the input box."""
        try:
            text = self.input_box.get("1.0", tk.END).strip()
            self.char_count_var.set(f"Characters: {len(text)}")
        except tk.TclError as e:
            self.char_count_var.set("Characters: 0")
            self.update_explanation(f"Error updating character count: {str(e)}")
        except Exception as e:
            self.char_count_var.set("Characters: 0")
            self.update_explanation(f"Unexpected error updating character count: {str(e)}")

    def clear_text_boxes(self):
        """Clear the input and output text boxes."""
        try:
            self.input_box.delete("1.0", tk.END)
            self.output_box.config(state="normal")
            self.output_box.delete("1.0", tk.END)
            self.output_box.config(state="disabled")
            self.char_count_var.set("Characters: 0")
            self.update_explanation("Cleared input and output boxes.")
        except tk.TclError as e:
            self.update_explanation(f"Error clearing text boxes: {str(e)}")
        except Exception as e:
            self.update_explanation(f"Unexpected error clearing text boxes: {str(e)}")

    def save_output(self):
        """Save the output text to a file."""
        try:
            self.output_box.config(state="normal")
            output_text = self.output_box.get("1.0", tk.END).strip()
            self.output_box.config(state="disabled")
            if not output_text:
                messagebox.showwarning("Warning", "Output is empty. Nothing to save.")
                self.update_explanation("Output empty, save aborted.")
                return
            file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
            if file_path:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(output_text)
                self.update_explanation(f"Output saved to {os.path.basename(file_path)}.")
        except tk.TclError as e:
            messagebox.showerror("Error", f"Failed to access output text: {str(e)}")
            self.update_explanation(f"Error accessing output: {str(e)}")
        except PermissionError as e:
            messagebox.showerror("Error", f"Permission denied: {str(e)}")
            self.update_explanation(f"Error saving output due to permissions: {str(e)}")
        except Exception as e:
            messagebox.showerror("Error", str(e))
            self.update_explanation(f"Error saving output: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = EncryptoLabGUI(root)
    root.mainloop()