import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from app.main import SchoolCommerceService


def test_checkout_card_payment():
    svc = SchoolCommerceService()
    result = svc.checkout(student_id=1001, product_ids=[1, 2], payment_method="card")
    assert result["status"] == "success"
    assert result["method"] == "card"


def test_fee_payment_wallet():
    svc = SchoolCommerceService()
    result = svc.pay_fee(student_id=1001, amount=20, payment_method="wallet")
    assert result["method"] == "wallet"
    assert svc.get_fee(1001)["balance_due"] == 360.0


def test_attendance_and_grades():
    svc = SchoolCommerceService()
    attendance_payload = {
        "student_id": 1002,
        "student_name": "Arjun Iyer",
        "day": "2026-01-11",
        "status": "present",
        "note": "On time",
    }
    grade_payload = {
        "student_id": 1002,
        "student_name": "Arjun Iyer",
        "subject": "Math",
        "exam": "Midterm",
        "score": 88,
    }
    assert svc.mark_attendance(attendance_payload)["saved"] is True
    assert svc.save_grade(grade_payload)["saved"] is True
    assert len(svc.list_attendance()) == 1
    assert len(svc.list_grades(student_id=1002)) == 1
