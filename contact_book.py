print("\n--- CONTACT BOOK ---")

contacts = []

def show_menu():
    print("\n1.Add Contact")
    print("2.View Contacts")
    print("3.Search Contact")
    print("4.Update Contact")
    print("5.Delete Contact")
    print("6.Exit")
    
def add_contact():
    name = input("\nEnter Name: ")
    phone = input("Enter phone number: ")
    email = input("Enter Email: ")
    address = input("Enter address: ")
    
    contact = {
              "name":name,
              "phone":phone,
              "email":email,
              "address":address
              }
    contacts.append(contact)
    print("\nContact added successfully!")

def view_contact():
    if not contacts:
        print("\nNo contacts yet!")
        return
    print("\nYour Contacts: ")
    for index,contact in enumerate(contacts,start = 1):
        print(f"\n{index}. {contact['name']} - {contact['phone']}")
        
def search_contact():
    view_contact()
    if not contacts:
        return
    search = input("\nEnter name or phone number: ")
    
    for contact in contacts:
        if (contact["name"].lower() == search.lower() ) or \
            (contact["phone"].lower() == search.lower() ):
            print("\nContact Found!")
            print(f"\nName: {contact['name']}")
            print(f"Phone: {contact['phone']}")
            print(f"Email: {contact['email']}")
            print(f"Address: {contact['address']}")
            return
            
    print("\nContact Not found!")

def update_contact():
    view_contact()
    if not contacts:
        return
        
    update = input("\nEnter contact name to update: ")
    
    for contact in contacts:
        if (contact['name'].lower() == update.lower()):
            contact['phone'] = input("Enter new phone number: ")
            contact['email'] = input("Enter new email: ")
            contact['address'] = input("Enter new address: ")
            print("\nContact updated successfully!")
            return
    print("\nContact not found!")
    
def delete_contact():
    view_contact()
    if not contacts:
        return
    removed = input("\nEnter Contact name to delete: ")
    for contact in contacts:
        if (contact["name"].lower() == removed.lower()):
            contacts.remove(contact)
            print(f"contact {contact['name']} is deleted successfully!")
            return
    print("\nContact not found!")
    
while True:
    show_menu()
    choice = int(input("\nChoose an option (1-6): "))
    
    if choice == 1:
        add_contact()
    elif choice == 2:
        view_contact()
    elif choice == 3:
        search_contact()
    elif choice == 4:
        update_contact()
    elif choice == 5:
        delete_contact()
    elif choice == 6:
        print("\nThank you for using contact book!")
        break
    else:
        print("\nInvalid choice")
