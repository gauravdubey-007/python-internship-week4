"""Contact Book using a Dictionary: add, search, update, delete contacts."""

# Dictionary: name -> phone number
contacts = {}


def add_contact():
    name = input("Enter name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    if name.lower() in (n.lower() for n in contacts):
        print(f"'{name}' already exists. Use Update to change the number.")
        return
    phone = input("Enter phone number: ").strip()
    if not phone.isdigit() or len(phone) < 7:
        print("Invalid phone number. Use digits only (minimum 7).")
        return
    contacts[name] = phone
    print(f"Contact '{name}' added.")


def find_name(name):
    """Return the stored name matching `name` (case-insensitive), or None."""
    for stored in contacts:
        if stored.lower() == name.lower():
            return stored
    return None


def search_contact():
    name = input("Enter name to search: ").strip()
    stored = find_name(name)
    if stored:
        print(f"{stored} : {contacts[stored]}")
        return
    # Partial match fallback
    matches = [n for n in contacts if name.lower() in n.lower()] if name else []
    if matches:
        print("Did you mean:")
        for n in matches:
            print(f"  {n} : {contacts[n]}")
    else:
        print("Contact not found.")


def update_contact():
    name = input("Enter name to update: ").strip()
    stored = find_name(name)
    if not stored:
        print("Contact not found.")
        return
    phone = input("Enter new phone number: ").strip()
    if not phone.isdigit() or len(phone) < 7:
        print("Invalid phone number. Use digits only (minimum 7).")
        return
    contacts[stored] = phone
    print(f"Contact '{stored}' updated.")


def delete_contact():
    name = input("Enter name to delete: ").strip()
    stored = find_name(name)
    if not stored:
        print("Contact not found.")
        return
    del contacts[stored]
    print(f"Contact '{stored}' deleted.")


def view_contacts():
    if not contacts:
        print("Contact book is empty.")
        return
    print(f"\n{'Name':<20}{'Phone':<15}")
    print("-" * 35)
    for name, phone in sorted(contacts.items()):
        print(f"{name:<20}{phone:<15}")


def show_menu():
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. View All Contacts")
    print("6. Exit")


def main():
    actions = {
        "1": add_contact,
        "2": search_contact,
        "3": update_contact,
        "4": delete_contact,
        "5": view_contacts,
    }
    while True:
        show_menu()
        choice = input("Choose an option (1-6): ").strip()
        if choice == "6":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid option. Please choose 1-6.")


if __name__ == "__main__":
    main()
