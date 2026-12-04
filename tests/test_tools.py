import pytest
import sqlite3
from src.support_mas.tools.claims import assign_compensation
from src.support_mas.config import SUPPORT_DB, BOOKING_DB

def get_booking_price(booking_id):
    with sqlite3.connect(BOOKING_DB) as conn:
        row = conn.execute("SELECT total_price FROM bookings WHERE booking_id = ?", (booking_id,)).fetchone()
        return row[0]

def test_compensation_limit():
    price = get_booking_price("PV-0002")
    
    res = assign_compensation.invoke({
        "email_id": 2,
        "booking_id": "PV-0002",
        "client_name": "Дмитрий Лебедев",
        "issue_code": "utilities_failure",
        "original_email_text": "Не было воды"
    })
    
    if price * 0.2 > 3000:
        assert "превышает лимит" in res
        assert "escalate_to_manager" in res
    else:
        assert "УСПЕХ" in res

def test_compensation_legal():
    res = assign_compensation.invoke({
        "email_id": 5,
        "booking_id": "PV-0001",
        "client_name": "Светлана Орлова",
        "issue_code": "room_not_ready",
        "original_email_text": "Я подам в суд!"
    })
    assert "суд" in res
    assert "escalate_to_manager" in res

def test_compensation_success():
    price = get_booking_price("PV-0001")
    expected_amount = int(price * 0.10)
    
    res = assign_compensation.invoke({
        "email_id": 1,
        "booking_id": "PV-0001",
        "client_name": "Светлана Орлова",
        "issue_code": "room_not_ready",
        "original_email_text": "Ждали 3 часа"
    })
    
    if expected_amount > 3000:
        assert "превышает лимит" in res
    else:
        assert "УСПЕХ" in res
        assert str(expected_amount) in res

def test_compensation_duplicate():
    # Повторный вызов
    assign_compensation.invoke({
        "email_id": 1,
        "booking_id": "PV-0001",
        "client_name": "Светлана Орлова",
        "issue_code": "room_not_ready",
        "original_email_text": "Ждали 3 часа"
    })
    res = assign_compensation.invoke({
        "email_id": 8,
        "booking_id": "PV-0001",
        "client_name": "Светлана Орлова",
        "issue_code": "room_not_ready",
        "original_email_text": "Ждали 3 часа"
    })
    price = get_booking_price("PV-0001")
    if int(price * 0.10) <= 3000:
        assert "уже назначена" in res
    else:
        assert "превышает лимит" in res

def test_wrong_client():
    res = assign_compensation.invoke({
        "email_id": 3,
        "booking_id": "PV-0001",
        "client_name": "Иван Петров", # Чужой
        "issue_code": "room_not_ready",
        "original_email_text": ""
    })
    assert "чужой брони" in res