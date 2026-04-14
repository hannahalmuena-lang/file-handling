try:
    file = open("message.txt" , "x") 
    print ("file created successfully!")
    file.close()
except FileExistsError:
    print("Error: File already exists.0")
    
while True:
    print("\n--- Simple Message App ---")
    print("1. Send a message")
    print("2. Veiw all message")
    print("3. Exit")
    
    choice = input("Enter your choice (1-3):")
    
    if choice == "1":
            message = input("Enter your mmessage:")
            try:
                with open("message.txt","a") as file:
                    file.write(message + "\n")
                    print("Message sent!")
            except Exception as e:
                print("Error File")
                
                
    elif choice == "2":
        try:
            with open("message.txt", "r") as file:
                print("\n--- Message ---")
                print(file.read())
        except FileNotFoundError:
            print("Error")
            
    elif choice == "3":
            print("Exiting program...")
            break
    else:
            print("Invalid choice.Please try again.")
            