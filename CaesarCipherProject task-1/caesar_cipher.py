# Caesar Cipher Program

def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            if char.isupper():
                result += chr((ord(char) - 65 + shift) % 26 + 65)
            else:
                result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char

    return result


def decrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            if char.isupper():
                result += chr((ord(char) - 65 - shift) % 26 + 65)
            else:
                result += chr((ord(char) - 97 - shift) % 26 + 97)
        else:
            result += char

    return result


# User Input
message = input("Enter your message: ")
shift_value = int(input("Enter shift value: "))

choice = input("Type 'e' for Encrypt or 'd' for Decrypt: ")

if choice == 'e':
    encrypted_text = encrypt(message, shift_value)
    print("Encrypted Text:", encrypted_text)

elif choice == 'd':
    decrypted_text = decrypt(message, shift_value)
    print("Decrypted Text:", decrypted_text)

else:
    print("Invalid choice!")