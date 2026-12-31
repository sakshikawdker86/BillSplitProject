from decimal import Decimal, ROUND_HALF_UP
from abc import ABC, abstractmethod

class SplitStrategy(ABC):
    @abstractmethod
    def calculate_shares(self,amount: Decimal, participants: list) -> dict[str, Decimal]:
        """Har member_id ka hissa return kare."""


class EqualSplit(SplitStrategy):
    def calculate_shares(self, amount: Decimal, participants: list["Member"]) -> dict[str, Decimal]:
        count = Decimal(len(participants))
        each = (amount / count).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        return {m.id: each for m in participants}

class Member:
    def __init__(self, member_id:str,name:str):
        clean_id = member_id.strip()
        clean_name = name.strip()
        if not clean_id:
            raise ValueError("Member ID khali nahi ho sakti.")
        if not clean_name:
            raise ValueError("Member ka naam khali nahi ho sakta.")
        self.id = clean_id
        self.name = clean_name

class ExactSplit(SplitStrategy):
    def __init__(self, exact_amounts: dict[str, Decimal]):
        self.exact_amounts = {k: Decimal(str(v)) for k, v in exact_amounts.items()}

    def calculate_shares(self, amount: Decimal, participants: list["Member"]) -> dict[str, Decimal]:
        participant_ids = {m.id for m in participants}
        if set(self.exact_amounts.keys()) != participant_ids:
            raise ValueError("Exact split keys aur participants match karne chahiye.")

        total = sum(self.exact_amounts.values(), Decimal("0.00"))
        if total != amount:
            raise ValueError(f"Exact total ({total}) amount ({amount}) ke barabar hona chahiye.")

        return dict(self.exact_amounts)

class PercentageSplit(SplitStrategy):
    def __init__(self, percentages: dict[str, Decimal]):
        self.percentages = {k: Decimal(str(v)) for k, v in percentages.items()}

    def calculate_shares(self, amount: Decimal, participants: list["Member"]) -> dict[str, Decimal]:
        participant_ids = {m.id for m in participants}
        if set(self.percentages.keys()) != participant_ids:
            raise ValueError("Percentage keys aur participants match karne chahiye.")

        total_pct = sum(self.percentages.values(), Decimal("0.00"))
        if total_pct != Decimal("100.00"):
            raise ValueError(f"Percentages ka sum 100 hona chahiye, mila {total_pct}.")

        return {
            mid: (amount * pct / Decimal("100")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            for mid, pct in self.percentages.items()
        }
class Expense:
    def __init__(self, expense_id: str, paid_by: Member, amount, participants: list[Member],strategy: SplitStrategy, note: str = ""):
        amount_dec = Decimal(str(amount))
        if amount_dec <= 0:
            raise ValueError("Amount 0 se bada hona chahiye.")
        if not participants:
            raise ValueError("Kam se kam 1 participant hona chahiye.")

        self.expense_id = expense_id
        self.paid_by = paid_by
        self.amount = amount_dec
        self.participants = participants
        self.note = note
        self.strategy = strategy
        
    def shares(self) -> dict[str, Decimal]:
      return self.strategy.calculate_shares(self.amount, self.participants)