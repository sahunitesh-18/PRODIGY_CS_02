# PRODIGY_CS_02 - Pixel Manipulation for Image Encryption

## 📌 Task Description
This project is **Task 2** of the Cybersecurity Internship at **Prodigy InfoTech**.

The goal is to develop a simple image encryption tool using **pixel manipulation**. The tool performs a basic mathematical operation on each pixel to encrypt an image, and reverses that operation to decrypt it back to its original form.

## 🔐 How It Works
Every pixel in the image has Red, Green, and Blue (RGB) values, each ranging from 0-255. This tool encrypts an image by applying a bitwise **XOR** operation to every pixel's RGB values using a user-defined key.

XOR is used because it is **its own inverse**:
```
(pixel XOR key) XOR key = pixel
```

This means the exact same operation can be used for both encryption and decryption — running it twice with the same key restores the original image perfectly.

## ⚙️ Features
- Encrypt any image using a user-defined key (0-255)
- Decrypt an encrypted image back to its original form using the same key
- Works with `.png`, `.jpg`, and `.jpeg` images
- Simple menu-driven command-line interface
- Fully lossless - decrypted image is pixel-for-pixel identical to the original

## 🧪 Example
```
Choose an option:
1. Encrypt an image
2. Decrypt an image
3. Exit
Enter your choice (1/2/3): 1
Enter path to the image to encrypt: test.jpg
Enter output path (e.g. encrypted.png): encrypted.png
Enter key value (0-255): 50

Image encrypted and saved to: encrypted.png
```

Running decryption with the same key (`50`) on `encrypted.png` restores the original image exactly.

## 🧠 Key Concepts Learned
- Digital images as grids of pixel values (RGB channels)
- Bitwise XOR operation and why it's reversible
- Using the Pillow (PIL) library to read, modify, and save images in Python
- Difference between lossless (PNG) and lossy (JPEG) formats when handling pixel-level data
- Building an interactive CLI tool for file-based operations

## 📎 About
This task was completed as part of the **Prodigy InfoTech Cybersecurity Internship**.

---