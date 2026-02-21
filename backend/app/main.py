"""Core backend logic for school commerce application."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime
from typing import Literal

PaymentMethod = Literal["card", "wallet", "bank_transfer"]


@dataclass
class Product:
    id: int
    name: str
    category: str
    price: float
    in_stock: bool = True


@dataclass
class FeeLedger:
    student_id: int
    student_name: str
    balance_due: float


class SchoolCommerceService:
    def __init__(self) -> None:
        self.products = [
            Product(id=1, name="School Uniform Set", category="uniforms", price=45.0),
            Product(id=2, name="Math Workbook", category="books", price=12.5),
            Product(id=3, name="Annual Day Ticket", category="event_tickets", price=20.0),
        ]
        self.fee_ledgers: dict[int, FeeLedger] = {
            1001: FeeLedger(student_id=1001, student_name="Anaya Sharma", balance_due=380.0),
            1002: FeeLedger(student_id=1002, student_name="Arjun Iyer", balance_due=150.0),
        }
        self.attendance: list[dict] = []
        self.grades: list[dict] = []

    def list_products(self, category: str | None = None) -> list[dict]:
        products = [p for p in self.products if category is None or p.category == category]
        return [asdict(p) for p in products]

    def checkout(self, student_id: int, product_ids: list[int], payment_method: PaymentMethod) -> dict:
        total = round(sum(p.price for p in self.products if p.id in product_ids), 2)
        if total <= 0:
            raise ValueError("No valid products selected")
        return self._payment_result(total, payment_method, student_id)

    def get_fee(self, student_id: int) -> dict:
        ledger = self.fee_ledgers.get(student_id)
        if ledger is None:
            raise KeyError("Student ledger not found")
        return asdict(ledger)

    def pay_fee(self, student_id: int, amount: float, payment_method: PaymentMethod) -> dict:
        ledger = self.fee_ledgers.get(student_id)
        if ledger is None:
            raise KeyError("Student ledger not found")
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")
        if amount > ledger.balance_due:
            raise ValueError("Amount exceeds due balance")
        ledger.balance_due = round(ledger.balance_due - amount, 2)
        return self._payment_result(amount, payment_method, student_id)

    def mark_attendance(self, record: dict) -> dict:
        self.attendance.append(record)
        return {"saved": True, "count": len(self.attendance)}

    def list_attendance(self) -> list[dict]:
        return self.attendance

    def save_grade(self, record: dict) -> dict:
        self.grades.append(record)
        return {"saved": True, "count": len(self.grades)}

    def list_grades(self, student_id: int | None = None) -> list[dict]:
        if student_id is None:
            return self.grades
        return [item for item in self.grades if item.get("student_id") == student_id]

    @staticmethod
    def _payment_result(amount: float, method: PaymentMethod, student_id: int) -> dict:
        return {
            "payment_id": f"pay_{int(datetime.utcnow().timestamp())}",
            "status": "success",
            "student_id": student_id,
            "method": method,
            "amount": amount,
            "created_at": datetime.utcnow().isoformat(),
        }
