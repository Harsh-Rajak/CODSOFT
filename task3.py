contact = []

def add_contect():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")
    address = input("Enter address: ")

    contect = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address

    }

    contect.append(contect)
    print("Contect added succesfull!\n")

def view_contacts():
    if not contect:
        print("no contect found. \n")
        return

    print("\n contect list:")
    for i, contect in enumerate(contect, start=1):
        print(f"{i}. {contect['name']} - {contect}'phone'}}")
    print()

def search_contect():
    keywords = input("search by name or phone: "). lower()
    found = False 

    for contect in contect:
        if keywords in contect["name"].lower() or keywords in contect["phone"]:
            print("\n contect found;")
            print(f"Name  : {contect['name']}")
            print(f"Phone : {contect['phone']}")
            print(f"Email : {contect['email']}")
            print(f"Address : {contect['address']}")
            found = True

    if not found:
        print("No matching contacts found.")


def update_contect():
    keywords = input("search by name or phone to update: ").lower()
    found = False

    for contect in contect:
        if keywords in contect["name"].lower() or keywords in contect["phone"]:
            print("contect found. Enter new details (leave blank to keep current value):")
            name = input(f"Name ({contect['name']}): ") or contect['name']
            phone = input(f"Phone ({contect['phone']}): ") or contect['phone']
            email = input(f"Email ({contect['email']}): ") or contect['email']
            address = input(f"Address ({contect['address']}): ") or contect['address']

            contect.update({
                "name": name,
                "phone": phone,
                "email": email,
                "address": address
            })
            print("Contact updated successfully.\n")
            found = True

    if not found:
        print("No matching contacts found.")


def main_menu():
    while True:
        print("Contact Management System")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            add_contect()
        elif choice == '2':
            view_contacts()
        elif choice == '3':
            search_contect()
        elif choice == '4':
            update_contect()
        elif choice == '5':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.\n")