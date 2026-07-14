"""
PRODIGY_CS_02 - Pixel Manipulation for Image Encryption
--------------------------------------------------------
A simple image encryption/decryption tool that manipulates pixel
values directly. It uses an XOR operation with a user-defined key,
which makes the process fully reversible - running it twice with
the same key restores the original image.

Author: Nitesh kumar sahu
"""

from PIL import Image
import os


def encrypt_image(input_path: str, output_path: str, key: int):
    """
    Encrypt an image by XOR-ing every pixel's RGB values with a key.
    XOR is used because it is its own inverse: (pixel ^ key) ^ key = pixel
    """
    img = Image.open(input_path)
    img = img.convert("RGB")  # ensure consistent 3-channel format
    pixels = img.load()
    width, height = img.size

    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            pixels[x, y] = (r ^ key, g ^ key, b ^ key)

    img.save(output_path)
    print(f"Image encrypted and saved to: {output_path}")


def decrypt_image(input_path: str, output_path: str, key: int):
    """
    Decrypt an image encrypted with encrypt_image().
    Since XOR is symmetric, decryption uses the exact same operation.
    """
    encrypt_image(input_path, output_path, key)  # XOR again with same key
    print(f"Image decrypted and saved to: {output_path}")


def get_key() -> int:
    """Prompt the user for a valid key value between 0 and 255."""
    while True:
        try:
            key = int(input("Enter key value (0-255): ").strip())
            if 0 <= key <= 255:
                return key
            print("Key must be between 0 and 255.")
        except ValueError:
            print("Please enter a valid whole number.")


def get_valid_path(prompt: str) -> str:
    """Prompt the user for a file path that actually exists."""
    while True:
        path = input(prompt).strip().strip('"')
        if os.path.isfile(path):
            return path
        print(f"File not found: {path}")


def main():
    print("=" * 50)
    print("   PIXEL MANIPULATION - IMAGE ENCRYPTION TOOL")
    print("=" * 50)

    while True:
        print("\nChoose an option:")
        print("1. Encrypt an image")
        print("2. Decrypt an image")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ").strip()

        if choice == '1':
            input_path = get_valid_path("Enter path to the image to encrypt: ")
            output_path = input("Enter output path (e.g. encrypted.png): ").strip()
            key = get_key()
            encrypt_image(input_path, output_path, key)

        elif choice == '2':
            input_path = get_valid_path("Enter path to the image to decrypt: ")
            output_path = input("Enter output path (e.g. decrypted.png): ").strip()
            key = get_key()
            decrypt_image(input_path, output_path, key)

        elif choice == '3':
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()