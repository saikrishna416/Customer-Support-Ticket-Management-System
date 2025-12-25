
from ticket_manager import create_ticket, view_tickets, update_ticket_status

def menu():
    print("\nCustomer Support Ticket Management System")
    print("1. Create Ticket")
    print("2. View Tickets")
    print("3. Update Ticket Status")
    print("4. Exit")

while True:
    menu()
    choice = input("Enter choice: ")

    if choice == "1":
        create_ticket()
    elif choice == "2":
        view_tickets()
    elif choice == "3":
        update_ticket_status()
    elif choice == "4":
        print("Thank you for using the system.")
        break
    else:
        print("Invalid choice")
