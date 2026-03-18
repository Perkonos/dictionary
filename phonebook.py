phonebook = []

while True:
    command = input("шо нада? (add/delete/search/show/exit)")
    if command == "exit":
        break
    elif command == "add":
        name = input("NAMEEE")
        phone = input("альо")
        phonebook.append({"name": name, "phone": phone})