contacts = []


def add_contact(contacts, name, phone, email):
    """Add a new contact."""

    assert isinstance(contacts, list)
    assert name.strip() != ""

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    print("Contact added successfully!")


def list_contacts(contacts):
    """Display all contacts."""

    assert isinstance(contacts, list)

    if len(contacts) == 0:
        print("No contacts found.")
    else:
        for contact in contacts:
            print("Name:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            print("----------------")

    return contacts


def find_contact(contacts, name):
    """Find a contact by name."""

    assert isinstance(contacts, list)

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            return contact

    return None


def delete_contact(contacts, name):
    """Delete a contact by name."""

    assert isinstance(contacts, list)

    contact = find_contact(contacts, name)

    if contact:
        contacts.remove(contact)
        print("Contact deleted successfully!")
        return True
    else:
        print("Contact not found.")
        return False


def main():
    """Run the contact book menu."""

    contacts = []

    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. List Contacts")
        print("3. Find Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter name: ")
            phone = input("Enter phone: ")
            email = input("Enter email: ")
            add_contact(contacts, name, phone, email)

        elif choice == "2":
            list_contacts(contacts)

        elif choice == "3":
            name = input("Enter name to find: ")
            result = find_contact(contacts, name)

            if result:
                print(result)
            else:
                print("Contact not found.")

        elif choice == "4":
            name = input("Enter name to delete: ")
            delete_contact(contacts, name)

        elif choice == "5":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")


def test_functions():
    """Test all contact book functions."""

    test_contacts = []

    add_contact(test_contacts, "Ali", "123456789", "ali@gmail.com")
    assert len(test_contacts) == 1

    assert find_contact(test_contacts, "Ali")["name"] == "Ali"

    assert find_contact(test_contacts, "Ahmed") is None

    assert list_contacts(test_contacts) == test_contacts

    assert delete_contact(test_contacts, "Ali") is True

    assert len(test_contacts) == 0

    print("All tests passed!")


if __name__ == "__main__":
    test_functions()
    main()