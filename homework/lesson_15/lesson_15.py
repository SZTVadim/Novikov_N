# Задание 1
def find_log_entries(log_type):
    with open("../../data_test/application.log", "r") as file:
        for line in file:
            if log_type in line:
                print(line)


find_log_entries("ERROR")


# Задание 2
def service_tickets(total):
    for number in range(1, total + 1):
        yield f"Талон №{number}"


tickets = service_tickets(3)
print(next(tickets))
for ticket in tickets:
    print(ticket)
