try:
    file = open("message.txt", "x")
    file.close()
    print("File created successfully!")
except FileExistsError:
    print("File already exists.")

while True:
    print("\nWelcome to Messaging App")
    print("1. Send Message")
    print("2. View Messages")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        message = input("Enter your message: ")
        try:
            with open("message.txt", "a") as file:
                file.write(message + "\n")
            print("Message sent!")
        except Exception as e:
            print("Error writing to file:", e)

    elif choice == "2":
        try:
            with open("message.txt", "r") as file:
                print("\n--- Messages ---")
                print(file.read())
        except Exception as e:
            print("Error reading <]file:", e)

    elif choice == "3":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Try again.")