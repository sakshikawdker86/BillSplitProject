from decimal import Decimal

class Ledger:
    def __init__(self):
        self.members = {}
        self.expenses = []

    def add_member(self, member):
        self.members[member.id] = member

    def add_expense(self, expense):
        if expense.paid_by.id not in self.members:
            raise ValueError("paid_by memeber ledger mein registered nahi hai")
        for m in expense.participants:
            if m.id not in self.members:
                raise ValueError(f"Participant {m.id} ledger mein registered nahi hai.")
        self.expenses.append(expense)

    def balances(self) -> dict[str, Decimal]:
        bal = {member_id: Decimal("0.00") for member_id in self.members}
        for expense in self.expenses:
            bal[expense.paid_by.id] += expense.amount
            for member_id, share in expense.shares().items():
                bal[member_id] -= share

        return bal

    def settle_up(self) -> list[tuple[str, str, Decimal]]:
        bal = self.balances()

        creditors = [[mid, amt] for mid, amt in bal.items() if amt > Decimal("0.00")]
        debtors = [[mid, -amt] for mid, amt in bal.items() if amt < Decimal("0.00")]

        settlements: list[tuple[str, str, Decimal]] = []
        i = j = 0

        while i < len(debtors) and j < len(creditors):
            debtor_id, debt = debtors[i]
            creditor_id, credit = creditors[j]

            pay = debt if debt < credit else credit
            settlements.append((debtor_id, creditor_id, pay.quantize(Decimal("0.01"))))

            debtors[i][1] -= pay
            creditors[j][1] -= pay

            if debtors[i][1] == Decimal("0.00"):
                i += 1
            if creditors[j][1] == Decimal("0.00"):
                j += 1

        return settlements