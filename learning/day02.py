class Ticket:
    def __init__(self, title: str, priority: str = "medium"):
        self.title=title
        self.priority=priority
        self.status= "open"

    def close(self) -> None:
        self.status = "closed"

    def is_urgent(self) -> bool:
        if self.priority == "high":
            return True

    def summary(self) -> str:
        return f"[{self.status}] {self.title} (priority: {self.priority})"


t1 = Ticket("Login not working","high")
t2 = Ticket("Change my email")

print(t1.summary())

print(t2.summary())
print()
print(t1.is_urgent())

t1.close()
# t1 changed
print()
print(t1.summary())

# t2 changed

print()
print(t2.summary())

# loops
tickets = [Ticket("A"), Ticket("B"), Ticket("C")]
tickets[0].close()

closed_count = 0
for ticket in tickets:
    if ticket.status == "closed":
        closed_count += 1

print(closed_count)

# ticket with no title
#t3 = Ticket()
#print(t3.summary())

