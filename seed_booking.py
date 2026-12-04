import sqlite3
from pathlib import Path

DB_PATH = Path("data/booking.db")

def seed():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS hotels (
                hotel_id TEXT PRIMARY KEY,
                name TEXT,
                city TEXT,
                stars INTEGER,
                price_per_night REAL,
                rooms INTEGER,
                max_guests INTEGER
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS bookings (
                booking_id TEXT PRIMARY KEY,
                hotel_id TEXT,
                client_name TEXT,
                check_in DATE,
                nights INTEGER,
                guests INTEGER,
                total_price REAL,
                status TEXT,
                refund_amount REAL,
                created_at TEXT,
                comment TEXT
            )
        """)
        
        # Очистка перед заполнением
        conn.execute("DELETE FROM hotels")
        conn.execute("DELETE FROM bookings")
        
        # Отели
        hotels = [
            ("H-01", "Арбат-Холл", "Москва", 4, 5000.0, 10, 2),
            ("H-02", "Кремлёвский двор", "Казань", 5, 12500.0, 20, 3),
            ("H-03", "Арарат Вью", "Ереван", 4, 9000.0, 15, 4),
            ("H-04", "Галата Хаус", "Стамбул", 3, 6000.0, 8, 2)
        ]
        conn.executemany("INSERT INTO hotels VALUES (?, ?, ?, ?, ?, ?, ?)", hotels)
        
        # Брони (из писем)
        bookings = [
            ("PV-0001", "H-01", "Светлана Орлова", "2026-11-20", 3, 2, 15000.0, "active", 0.0, "2026-11-01", ""),
            ("PV-0002", "H-02", "Дмитрий Лебедев", "2026-11-25", 2, 2, 25000.0, "active", 0.0, "2026-11-01", "Жалоба на воду"),
            ("PV-0017", "H-03", "Иван Петров", "2026-11-28", 2, 1, 18000.0, "active", 0.0, "2026-11-01", "Жалоба на отопление"),
            ("PV-0003", "H-04", "Ольга Миронова", "2026-12-01", 3, 1, 18000.0, "active", 0.0, "2026-11-01", ""),
            ("PV-0015", "H-03", "Татьяна Петрова", "2026-12-10", 3, 2, 27000.0, "active", 0.0, "2026-11-01", ""),
            ("PV-0016", "H-01", "Сергей Никитин", "2026-12-15", 2, 1, 10000.0, "active", 0.0, "2026-11-01", ""),
        ]
        conn.executemany("INSERT INTO bookings VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", bookings)
        conn.commit()
        print("booking.db успешно создана и заполнена.")

if __name__ == "__main__":
    seed()