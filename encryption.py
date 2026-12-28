import random


def main():
    run = True
    encrypted_list = []
    decrypted_list = []
    encrypted = False

    def encrypt(x, y, z):
        for i in range(0, len(x)):
            z = z + chr(ord(x[i]) + y)
        encrypted_list.append(z)
        return z

    def encrypt2(x, y, z):
        for i in range(0, len(x)):
            z = z + chr(ord(x[i]) + y)
        return z

    def decrypt(x, y, z):
        for i in range(0, len(x)):
            z = z + chr(ord(x[i]) - y)
        return z

    print("Hello, this is an encryption/decryption program")

    while run:
        program_choice = input("To start first choose the operation you want (E/D) or X to exit").upper()

        if program_choice != "E" and program_choice != "D" and program_choice != "X":
            print("Sorry, that is invalid, please enter a valid choice")
            continue

        elif program_choice == "X":
            if encrypted:
                show_encrypted = input("Do you want to see all your encrypted messages? (Y/N)").upper()

                if show_encrypted == "Y":
                    print("This is a list of all your encrypted messages: ")
                    print(encrypted_list)
                    break

                elif show_encrypted == "N":
                    break

                else:
                    print("Invalid answer")

            else:
                break

        message = input("Now let's enter your message!")
        key = int(input("Finally type your secret key"))
        result = ""
        result2 = ""

        if program_choice == "E":
            print("The encrypted message is ")
            print("[", encrypt(message, key, result), "]")
            encrypted = True
            decryption_choice = input("Do you want to decrypt you message (Y/N)").upper()

            if decryption_choice == "Y":
                print("The decrypted message is ")
                print("[", decrypt(encrypt2(message, key, result), key, result2), "]")

            elif decryption_choice == "N":
                continue

            else:
                print("Invalid answer")

        elif program_choice == "D":
            print("The decrypted message is ")
            print("[", decrypt(message, key, result), "]")


main()
