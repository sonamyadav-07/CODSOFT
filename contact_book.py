"""
Contact Book Manager
----------------------
A console-based contact book that lets you add, view, search,
update, and delete contacts. 
Author: <sonam>
"""

import json
import os

DATA_FILE = "contacts_data.json"


class Contact:
    """Represents a single contact's details."""

    def __init__(self, name, phone, email="", address=""):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address

    def to_dict(self):
        return {
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "address": self.address,
        }

    @staticmethod
    def from_dict(data):
        return Contact(data["name"], data["phone"], data.get("email", ""), data.get("address", ""))


class ContactBook:
    """Handles all contact operations and persistent storage."""

    def __init__(self):
        self.contacts = []
        self.load_contacts()

    def load_contacts(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r") as f:
                    raw_data = json.load(f)
                    self.contacts = [Contact.from_dict(c) for c in raw_data]
            except (json.JSONDecodeError, FileNotFoundError):
                self.contacts = []
        else:
            self.contacts = []

    def save_contacts(self):
        with open(DATA_FILE, "w") as f:
            json.dump([c.to_dict() for c in self.contacts], f, indent=4)

    def add_contact(self, name, phone, email, address):
        # Prevent duplicate phone numbers
        if any(c.phone == phone for c in self.contacts):
            print("\n⚠ A contact with this phone number already exists.\n")
            return
        new_contact = Contact(name, phone, email, address)
        self.contacts.append(new_contact)
        self.save_contacts()
        print(f"\n✅ Contact '{name}' added successfully!\n")

    def view_contacts(self):
        if not self.contacts:
            print("\n📭 No contacts saved yet.\n")
            return

        print("\n" + "=" * 65)
        print(f"{'No.':<5}{'Name':<20}{'Phone':<15}{'Email'}")
        print("=" * 65)
        for index, c in enumerate(self.contacts, start=1):
            print(f"{index:<5}{c.name:<20}{c.phone:<15}{c.email}")
        print("=" * 65 + "\n")

    def search_contact(self, keyword):
        keyword = keyword.lower()
        results = [
            c for c in self.contacts
            if keyword in c.name.lower() or keyword in c.phone
        ]

        if not results:
            print("\n❌ No matching contact found.\n")
            return

        print(f"\n🔍 Found {len(results)} matching contact(s):")
        print("-" * 65)
        for c in results:
            print(f"Name    : {c.name}")
            print(f"Phone   : {c.phone}")
            print(f"Email   : {c.email}")
            print(f"Address : {c.address}")
            print("-" * 65)
        print()

    def update_contact(self, index, name, phone, email, address):
        if 1 <= index <= len(self.contacts):
            contact = self.contacts[index - 1]
            contact.name = name or contact.name
            contact.phone = phone or contact.phone
            contact.email = email or contact.email
            contact.address = address or contact.address
            self.save_contacts()
            print(f"\n✏ Contact updated successfully!\n")
        else:
            print("\n⚠ Invalid contact number.please try again.\n")

    def delete_contact(self, index):
        if 1 <= index <= len(self.contacts):
            removed = self.contacts.pop(index - 1)
            self.save_contacts()
            print(f"\n🗑 Contact '{removed.name}' deleted.\n")
        else:
            print("\n⚠ Invalid contact number. pleASE TRY again .\n")


def show_menu():
    print("""
========== CONTACT BOOK ==========
1. Add New Contact
2. View All Contacts
3. Search Contact (by name or phone)
4. Update Contact
5. Delete Contact
6. Exit
===================================
""")


def main():
    book = ContactBook()

    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            name = input("Enter name: ").strip()
            phone = input("Enter phone number: ").strip()
            email = input("Enter email (optional): ").strip()
            address = input("Enter address (optional): ").strip()
            if name and phone:
                book.add_contact(name, phone, email, address)
            else:
                print("\n⚠ Name and phone number are required.\n")

        elif choice == "2":
            book.view_contacts()

        elif choice == "3":
            keyword = input("Enter name or phone number to search: ").strip()
            book.search_contact(keyword)

        elif choice == "4":
            book.view_contacts()
            try:
                idx = int(input("Enter contact number to update: "))
                print("Leave a field blank to keep it unchanged.")
                name = input("New name: ").strip()
                phone = input("New phone: ").strip()
                email = input("New email: ").strip()
                address = input("New address: ").strip()
                book.update_contact(idx, name, phone, email, address)
            except ValueError:
                print("\n⚠ Please enter a valid number.\n")

        elif choice == "5":
            book.view_contacts()
            try:
                idx = int(input("Enter contact number to delete: "))
                book.delete_contact(idx)
            except ValueError:
                print("\n⚠ Please enter a valid number.\n")

        elif choice == "6":
            print("\n👋 Exiting Contact Book. Goodbye!\n")
            break

        else:
            print("\n⚠ Invalid choice, please select between 1-6.\n")


if __name__ == "__main__":
    main()