def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")

    with open("contacts.txt", "a") as f:
        f.write(f"{name},{phone},{email}\n")

    print("Contact added successfully!")


def view_contacts():
    try:
        with open("contacts.txt", "r") as f:
            data = f.readlines()
            if not data:
                print("No contacts found!")
                return
            for i, line in enumerate(data):
                name, phone, email = line.strip().split(",")
                print(f"{i}. {name} | {phone} | {email}")
    except FileNotFoundError:
        print("No contacts file found!")


def search_contact():
    name_search = input("Enter name to search: ").lower()
    found = False

    with open("contacts.txt", "r") as f:
        for line in f:
            name, phone, email = line.strip().split(",")
            if name.lower() == name_search:
                print(f"Found: {name} | {phone} | {email}")
                found = True

    if not found:
        print("Contact not found!")


def delete_contact():
    view_contacts()
    index = int(input("Enter index to delete: "))

    with open("contacts.txt", "r") as f:
        data = f.readlines()

    if 0 <= index < len(data):
        data.pop(index)

        with open("contacts.txt", "w") as f:
            f.writelines(data)

        print("Contact deleted!")
    else:
        print("Invalid index!")


def update_contact():
    view_contacts()
    index = int(input("Enter index to update: "))

    with open("contacts.txt", "r") as f:
        data = f.readlines()

    if 0 <= index < len(data):
        name = input("Enter new name: ")
        phone = input("Enter new phone: ")
        email = input("Enter new email: ")

        data[index] = f"{name},{phone},{email}\n"

        with open("contacts.txt", "w") as f:
            f.writelines(data)

        print("Contact updated!")
    else:
        print("Invalid index!")


while True:
    print("\n--- Contact Book ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        update_contact()
    elif choice == "5":
        delete_contact()
    elif choice == "6":
        break
    else:
        print("Invalid choice!")