#Contact book(phone book)
contacts = {}
def add_contact():
    name = input("Enter contact name: ").strip()
    phone = input("Enter phone number: ").strip()
    contacts[name] = phone
    print("Contact Added Successfully!")
def view_contact():
    if not contacts:
        print("No contact found! ")
    else:
        print("-----Contact List-----")
        for name , phone in contacts.items():
            print(f"{name}:{phone}")
def search_contact():
    name = input("Enter name to search: ").strip()
    if name in contacts:
        print(f"{name}:{contacts[name]}")
    else:
        print("Contact not Found!")
def delete_contact():
    name = input("Enter name to delete: ").strip()
    if name in contacts:
        del contacts[name]
        print("Contacts Deleted Successfully!")
    else:
        print("Contact not found!")
#Main programm

while True:
    print("\n-----Contact Book Menu-----")
    print("1. Add Contacts")
    print("2. View Contacts")
    print("3. Search Contacts")
    print("4. Delete Contacts")
    print("5. Exit")
    choice = input("Enter your choice(1-5)")
    if choice == "1":
        add_contact()
    elif choice =="2":
        view_contact()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print("Good bye! ")
        break
    else:
        print("Invalid choice! pleasecenter(1-5): ")
