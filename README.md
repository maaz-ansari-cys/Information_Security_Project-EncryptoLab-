# EncryptoLab - Comprehensive Encryption & Cryptanalysis Tool

A powerful, user-friendly GUI application for learning and practicing various encryption algorithms, image encryption, file encryption, and cryptanalysis techniques. Built with Python and Tkinter, EncryptoLab provides hands-on experience with classical and modern cryptography.

---

## Table of Contents

1. [Features](#features)
2. [Installation](#installation)
3. [Usage](#usage)
4. [Supported Ciphers](#supported-ciphers)
5. [Encryption Formulas & Algorithms](#encryption-formulas--algorithms)
6. [Cryptanalysis Methods](#cryptanalysis-methods)
7. [Project Structure](#project-structure)
8. [Technical Details](#technical-details)
9. [Examples](#examples)

---

## Features

### Text Encryption
- **Caesar Cipher** - Fixed shift encryption
- **Vigenère Cipher** - Polyalphabetic substitution
- **Atbash Cipher** - Alphabet reversal
- **XOR Cipher** - Bitwise XOR operation
- **Substitution Cipher** - Character mapping
- **Affine Cipher** - Linear transformation
- **ROT13 Cipher** - Fixed 13-shift rotation

### Image Encryption
- Encrypt/decrypt images using XOR or ROT13 methods
- Pixel-level manipulation
- Support for PNG, JPG, and other image formats

### File Encryption
- AES-256 encryption with password protection
- Automatic compression before encryption
- Extension preservation
- PBKDF2 key derivation with salt

### Cryptanalysis Tools
- **Frequency Analysis** - Analyze letter frequency distribution
- **Brute Force Attack** - Try all possible keys
- **Known Plaintext Attack** - Deduce keys from known plaintext-ciphertext pairs
- **Image Brute Force** - Attempt to decrypt encrypted images
- **File Brute Force** - Attempt to decrypt encrypted files

### User Interface
- Intuitive tabbed interface
- Real-time character count
- Copy-to-clipboard functionality
- File upload/download support
- Detailed help documentation
- About section with tool information

---

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Required Libraries
```bash
pip install pillow pycryptodome
```

### Setup
1. Clone or download the project files
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python main.py
   ```

---

## Usage

### Running the Application
```bash
python main.py
```

### Basic Workflow

1. **Select a Cipher Type** - Choose from the available ciphers in the Text Ciphers section
2. **Enter Input Text** - Type or paste the text to encrypt/decrypt
3. **Provide Key** - Enter the encryption key (if required by the cipher)
4. **Choose Operation** - Click "Encrypt" or "Decrypt"
5. **View Output** - Result appears in the output box
6. **Copy or Save** - Use copy button or save to file

### Advanced Features

#### Image Encryption
1. Navigate to "Image Encryption" tab
2. Click "Browse" to select an image
3. Enter encryption key
4. Choose encryption method (XOR or ROT13)
5. Click "Encrypt" or "Decrypt"
6. Save the result

#### File Encryption
1. Navigate to "File Encryption" tab
2. Upload a file
3. Enter password
4. Click "Encrypt" or "Decrypt"
5. Download the encrypted/decrypted file

#### Cryptanalysis
1. Navigate to "Cryptanalysis" tab
2. Enter encrypted text
3. Choose analysis method:
   - **Frequency Analysis** - See letter frequency distribution
   - **Known Plaintext Attack** - Provide known plaintext to deduce key
   - **Brute Force** - Automatically try common keys

---

## Supported Ciphers

### 1. Caesar Cipher
**Type:** Substitution cipher with fixed shift
**Key:** Integer (0-25)
**Encryption:** E(x) = (x + k) mod 26
**Decryption:** D(x) = (x - k) mod 26

### 2. Vigenère Cipher
**Type:** Polyalphabetic substitution
**Key:** String (any length)
**Encryption:** E(x) = (x + key[i]) mod 26
**Decryption:** D(x) = (x - key[i]) mod 26

### 3. Atbash Cipher
**Type:** Monoalphabetic substitution
**Key:** None (fixed mapping)
**Encryption:** A↔Z, B↔Y, C↔X, etc.
**Formula:** E(x) = 25 - x (for 0-25 range)

### 4. XOR Cipher
**Type:** Bitwise operation
**Key:** String
**Encryption:** C = P ⊕ K
**Decryption:** P = C ⊕ K (symmetric)

### 5. Substitution Cipher
**Type:** Monoalphabetic substitution
**Key:** 26-character unique string
**Encryption:** Character-by-character mapping
**Decryption:** Reverse mapping

### 6. Affine Cipher
**Type:** Linear transformation
**Key:** Tuple (a, b) where gcd(a, 26) = 1
**Encryption:** E(x) = (ax + b) mod 26
**Decryption:** D(x) = a⁻¹(x - b) mod 26

### 7. ROT13 Cipher
**Type:** Caesar cipher with fixed shift
**Key:** None (fixed shift of 13)
**Encryption:** E(x) = (x + 13) mod 26
**Decryption:** D(x) = (x + 13) mod 26 (symmetric)

---

## Encryption Formulas & Algorithms

### Caesar Cipher Formula
```
Encryption: C = (P + K) mod 26
Decryption: P = (C - K) mod 26

Where:
  C = Ciphertext character
  P = Plaintext character
  K = Key (shift value)
```

### Vigenère Cipher Formula
```
Encryption: C[i] = (P[i] + K[i mod len(K)]) mod 26
Decryption: P[i] = (C[i] - K[i mod len(K)]) mod 26

Where:
  C[i] = Ciphertext character at position i
  P[i] = Plaintext character at position i
  K[i] = Key character at position i
```

### Atbash Cipher Formula
```
Encryption/Decryption: C = 25 - P (for uppercase)
                       c = 25 - p (for lowercase)

Alternatively:
  Uppercase: C = 155 - ord(P)
  Lowercase: c = 219 - ord(p)
```

### XOR Cipher Formula
```
Encryption: C = P ⊕ K
Decryption: P = C ⊕ K

Where:
  ⊕ = XOR (bitwise exclusive OR)
  Key is repeated to match plaintext length
```

### Affine Cipher Formula
```
Encryption: C = (a × P + b) mod 26
Decryption: P = a⁻¹ × (C - b) mod 26

Where:
  a = Multiplicative key (must be coprime with 26)
  b = Additive key
  a⁻¹ = Modular multiplicative inverse of a mod 26
  
Modular Inverse Calculation (Extended Euclidean Algorithm):
  gcd(a, 26) = 1 (required condition)
  a⁻¹ ≡ a^φ(26)-1 (mod 26) using Euler's theorem
```

### Image Encryption (XOR Method)
```
Encryption: pixel[i] = pixel[i] ⊕ (key_byte[i mod len(key)] + len(key)) & 0xFF
Decryption: pixel[i] = pixel[i] ⊕ (key_byte[i mod len(key)] + len(key)) & 0xFF

Where:
  pixel[i] = Pixel value at position i
  key_byte = Key converted to bytes
  & 0xFF = Modulo 256 operation
```

### Image Encryption (ROT13 Method)
```
Pixel Mapping: char_index = (pixel_value × 26) / 256
Rotation: rotated_char = alphabet[(char_index + 13) mod 26]
Reverse Mapping: new_pixel = (rotated_index × 255) / 25
```

### File Encryption (AES-256-CBC)
```
Key Derivation: key = PBKDF2-SHA256(password, salt, 100000 iterations, 16 bytes)
Encryption: ciphertext = AES-256-CBC(plaintext, key, IV)
Format: [ext_length][extension][salt][IV][ciphertext]

Where:
  ext_length = 1 byte (length of extension)
  extension = Original file extension (UTF-8 encoded)
  salt = 8 random bytes
  IV = 16 random bytes (Initialization Vector)
  ciphertext = Encrypted and padded data
```

---

## Cryptanalysis Methods

### 1. Frequency Analysis
Analyzes the frequency of letters in the ciphertext and compares with expected English letter frequencies.

**Algorithm:**
```
1. Count occurrence of each letter
2. Calculate percentage frequency
3. Compare with English frequency distribution
4. Score based on deviation from expected frequencies
```

**English Letter Frequencies (approximate):**
- E: 12.7%, T: 9.1%, A: 8.2%, O: 7.5%, I: 7.0%
- N: 6.7%, S: 6.3%, H: 6.1%, R: 5.9%, D: 4.3%

### 2. Brute Force Attack
Tries all possible keys and scores results based on English language frequency.

**Supported Ciphers:**
- Caesar: 26 possible keys
- Vigenère: Common dictionary words
- XOR: Common passwords
- Substitution: Frequency-based mapping
- Atbash: 1 possible key
- ROT13: 1 possible key

### 3. Known Plaintext Attack
Uses known plaintext-ciphertext pairs to deduce the encryption key.

**Caesar Cipher:**
```
Key = (Ciphertext[0] - Plaintext[0]) mod 26
```

**Vigenère Cipher:**
```
Key[i] = (Ciphertext[i] - Plaintext[i]) mod 26
```

**Affine Cipher:**
```
Two equations from two plaintext-ciphertext pairs:
  C1 = (a × P1 + b) mod 26
  C2 = (a × P2 + b) mod 26

Solve for a and b using modular arithmetic
```

**XOR Cipher:**
```
Key[i] = Ciphertext[i] ⊕ Plaintext[i]
```

### 4. Scoring Function
```
Score = 100 - Σ|expected_frequency[char] - actual_frequency[char]|

Higher score indicates more likely plaintext
```

---

## Project Structure

```
EncryptoLab/
├── main.py                 # Entry point
├── gui.py                  # GUI implementation (Tkinter)
├── cipher_logic.py         # Encryption algorithms
├── utils.py                # Utility functions
├── encrypto_lab_log.txt    # Application log file
├── Images/                 # UI icons and images
│   ├── about.png
│   ├── encrypted.png
│   ├── encryption.png
│   ├── pentesting.png
│   ├── problem-solving.png
│   ├── secuirty.png
│   ├── sign_14026986.png
│   └── text-to-image.png
└── README.md               # This file
```

---

## Technical Details

### Dependencies
- **tkinter** - GUI framework (built-in with Python)
- **PIL (Pillow)** - Image processing
- **pycryptodome** - Cryptographic functions (AES, PBKDF2, etc.)
- **hashlib** - Hashing functions
- **zlib** - Compression
- **struct** - Binary data handling
- **collections** - Counter for frequency analysis
- **re** - Regular expressions

### Key Classes

#### CaesarCipher
```python
encrypt(text: str, key: int) -> str
decrypt(text: str, key: int) -> str
```

#### VigenereCipher
```python
encrypt(text: str, key: str) -> str
decrypt(text: str, key: str) -> str
```

#### AffineCipher
```python
encrypt(text: str, key: tuple[int, int]) -> str
decrypt(text: str, key: tuple[int, int]) -> str
```

#### ImageCipher
```python
encrypt(image: Image.Image, key: str, method: str) -> Image.Image
decrypt(image: Image.Image, key: str, method: str) -> Image.Image
brute_force_image(image: Image.Image) -> list[tuple[str, Image.Image, float]]
```

#### FileCipher
```python
encrypt(data: bytes, password: str, extension: str, compress: bool) -> bytes
decrypt(data: bytes, password: str, decompress: bool) -> tuple[bytes, str]
```

#### Cryptanalysis
```python
frequency_analysis(text: str) -> dict
brute_force_caesar(text: str) -> list[tuple[int, str, float]]
brute_force_vigenere(text: str, max_key_length: int) -> list[tuple[str, str, float]]
known_plaintext_attack(ciphertext: str, plaintext: str, cipher_type: str) -> tuple
brute_force(text_or_data, cipher_type: str) -> list
```

### Security Considerations

1. **Caesar & Substitution Ciphers** - Educational only, not secure
2. **Vigenère Cipher** - Vulnerable to frequency analysis and Kasiski examination
3. **XOR Cipher** - Vulnerable to known plaintext attacks
4. **Affine Cipher** - Limited keyspace (only 312 valid keys)
5. **File Encryption** - Uses AES-256-CBC with PBKDF2, suitable for real-world use
6. **Image Encryption** - Pixel-level XOR, not cryptographically secure

---

## Examples

### Example 1: Caesar Cipher Encryption
```
Plaintext: HELLO
Key: 3
Ciphertext: KHOOR

Calculation:
H (7) + 3 = 10 (K)
E (4) + 3 = 7 (H)
L (11) + 3 = 14 (O)
L (11) + 3 = 14 (O)
O (14) + 3 = 17 (R)
```

### Example 2: Vigenère Cipher Encryption
```
Plaintext: HELLO
Key: KEY
Ciphertext: RIJVS

Calculation:
H + K(10) = R
E + E(4) = I
L + Y(24) = J
L + K(10) = V
O + E(4) = S
```

### Example 3: Affine Cipher Encryption
```
Plaintext: HELLO
Key: (5, 8)
Ciphertext: RCLLA

Calculation:
H(7): (5×7 + 8) mod 26 = 43 mod 26 = 17 (R)
E(4): (5×4 + 8) mod 26 = 28 mod 26 = 2 (C)
L(11): (5×11 + 8) mod 26 = 63 mod 26 = 11 (L)
L(11): (5×11 + 8) mod 26 = 63 mod 26 = 11 (L)
O(14): (5×14 + 8) mod 26 = 78 mod 26 = 0 (A)
```

### Example 4: XOR Cipher Encryption
```
Plaintext: HELLO
Key: KEY
Ciphertext: (binary representation)

Calculation:
H(72) ⊕ K(75) = 3
E(69) ⊕ E(69) = 0
L(76) ⊕ Y(89) = 13
L(76) ⊕ K(75) = 1
O(79) ⊕ E(69) = 14
```

### Example 5: File Encryption
```
Original File: document.txt
Password: MySecurePassword123
Encrypted File: document.enc

Process:
1. Read file content
2. Compress with zlib
3. Generate random salt (8 bytes)
4. Derive key using PBKDF2-SHA256
5. Generate random IV (16 bytes)
6. Encrypt with AES-256-CBC
7. Prepend extension, salt, and IV
```

---

## Logging

The application maintains a log file (`encrypto_lab_log.txt`) that records:
- Session start times
- Cipher operations (encrypt/decrypt)
- File uploads and downloads
- Brute force attempts
- Cryptanalysis operations
- User interactions

---

## Educational Use

EncryptoLab is designed for:
- Learning cryptography concepts
- Understanding encryption algorithms
- Practicing cryptanalysis techniques
- Exploring cipher vulnerabilities
- Educational demonstrations

**Note:** This tool is for educational purposes. Do not use classical ciphers for real-world security. Use modern encryption standards (AES, RSA, etc.) for actual data protection.

---

## Troubleshooting

### Issue: "Key must be coprime with 26" (Affine Cipher)
**Solution:** Choose an 'a' value that is coprime with 26. Valid values: 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25

### Issue: "Substitution key must be 26 unique letters"
**Solution:** Ensure the key contains exactly 26 different uppercase letters (A-Z)

### Issue: Image encryption produces corrupted output
**Solution:** Ensure the image format is supported (PNG, JPG, BMP). Try converting to PNG first.

### Issue: File decryption fails
**Solution:** Verify the password is correct and the file hasn't been corrupted.

---

## License

This project is provided for educational purposes.

---

## Author

Maaz Ansari & EncryptoLab Development Team 

---

## Version History

- **v1.0** - Initial release with 7 text ciphers, image encryption, file encryption, and cryptanalysis tools

---

## Support & Feedback

For issues, suggestions, or improvements, please refer to the application's Help section or contact the development team.
https://maazansari.vercel.app/contact

---

**Last Updated:** June 2025
