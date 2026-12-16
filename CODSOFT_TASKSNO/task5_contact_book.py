"""
CodSoft Internship - Task 5: Contact Book
A contact manager with add, view, search, update and delete features.
Contacts are saved in contacts.json beside this script.
Run: python task5_contact_book.py
"""

import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("contacts.json")


def load_contacts():
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read contacts.json. Starting with an empty list.")
        return []


def save_contacts(contacts):
    try:
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(contacts, file, indent=4, ensure_ascii=False)
    except OSError as error:
        print(f"Error saving contacts: {error}")


def get_contact_by_id(contacts, contact_id):
    return next((c for c in contacts if c["id"] == contact_id), None)


def next_contact_id(contacts):
    return max((c.get("id", 0) for c in contacts), default=0) + 1


def display_contact(contact):
    print(f"\nID:      {contact['id']}")
    print(f"Name:    {contact['name']}")
    print(f"Phone:   {contact['phone']}")
    print(f"Email:   {contact['email'] or '-'}")
    print(f"Address: {contact['address'] or '-'}")


def add_contact(contacts):
    name = input("Name: ").strip()
    phone = input("Phone number: ").strip()
    if not name or not phone:
        print("Name and phone number are required.")
        return
    if not phone.replace("+", "").replace("-", "").replace(" ", "").isdigit():
        print("Phone number should contain digits (and may include + or -).")
        return

    email = input("Email (optional): ").strip()
    address = input("Address (optional): ").strip()

    if any(c["phone"] == phone for c in contacts):
        print("A contact with this phone number already exists.")
        return

    contacts.append({
        "id": next_contact_id(contacts),
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    })
    save_contacts(contacts)
    print("Contact added successfully.")


def view_contacts(contacts):
    if not contacts:
        print("\nYour contact book is empty.")
        return
    print("\n" + "=" * 66)
    print(f"{'ID':<6}{'Name':<24}{'Phone':<20}Email")
    print("-" * 66)
    for contact in contacts:
        print(
            f"{contact['id']:<6}{contact['name'][:22]:<24}"
            f"{contact['phone']:<20}{contact['email'] or '-'}"
        )
    print("=" * 66)


def search_contacts(contacts):
    query = input("Search by name or phone number: ").strip().lower()
    if not query:
        print("Search text cannot be empty.")
        return
    matches = [
        c for c in contacts
        if query in c["name"].lower() or query in c["phone"].lower()
    ]
    if not matches:
        print("No matching contacts found.")
        return
    for contact in matches:
        display_contact(contact)


def update_contact(contacts):
    try:
        contact_id = int(input("Enter contact ID to update: ").strip())
    except ValueError:
        print("Please enter a valid numeric ID.")
        return

    contact = get_contact_by_id(contacts, contact_id)
    if not contact:
        print("Contact not found.")
        return

    print("Press Enter to keep the current value.")
    name = input(f"Name [{contact['name']}]: ").strip()
    phone = input(f"Phone [{contact['phone']}]: ").strip()
    email = input(f"Email [{contact['email']}]: ").strip()
    address = input(f"Address [{contact['address']}]: ").strip()

    new_phone = phone or contact["phone"]
    if not new_phone.replace("+", "").replace("-", "").replace(" ", "").isdigit():
        print("Invalid phone number. Update cancelled.")
        return
    if any(c["phone"] == new_phone and c["id"] != contact_id for c in contacts):
        print("Another contact already uses this phone number.")
        return

    contact["name"] = name or contact["name"]
    contact["phone"] = new_phone
    contact["email"] = email or contact["email"]
    contact["address"] = address or contact["address"]
    save_contacts(contacts)
    print("Contact updated successfully.")


def delete_contact(contacts):
    try:
        contact_id = int(input("Enter contact ID to delete: ").strip())
    except ValueError:
        print("Please enter a valid numeric ID.")
        return

    contact = get_contact_by_id(contacts, contact_id)
    if not contact:
        print("Contact not found.")
        return

    confirm = input(f"Delete {contact['name']}? [y/N]: ").strip().lower()
    if confirm == "y":
        contacts.remove(contact)
        save_contacts(contacts)
        print("Contact deleted.")
    else:
        print("Delete cancelled.")


def main():
    contacts = load_contacts()
    while True:
        print("\n============= CONTACT BOOK =============")
        print("1. Add contact")
        print("2. View all contacts")
        print("3. Search contact")
        print("4. Update contact")
        print("5. Delete contact")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contacts(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "0":
            print("Contacts are saved. Goodbye!")
            break
        else:
            print("Invalid option. Please choose from the menu.")


if __name__ == "__main__":
    main()
