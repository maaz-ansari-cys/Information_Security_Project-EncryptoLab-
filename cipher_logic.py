from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
from Crypto.Util.number import GCD
import zlib
import string
import re
from collections import Counter
import hashlib
import struct
from PIL import Image
import string
class CaesarCipher:
    """A cipher that shifts letters by a fixed number (key)."""
    def encrypt(self, text: str, key: int) -> str:
        if not isinstance(key, int):
            raise ValueError("Caesar key must be an integer.")
        return ''.join(
            chr((ord(c) - 65 + key) % 26 + 65) if c.isupper() else
            chr((ord(c) - 97 + key) % 26 + 97) if c.islower() else c
            for c in text
        )

    def decrypt(self, text: str, key: int) -> str:
        return self.encrypt(text, -key)


class VigenereCipher:
    def __init__(self):
        self.alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def encrypt(self, text, key):
        if not key:
            raise ValueError("Key cannot be empty")
        key = key.upper()
        result = ""
        key_index = 0
        for char in text:
            if char.isalpha():
                shift = self.alphabet.index(key[key_index % len(key)])
                char_pos = self.alphabet.index(char.upper())
                new_pos = (char_pos + shift) % 26
                new_char = self.alphabet[new_pos]
                result += new_char if char.isupper() else new_char.lower()
                key_index += 1
            else:
                result += char
        return result

    def decrypt(self, text, key):
        if not key:
            raise ValueError("Key cannot be empty")
        key = key.upper()
        result = ""
        key_index = 0
        for char in text:
            if char.isalpha():
                shift = self.alphabet.index(key[key_index % len(key)])
                char_pos = self.alphabet.index(char.upper())
                new_pos = (char_pos - shift) % 26
                new_char = self.alphabet[new_pos]
                result += new_char if char.isupper() else new_char.lower()
                key_index += 1
            else:
                result += char
        return result

class AtbashCipher:
    """A cipher that reverses the alphabet (A↔Z, B↔Y, etc.)."""
    def encrypt(self, text: str, key: None = None) -> str:
        return ''.join(
            chr(155 - ord(c)) if c.isupper() else
            chr(219 - ord(c)) if c.islower() else c
            for c in text
        )

    def decrypt(self, text: str, key: None = None) -> str:
        return self.encrypt(text)

class XORCipher:
    """A cipher that applies XOR operation with a key to each character."""
    def encrypt(self, text: str, key: str) -> str:
        if not key:
            raise ValueError("XOR key cannot be empty.")
        key = (key * (len(text) // len(key) + 1))[:len(text)]
        return ''.join(chr(ord(t) ^ ord(k)) for t, k in zip(text, key))

    def decrypt(self, text: str, key: str) -> str:
        return self.encrypt(text, key)


class SubstitutionCipher:
    def encrypt(self, text: str, key: str) -> str:
        if len(key) != 26 or not re.match(r'^[A-Z]{26}$', key) or len(set(key)) != 26:
            raise ValueError("Substitution key must be a unique 26-letter uppercase string.")
        mapping_upper = str.maketrans(string.ascii_uppercase, key)
        mapping_lower = str.maketrans(string.ascii_lowercase, key.lower())
        result = ''
        for c in text:
            if c.isupper():
                result += c.translate(mapping_upper)
            elif c.islower():
                result += c.translate(mapping_lower)
            else:
                result += c
        return result
    def decrypt(self, text: str, key: str) -> str:
        if len(key) != 26 or not re.match(r'^[A-Z]{26}$', key) or len(set(key)) != 26:
            raise ValueError("Substitution key must be a unique 26-letter uppercase string.")
        reverse_mapping = str.maketrans(key, string.ascii_uppercase)
        return text.translate(reverse_mapping)

class AffineCipher:
    """A cipher using linear transformation E(x) = (ax + b) mod 26."""
    def encrypt(self, text: str, key: tuple[int, int]) -> str:
        a, b = key
        if GCD(a, 26) != 1:
            raise ValueError("a must be coprime with 26.")
        return ''.join(
            chr((a * (ord(c) - 65) + b) % 26 + 65) if c.isupper() else
            chr((a * (ord(c) - 97) + b) % 26 + 97) if c.islower() else c
            for c in text
        )

    def decrypt(self, text: str, key: tuple[int, int]) -> str:
        a, b = key
        if GCD(a, 26) != 1:
            raise ValueError("a must be coprime with 26.")
        def mod_inverse(a: int, m: int) -> int:
            def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
                if a == 0:
                    return b, 0, 1
                gcd, x1, y1 = extended_gcd(b % a, a)
                x = y1 - (b // a) * x1
                y = x1
                return gcd, x, y
            _, x, _ = extended_gcd(a, m)
            return x % m
        a_inv = mod_inverse(a, 26)
        return ''.join(
            chr((a_inv * (ord(c) - 65 - b)) % 26 + 65) if c.isupper() else
            chr((a_inv * (ord(c) - 97 - b)) % 26 + 97) if c.islower() else c
            for c in text
        )

class ROT13Cipher:
    """A special Caesar Cipher with a fixed shift of 13."""
    def encrypt(self, text: str, key: None = None) -> str:
        return CaesarCipher().encrypt(text, 13)

    def decrypt(self, text: str, key: None = None) -> str:
        return self.encrypt(text)



class ImageCipher:
    """A cipher that encrypts/decrypts images using XOR or ROT13 methods."""
    def __init__(self):
        # Define a 26-character alphabet for ROT13
        self.alphabet = string.ascii_uppercase  # A-Z
        self.rot13_map = str.maketrans(
            self.alphabet,
            self.alphabet[13:] + self.alphabet[:13]
        )

    def encrypt(self, image: Image.Image, key: str, method: str = "XOR") -> Image.Image:
        if not isinstance(image, Image.Image):
            raise ValueError("Input must be a PIL Image object.")
        if not key:
            raise ValueError("Key cannot be empty.")
        if method not in ["XOR", "ROT13"]:
            raise ValueError("Method must be 'XOR' or 'ROT13'.")

        # Convert image to RGB mode
        img = image.convert('RGB')
        width, height = img.size
        data = bytearray(img.tobytes())

        if method == "XOR":
            # XOR encryption
            key_bytes = bytearray(key.encode('utf-8'))
            for i in range(len(data)):
                key_index = i % len(key_bytes)
                data[i] ^= (key_bytes[key_index] + len(key)) & 0xFF  # Modulo 256
        else:
            # ROT13 encryption
            # Map pixel values to 26-character alphabet, apply ROT13, map back
            for i in range(len(data)):
                # Scale pixel value (0-255) to alphabet index (0-25)
                char_index = (data[i] * 26) // 256
                char = self.alphabet[char_index]
                # Apply ROT13
                rot_char = char.translate(self.rot13_map)
                rot_index = self.alphabet.index(rot_char)
                # Map back to pixel value range (0-255)
                data[i] = (rot_index * 255) // 25

        # Reconstruct the image
        return Image.frombytes(img.mode, (width, height), bytes(data))

    def decrypt(self, image: Image.Image, key: str, method: str = "XOR") -> Image.Image:
        # XOR is symmetric, so encrypt = decrypt
        # For ROT13, since it’s also symmetric (shift by 13 again), same function applies
        return self.encrypt(image, key, method)

    def rot13_encrypt_decrypt(self, image: Image.Image, key: str) -> Image.Image:
        """Enhanced ROT13 encryption/decryption with key-based shift and smoother pixel mapping."""
        if not isinstance(image, Image.Image):
            raise ValueError("Input must be a PIL Image object.")
        if not key:
            raise ValueError("Key cannot be empty.")

        # Convert image to RGB mode
        img = image.convert('RGB')
        width, height = img.size
        data = bytearray(img.tobytes())

        # Use key to influence shift (13 + hash of key for variability)
        key_hash = sum(ord(c) for c in key) % 26
        shift = (13 + key_hash) % 26
        for i in range(len(data)):
            # Map pixel value (0-255) to alphabet index (0-25)
            char_index = (data[i] * 26) // 256
            char = self.alphabet[char_index]
            # Apply ROT13 with dynamic shift
            new_index = (self.alphabet.index(char) + shift) % 26
            rot_char = self.alphabet[new_index]
            # Smooth mapping back to pixel value range (0-255)
            data[i] = (self.alphabet.index(rot_char) * 255) // 25

        # Reconstruct the image
        return Image.frombytes(img.mode, (width, height), bytes(data))

    def brute_force_image(self, image: Image.Image) -> list[tuple[str, Image.Image, float]]:
        if not isinstance(image, Image.Image):
            raise ValueError("Input must be a PIL Image object.")
        results = []
        common_keys = ["secret", "key", "pass", "image", "test"]
        for key in common_keys:
            # Try XOR decryption
            decrypted_data = self.decrypt(image, key, method="XOR")
            score = 100 if decrypted_data.tobytes().startswith(b'\x89PNG') or decrypted_data.tobytes().startswith(b'\xff\xd8') else 0
            results.append((key, decrypted_data, score))
            # Try original ROT13 decryption
            decrypted_data = self.decrypt(image, key, method="ROT13")
            score = 100 if decrypted_data.tobytes().startswith(b'\x89PNG') or decrypted_data.tobytes().startswith(b'\xff\xd8') else 0
            results.append((key, decrypted_data, score))
            # Try enhanced ROT13 decryption
            decrypted_data = self.rot13_encrypt_decrypt(image, key)
            score = 100 if decrypted_data.tobytes().startswith(b'\x89PNG') or decrypted_data.tobytes().startswith(b'\xff\xd8') else 0
            results.append((key, decrypted_data, score))
        return sorted(results, key=lambda x: x[2], reverse=True)
# class ImageCipher:
#     """A cipher that encrypts/decrypts images by XORing pixel values with a key."""
#     def encrypt(self, image: Image.Image, key: str) -> Image.Image:
#         if not isinstance(image, Image.Image):
#             raise ValueError("Input must be a PIL Image object.")
#         if not key:
#             raise ValueError("Key cannot be empty.")
#         # Ensure image is in RGB mode
#         img = image.convert('RGB')
#         width, height = img.size
#         data = bytearray(img.tobytes())
#         key_bytes = bytearray(key.encode('utf-8'))
        
#         # Apply XOR with key and incorporate key length for uniqueness
#         for i in range(len(data)):
#             # Use a combination of key byte and key length to ensure uniqueness
#             key_index = i % len(key_bytes)
#             data[i] ^= (key_bytes[key_index] + len(key)) & 0xFF  # Modulo 256 to keep within byte range
        
#         # Reconstruct the image
#         return Image.frombytes(img.mode, (width, height), bytes(data))

#     def decrypt(self, image: Image.Image, key: str) -> Image.Image:
#         return self.encrypt(image, key)  # XOR is symmetric

    # def brute_force_image(self, image: Image.Image) -> list[tuple[str, Image.Image, float]]:
    #     if not isinstance(image, Image.Image):
    #         raise ValueError("Input must be a PIL Image object.")
    #     results = []
    #     common_keys = ["secret", "key", "pass", "image", "test"]
    #     for key in common_keys:
    #         decrypted_data = self.decrypt(image, key)
    #         # Score based on image signatures (PNG: b'\x89PNG', JPEG: b'\xff\xd8')
    #         score = 100 if decrypted_data.tobytes().startswith(b'\x89PNG') or decrypted_data.tobytes().startswith(b'\xff\xd8') else 0
    #         results.append((key, decrypted_data, score))
    #     return sorted(results, key=lambda x: x[2], reverse=True)

class FileCipher:
    """A cipher for encrypting/decrypting files using AES with a password."""
    def __init__(self):
        self.block_size = 16  # AES block size in bytes

    def _derive_key(self, password: str, salt: bytes) -> bytes:
        """Derive a key from the password using PBKDF2 with a salt."""
        return hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000, self.block_size)

    def encrypt(self, data: bytes, password: str, extension: str, compress: bool = True) -> bytes:
        """
        Encrypt file data with a password and store the original extension.
        Args:
            data: The file data to encrypt.
            password: The password for encryption.
            extension: The original file extension (e.g., '.txt').
            compress: Whether to compress the data before encryption.
        Returns:
            bytes: The encrypted data with the extension prepended.
        """
        if not password:
            raise ValueError("Password cannot be empty.")
        processed_data = zlib.compress(data) if compress else data
        salt = get_random_bytes(8)
        key = self._derive_key(password, salt)
        iv = get_random_bytes(self.block_size)
        padded_data = pad(processed_data, self.block_size)
        cipher = AES.new(key, AES.MODE_CBC, iv)
        encrypted_data = cipher.encrypt(padded_data)
        ext_bytes = extension.encode('utf-8')
        if len(ext_bytes) > 255:
            raise ValueError("Extension too long (max 255 bytes).")
        ext_length = len(ext_bytes)
        return struct.pack('!B', ext_length) + ext_bytes + salt + iv + encrypted_data

    def decrypt(self, data: bytes, password: str, decompress: bool = True) -> tuple[bytes, str]:
        """
        Decrypt file data with a password and extract the original extension.
        Args:
            data: The encrypted data.
            password: The password for decryption.
            decompress: Whether to decompress the data after decryption.
        Returns:
            tuple: (decrypted data, original extension)
        """
        if not password:
            raise ValueError("Password cannot be empty.")
        if len(data) < 25:
            raise ValueError("Encrypted data is too short.")
        ext_length = struct.unpack('!B', data[:1])[0]
        if ext_length == 0 or len(data) < 1 + ext_length + 24:
            raise ValueError("Invalid extension length in encrypted data.")
        extension = data[1:1 + ext_length].decode('utf-8')
        salt = data[1 + ext_length:1 + ext_length + 8]
        iv = data[1 + ext_length + 8:1 + ext_length + 8 + self.block_size]
        encrypted_data = data[1 + ext_length + 8 + self.block_size:]
        key = self._derive_key(password, salt)
        cipher = AES.new(key, AES.MODE_CBC, iv)
        padded_data = cipher.decrypt(encrypted_data)
        decrypted_data = unpad(padded_data, self.block_size)
        final_data = zlib.decompress(decrypted_data) if decompress else decrypted_data
        return final_data, extension

class Cryptanalysis:
    """A class to perform cryptanalysis on encrypted data."""
    def __init__(self):
        self.english_freq = {
            'e': 12.7, 't': 9.1, 'a': 8.2, 'o': 7.5, 'i': 7.0, 'n': 6.7, 's': 6.3, 'h': 6.1,
            'r': 5.9, 'd': 4.3, 'l': 4.0, 'u': 2.8
        }

    def _score_text(self, text: str) -> float:
        """Score text based on English letter frequency."""
        freq = self.frequency_analysis(text)
        score = 0
        for char, exp_freq in self.english_freq.items():
            act_freq = freq.get(char, 0)
            score += abs(exp_freq - act_freq)
        return 100 - score

    def frequency_analysis(self, text: str) -> dict:
        """Perform frequency analysis on the text."""
        text = re.sub(r'[^a-zA-Z]', '', text.lower())
        total = len(text)
        if total == 0:
            return {}
        freq = Counter(text)
        return {char: (count / total * 100) for char, count in freq.items()}

    def known_plaintext_attack(self, ciphertext: str, plaintext: str, cipher_type: str) -> tuple:
        """Perform a known-plaintext attack to deduce the key and decrypt the ciphertext."""
        if not ciphertext or not plaintext:
            raise ValueError("Ciphertext and plaintext cannot be empty.")
        if len(plaintext) > len(ciphertext):
            raise ValueError("Plaintext cannot be longer than ciphertext.")

        # Normalize inputs for alphabetic ciphers
        if cipher_type in ["Caesar", "Vigenère", "Affine", "Substitution"]:
            ciphertext = ciphertext.upper()
            plaintext = plaintext.upper()
            # Filter only alphabetic characters, preserving positions
            pairs = [(c, p) for c, p in zip(ciphertext, plaintext) if c.isalpha() and p.isalpha()]
            if not pairs:
                raise ValueError("No valid alphabetic pairs found in plaintext-ciphertext.")
            ciphertext_alpha, plaintext_alpha = zip(*pairs)
            ciphertext_alpha, plaintext_alpha = ''.join(ciphertext_alpha), ''.join(plaintext_alpha)

        if cipher_type == "Caesar":
            if len(plaintext_alpha) < 1:
                raise ValueError("At least one alphabetic pair required for Caesar.")
            shift = (ord(ciphertext_alpha[0]) - ord(plaintext_alpha[0])) % 26
            decrypted = CaesarCipher().decrypt(ciphertext, shift)
            return shift, decrypted

        elif cipher_type == "Vigenère":
            if len(plaintext_alpha) < 1:
                raise ValueError("At least one alphabetic pair required for Vigenère.")
            key = ''.join(chr((ord(c) - ord(p)) % 26 + 65) for c, p in zip(ciphertext_alpha, plaintext_alpha))
            decrypted = VigenereCipher().decrypt(ciphertext, key)
            return key, decrypted

        elif cipher_type == "XOR":
            if len(plaintext) < 1:
                raise ValueError("At least one character required for XOR.")
            key = ''.join(chr(ord(c) ^ ord(p)) for c, p in zip(ciphertext[:len(plaintext)], plaintext))
            decrypted = XORCipher().decrypt(ciphertext, key)
            return key, decrypted

        elif cipher_type == "Affine":
            if len(plaintext_alpha) < 2:
                raise ValueError("At least two alphabetic pairs required for Affine.")
            c1, c2 = ord(ciphertext_alpha[0]) - 65, ord(ciphertext_alpha[1]) - 65
            p1, p2 = ord(plaintext_alpha[0]) - 65, ord(plaintext_alpha[1]) - 65
            def mod_inverse(a: int, m: int) -> int:
                def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
                    if a == 0:
                        return b, 0, 1
                    gcd, x1, y1 = extended_gcd(b % a, a)
                    x = y1 - (b // a) * x1
                    y = x1
                    return gcd, x, y
                _, x, _ = extended_gcd(a, m)
                return x % m
            diff_p = (p1 - p2) % 26
            diff_c = (c1 - c2) % 26
            if diff_p == 0:
                raise ValueError("Plaintext letters must be distinct for Affine.")
            a_inv = mod_inverse(diff_p, 26)
            a = (diff_c * a_inv) % 26
            if GCD(a, 26) != 1:
                raise ValueError("Deduced 'a' is not coprime with 26.")
            b = (c1 - a * p1) % 26
            key = (a, b)
            decrypted = AffineCipher().decrypt(ciphertext, key)
            return key, decrypted
        else:
            raise ValueError(f"Unsupported cipher for known-plaintext attack: {cipher_type}")
        # elif cipher_type == "Substitution":
        #     if len(plaintext_alpha) < 1:
        #         raise ValueError("At least one alphabetic pair required for Substitution.")
        #     key = ['_'] * 26  # Placeholder for key
        #     for c, p in zip(ciphertext_alpha, plaintext_alpha):
        #         key[ord(c) - 65] = p
        #     mapped_count = len(set(plaintext_alpha))
        #     partial_key = ''.join(c if c != '_' else 'A' for c in key)  # Fill gaps with 'A' as placeholder
        #     decrypted = SubstitutionCipher().decrypt(ciphertext, partial_key)  # Attempt decryption with partial key
        #     return (partial_key, f"Partial mapping ({mapped_count}/26 letters); decryption may be incomplete"), decrypted


    def brute_force_caesar(self, text: str) -> list[tuple[int, str, float]]:
        results = []
        for shift in range(1, 26):
            decrypted = CaesarCipher().decrypt(text, shift)
            score = self._score_text(decrypted)
            results.append((shift, decrypted, score))
        return sorted(results, key=lambda x: x[2], reverse=True)

    def brute_force_vigenere(self, text: str, max_key_length: int = 5) -> list[tuple[str, str, float]]:
        common_keys = ["KEY", "CODE", "SECRET", "PASS","secret", "ENCRYPT", "A", "B", "C", "TEST", "WORD"]
        results = []
        for key in common_keys:
            if len(key) <= max_key_length:
                try:
                    decrypted = VigenereCipher().decrypt(text, key)
                    score = self._score_text(decrypted)
                    results.append((key, decrypted, score))
                except ValueError:
                    continue
        return sorted(results, key=lambda x: x[2], reverse=True)

    def brute_force_atbash(self, text: str) -> list[tuple[None, str, float]]:
        decrypted = AtbashCipher().decrypt(text)
        score = self._score_text(decrypted)
        return [(None, decrypted, score)]

    def brute_force_xor(self, text: str) -> list[tuple[str, str, float]]:
        common_keys = ["secret", "key", "pass", "a", "b", "c", "123", "test"]
        results = []
        for key in common_keys:
            decrypted = XORCipher().decrypt(text, key)
            score = self._score_text(decrypted)
            results.append((key, decrypted, score))
        return sorted(results, key=lambda x: x[2], reverse=True)
    


    # def brute_force_substitution(self, text: str) -> list[tuple[str, str, float]]:
    #     results = []
    #     if len(text) < 10:  # Minimum length check
    #         raise ValueError("Input text too short for reliable substitution brute-force. Use at least 10 letters.")

    #     freq = self.frequency_analysis(text)
    #     sorted_cipher_letters = sorted(freq.keys(), key=lambda x: freq[x], reverse=True)[:min(6, len(freq))]
    #     english_freq_order = 'ETAOINSHRDLCUMWFGYPBVKJXQZ'

    # # Base key from frequency
    #     key = ['_'] * 26
    #     used = set()
    #     for i, c in enumerate(sorted_cipher_letters):
    #         if i < len(english_freq_order):
    #             pos = ord(c.upper()) - 65
    #             if pos < 26 and pos not in used:
    #                 key[pos] = english_freq_order[i]
    #                 used.add(pos)

    # # Fill remaining with a limited number of permutations
    #     remaining = [l for l in string.ascii_uppercase if l not in key]
    #     if remaining:
    #     # Use only the first 100 permutations to limit computation
    #         for perm in islice(permutations(remaining, 20 - len(used)), 100):
    #             current_key = key.copy()
    #             for i, l in enumerate(perm):
    #                 if i + len(used) < 26:
    #                     current_key[i + len(used)] = l
    #             current_key = ''.join(current_key[:26])
    #             decrypted = SubstitutionCipher().decrypt(text, current_key)
    #             score = self._score_text(decrypted)
    #             results.append((current_key, decrypted, score))

    #     if not results:  # Fallback if no permutations
    #         current_key = ''.join(key[:26]).replace('_', 'A')
    #         decrypted = SubstitutionCipher().decrypt(text, current_key)
    #         score = self._score_text(decrypted)
    #         results.append((current_key, decrypted, score))

    #     return sorted(results, key=lambda x: x[2], reverse=True)[:20]  # Top 20 results       


    def brute_force_substitution(self, text: str) -> list[tuple[str, str, float]]:
        results = []
        if len(text) < 5:  # Minimum length check
            raise ValueError("Input text too short for reliable substitution brute-force. Use at least 5 letters.")

        freq = self.frequency_analysis(text)
        sorted_cipher_letters = sorted(freq.keys(), key=lambda x: freq[x], reverse=True)[:min(5, len(freq))]
        english_freq_order = 'ZYXWVUTSRQPONMLKJIHGFEDCBA'

    # Base key from frequency
        key = ['_'] * 26
        used_positions = set()
        for i, c in enumerate(sorted_cipher_letters):
            if i < len(english_freq_order):
                pos = ord(c.upper()) - 65
                if pos < 26 and pos not in used_positions:
                    key[pos] = english_freq_order[i]
                    used_positions.add(pos)

    # Fill remaining positions with unique letters from the alphabet
        available_letters = [l for l in string.ascii_uppercase if l not in [k for k in key if k != '_']]
        for i in range(26):
            if key[i] == '_':
                if available_letters:
                    key[i] = available_letters.pop(0)
                else:
                    break  # Should not happen with 26 unique letters

    # Ensure key is 26 unique letters
        final_key = ''.join(key)
        if len(final_key) != 26 or len(set(final_key)) != 26:
             raise ValueError("Failed to generate a valid 26-letter unique substitution key.")

        decrypted = SubstitutionCipher().decrypt(text, final_key)
        score = self._score_text(decrypted)
        results.append((final_key, decrypted, score))

        return sorted(results, key=lambda x: x[2], reverse=True)[:20]  # Top 20 results (though only one key here)       

    def brute_force_rot13(self, text: str) -> list[tuple[None, str, float]]:
        decrypted = ROT13Cipher().decrypt(text)
        score = self._score_text(decrypted)
        return [(None, decrypted, score)]

    def brute_force_image(self, image: Image.Image) -> list[tuple[str, Image.Image, float]]:
        if not isinstance(image, Image.Image):
            raise ValueError("Input must be a PIL Image object.")
        results = []
        common_keys = ["secret", "key", "pass", "image", "test"]
        for key in common_keys:
            decrypted_data = ImageCipher().decrypt(image, key)
            # Score based on image signatures (PNG: b'\x89PNG', JPEG: b'\xff\xd8')
            score = 100 if decrypted_data.tobytes().startswith(b'\x89PNG') or decrypted_data.tobytes().startswith(b'\xff\xd8') else 0
            results.append((key, decrypted_data, score))
        return sorted(results, key=lambda x: x[2], reverse=True)

    def brute_force_file(self, data: bytes) -> list[tuple[str, bytes, float]]:
        results = []
        common_passwords = ["password123", "secret", "123456", "file", "test"]
        for pwd in common_passwords:
            try:
                decrypted, ext = FileCipher().decrypt(data, pwd, decompress=True)
                score = 100
                results.append((pwd, decrypted, score))
            except Exception:
                continue
        return results if results else [(None, None, 0)]

    def brute_force(self, text_or_data: str | Image.Image | bytes, cipher_type: str) -> list:
        """Dispatch the appropriate brute force method based on the cipher type."""
        if cipher_type == "Caesar":
            return self.brute_force_caesar(text_or_data)
        elif cipher_type == "Vigenère":
            return self.brute_force_vigenere(text_or_data)
        elif cipher_type == "Atbash":
            return self.brute_force_atbash(text_or_data)
        elif cipher_type == "XOR":
            return self.brute_force_xor(text_or_data)
        elif cipher_type == "Substitution":
            return self.brute_force_substitution(text_or_data)
        elif cipher_type == "Affine":
            return self.brute_force_affine(text_or_data)
        elif cipher_type == "ROT13":
            return self.brute_force_rot13(text_or_data)
        elif cipher_type == "ImageCipher":
            if not isinstance(text_or_data, Image.Image):
             raise ValueError("Input must be a PIL Image object for ImageCipher.")
            return self.brute_force_image(text_or_data)
        elif cipher_type == "FileCipher":
            return self.brute_force_file(text_or_data)
        else:
            raise ValueError(f"Unsupported cipher for brute force: {cipher_type}")

if __name__ == "__main__":
    file_cipher = FileCipher()
    original_data = b"Hello, this is a test file content!"
    password = "mysecretpassword"
    original_extension = ".txt"
    encrypted_data = file_cipher.encrypt(original_data, password, original_extension)
    print("Encrypted data length:", len(encrypted_data))
    decrypted_data, ext = file_cipher.decrypt(encrypted_data, password)
    print("Decrypted data:", decrypted_data.decode())
    print("Original extension:", ext)