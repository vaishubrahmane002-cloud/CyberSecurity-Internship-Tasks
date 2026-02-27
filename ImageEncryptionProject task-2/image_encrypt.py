from PIL import Image

def encrypt_image(input_path, output_path, key):
    img = Image.open(input_path)
    pixels = img.load()

    width, height = img.size

    for i in range(width):
        for j in range(height):
            r, g, b = pixels[i, j]

            r = (r + key) % 256
            g = (g + key) % 256
            b = (b + key) % 256

            pixels[i, j] = (r, g, b)

    img.save(output_path)
    print("Image Encrypted Successfully!")


def decrypt_image(input_path, output_path, key):
    img = Image.open(input_path)
    pixels = img.load()

    width, height = img.size

    for i in range(width):
        for j in range(height):
            r, g, b = pixels[i, j]

            r = (r - key) % 256
            g = (g - key) % 256
            b = (b - key) % 256

            pixels[i, j] = (r, g, b)

    img.save(output_path)
    print("Image Decrypted Successfully!")


choice = input("Type 'e' for Encrypt or 'd' for Decrypt: ")
key = int(input("Enter key value (0-255): "))

if choice == 'e':
    encrypt_image("input.jpg", "encrypted.jpg", key)

elif choice == 'd':
    decrypt_image("encrypted.jpg", "decrypted.jpg", key)

else:
    print("Invalid Choice")