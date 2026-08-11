import os

FILE_NAME = "contacts.txt"

def load_contacts():
    contacts = []
    if not os.path.exists(FILE_NAME):
        return contacts
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            parts = line.split("|")
            if len(parts) == 3:
                contacts.append({"name": parts[0], "phone": parts[1], "email": parts[2]})
    return contacts

def save_contact(contact):
    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(f"{contact['name']}|{contact['phone']}|{contact['email']}\n")

def add_contact():
    name = input("Name: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()
    if not name or not phone or not email:
        print("All fields are required.")
        return
    contacts = load_contacts()
    if any(c["phone"] == phone for c in contacts):
        print("A contact with this phone number already exists.")
        return
    save_contact({"name": name, "phone": phone, "email": email})
    print("Contact added successfully.")

def view_contacts():
    contacts = load_contacts()
    if not contacts:
        print("No contacts found.")
        return
    print("\n--- Contact Book ---")
    for i, c in enumerate(contacts, 1):
        print(f"{i}. {c['name']} | {c['phone']} | {c['email']}")

def search_contacts():
    query = input("Search by name, phone, or email: ").strip().lower()
    contacts = load_contacts()
    matches = [c for c in contacts if query in c["name"].lower()
               or query in c["phone"].lower() or query in c["email"].lower()]
    if not matches:
        print("No matching contacts found.")
        return
    for c in matches:
        print(f"{c['name']} | {c['phone']} | {c['email']}")

def main():
    while True:
        print("\n=== Contact Book ===")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contacts")
        print("4. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contacts()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
