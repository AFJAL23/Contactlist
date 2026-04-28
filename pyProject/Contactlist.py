contact = {}

while True:
    print("\n===== Contact Book =====")
    print("1. Create Contact")
    print("2. Update Contact")
    print("3. Delete Contact")
    print("4. Search Contact")
    print("5. Count Contacts")
    print("6. Show All Contacts")
    print("7. Exit")

    choice = input("Enter choice (1-7): ")

    # Create
    if choice == '1':
        name = input("Enter name: ")

        if name in contact:
            print(f"{name} already exists.")
        else:
            age = int(input("Enter age: "))
            email = input("Enter email: ")
            mobile = input("Enter mobile: ")

            contact[name] = {
                "age": age,
                "email": email,
                "mobile": mobile
            }

            print(f"{name} added successfully.")

    # Update
    elif choice == '2':
        name = input("Enter name to update: ")

        if name in contact:
            age = int(input("Enter new age: "))
            email = input("Enter new email: ")
            mobile = input("Enter new mobile: ")

            contact[name] = {
                "age": age,
                "email": email,
                "mobile": mobile
            }

            print(f"{name} updated successfully.")
        else:
            print("Contact not found.")

    # Delete
    elif choice == '3':
        name = input("Enter name to delete: ")

        if name in contact:
            del contact[name]
            print(f"{name} deleted successfully.")
        else:
            print("Contact not found.")

    # Search
    elif choice == '4':
        search_name = input("Enter name to search: ")
        found = False

        for name, details in contact.items():
            if search_name.lower() in name.lower():
                print(f"""
Name   : {name}
Age    : {details['age']}
Email  : {details['email']}
Mobile : {details['mobile']}
""")
                found = True

        if not found:
            print("No contact found.")

    # Count
    elif choice == '5':
        print("Total Contacts:", len(contact))

    # Show all
    elif choice == '6':
        if len(contact) == 0:
            print("No contacts saved.")
        else:
            for name, details in contact.items():
                print(f"{name} - {details['mobile']}")

    # Exit
    elif choice == '7':
        print("Goodbye dost!")
        break

    else:
        print("Invalid choice.")