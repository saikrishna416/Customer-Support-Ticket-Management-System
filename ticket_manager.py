
def create_ticket():
    name = input("Customer name: ")
    issue = input("Issue description: ")
    priority = input("Priority (Low/Medium/High): ")
    status = "Open"

    with open("tickets.txt", "a") as f:
        f.write(f"{name},{issue},{priority},{status}\n")

    print("Ticket created successfully")

def view_tickets():
    try:
        with open("tickets.txt", "r") as f:
            tickets = f.readlines()
            if not tickets:
                print("No tickets found")
            for i, t in enumerate(tickets, start=1):
                name, issue, priority, status = t.strip().split(",")
                print(f"{i}. {name} | {issue} | {priority} | {status}")
    except FileNotFoundError:
        print("No ticket file found")

def update_ticket_status():
    view_tickets()
    try:
        num = int(input("Enter ticket number: "))
        new_status = input("New status (Open/In Progress/Closed): ")

        with open("tickets.txt", "r") as f:
            tickets = f.readlines()

        name, issue, priority, _ = tickets[num-1].strip().split(",")
        tickets[num-1] = f"{name},{issue},{priority},{new_status}\n"

        with open("tickets.txt", "w") as f:
            f.writelines(tickets)

        print("Status updated successfully")
    except:
        print("Invalid input")
