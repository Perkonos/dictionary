phonebook = []

while True:
    command = input("шо нада? (add/delete/search/show/exit)")
    if command == "exit":
        break
    elif command == "add":
        name = input("NAMEEE")
        phone = input("альо")
        phonebook.append({"name": name, "phone": phone})
    elif command == "delete":
        id = int(input("цифіркі клацні"))
        phonebook.pop(id)
    elif command == "search":
        name = input("кого нада?")
        for user in phonebook:
            if user["name"] == name:
                print(f"user{user["name"]} - {user["phone"]}")
                break
        else:
            print("бобік здох")
    elif command == "show":
        for user in phonebook:
            print(user["name"], user["phone"])