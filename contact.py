# empty dictionary

contacts = {}

while True:
    print("\n Contact Book app")
    print("1. Add contact")
    print("2. View contacts")   
    print("3. Update contact details")
    print("4. Delete contact")
    print("5. Search Contacts")
    print("6. Count contacts")
    print("7. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == '1':
        name = input("Enter contact name: ")
        if name in contacts:
            print("Contact already exists.")
        else:
            age = input("Enter contact age: ")
            email = input("Enter contact email: ")
            phone = input("Enter contact phone number: ")
            contacts[name] = {'age': int(age), 'email': email, 'phone': phone}
            print(f"Contact {name} added successfully.")
            
    elif choice == '2':
        name = input("Enter contact name to view details: ")
        if name in contacts:
          contact = contacts[name]
          print(f"Name: {name}", f"Age: {contact['age']}", f"Email: {contact['email']}", f"Phone: {contact['phone']}", sep="\n")
        else:
            print("Contact not found.")
    
    elif choice == '3': 
        name = input("Enter contact name to update contact: ")
        if name in contacts:
           age = input("Enter new age: ")
           email = input("Enter new email: ")
           phone = input("Enter new phone number: ")
           contacts[name] = {'age': int(age), 'email': email, 'phone': phone}
        else:
            print("Contact not found.")
            
    elif choice == '4':
        name = input("Enter contact name to delete contact: ")
        if name in contacts:
            del contacts[name]
            print(f"Contact {name} deleted successfully.")
        else:
            print("Contact not found.")
    
    elif choice == '5':
        search_name = input("Enter contact name to search: ")
        found = False
        for name, contact in contacts.items():
            if search_name.lower() in name.lower():
                print(f"Found = name: {name}, age: {contact['age']}, email: {contact['email']}, phone: {contact['phone']}")
                found = True
        if not found:
            print("No contacts found.")
    
    elif choice == '6':
        print(f"Total contacts: {len(contacts)}")
        
    elif choice == '7':
        print("Exiting the Contact Book app. Goodbye!")
        break
    
    else:
        print("Invalid choice. Please try again.")