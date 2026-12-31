from models import Member, Expense, EqualSplit
from ledger import Ledger

ledger = Ledger()

sakshi = Member("m1", "Sakshi")
riya = Member("m2", "Riya")
aman = Member("m3", "Aman")

for m in (sakshi, riya, aman):
    ledger.add_member(m)

# Pizza expense: Sakshi ne 1000 diya
pizza = Expense("e1", paid_by=sakshi, amount=1000, participants=[sakshi, riya, aman],strategy=EqualSplit(), note="Pizza")
ledger.add_expense(pizza)

print("Balances:")
for mid, amt in ledger.balances().items():
    print(f"  {ledger.members[mid].name}: {amt}")

print("\nSettle up:")
for debtor_id, creditor_id, amt in ledger.settle_up():
    print(f"  {ledger.members[debtor_id].name} -> {ledger.members[creditor_id].name}: ₹{amt}")