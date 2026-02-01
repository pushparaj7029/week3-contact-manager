# Contact Management System
# Week 3 Project - Functions & Dictionaries

import json
import re
from datetime import datetime
import csv
import os

DATA_FILE = "contacts_data.json"


def validate_phone(phone):
    digits = re.sub(r'\D', '', phone)
    if 10 <= len(digits) <= 15:
        return True, digits
    return False, None


def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def load_contacts():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return {}


def save_contacts(contacts):
    with open(DATA_FILE, "w") as file:
        json.dump(contacts, file, indent=4)


def add_contact(contacts):
    print("\n--- ADD NEW CONTACT ---")

    name = input("Enter contact name: ").strip()
    if not name:
        print("Name cannot be empty!")
        return

    if name in contacts:
        print("Contact already exists!")
        return

    phone = input("Enter phone number: ")
    valid, phone = validate_phone(phone)
    if not valid:
        print("Invalid phone number!")
        return

    email = input("Enter email (optional): ").strip()
    if email and not validate_email(email):
        print("Invalid email format!")
        return

    address = input("Enter address (optional): ").strip()
    group = input("Enter group (Friends/Work/Family): ").strip() or "Other"

    contacts[name] = {
        "phone": phone,
        "email": email if email else None,
        "address": address if address else None,
        "group": group,
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat()
    }

    save_contacts(contacts)
    print("✅ Contact added successfully!")


def search_contacts(contacts):
    term = input("Enter name to search: ").lower()
    results = {n: i for n, i in contacts.items() if term in n.lower()}

    if not results:
        print("No contacts found.")
        return

    for name, info in results.items():
        print(f"\n{name}")
        print(f"📞 {info['phone']}")
        if info['email']:
            print(f"📧 {info['email']}")
        if info['address']:
            print(f"📍 {info['address']}")
        print(f"👥 {info['group']}")


def update_contact(contacts):
    name = input("Enter contact name to update: ").strip()
    if name not in contacts:
        print("Contact not found!")
        return

    phone = input("New phone (Enter to skip): ").strip()
    if phone:
        valid, phone = validate_phone(phone)
        if valid:
            contacts[name]["phone"] = phone

    email = input("New email (Enter to skip): ").strip()
    if email and validate_email(email):
        contacts[name]["email"] = email

    address = input("New address (Enter to skip): ").strip()
    if address:
        contacts[name]["address"] = address

    group = input("New group (Enter to skip): ").strip()
    if group:
        contacts[name]["group"] = group

    contacts[name]["updated_at"] = datetime.now().isoformat()
    save_contacts(contacts)
    print("✅ Contact updated!")


def delete_contact(contacts):
    name = input("Enter contact name to delete: ").strip()
    if name in contacts:
        confirm = input("Are you sure? (y/n): ").lower()
        if confirm == "y":
            del contacts[name]
            save_contacts(contacts)
            print("✅ Contact deleted")


def export_to_csv(contacts):
    with open("contacts.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Phone", "Email", "Address", "Group"])
        for name, info in contacts.items():
            writer.writerow([name, info["phone"], info["email"], info["address"], info["group"]])
    print("📄 Exported to contacts.csv")


def menu():
    print("\n--- CONTACT MANAGER ---")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Export to CSV")
    print("0. Exit")


def main():
    contacts = load_contacts()

    while True:
        menu()
        choice = input("Choose option: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            search_contacts(contacts)
        elif choice == "3":
            update_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            export_to_csv(contacts)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
