def start_keylogger():
    print("Simple Keylogger (Educational Purpose Only)")
    print("Type something (type 'exit' to stop):")

    with open("keylog.txt", "a") as file:
        while True:
            user_input = input()

            if user_input.lower() == "exit":
                print("Keylogging stopped.")
                break

            file.write(user_input + "\n")

start_keylogger()