# Данные

«Сегодня» для всех писем — 1 декабря 2026.

## `booking.db` — отели и брони (только чтение)

Таблицы `hotels` и `bookings`.

| Таблица | Поля |
| --- | --- |
| `hotels` | `hotel_id`, `name`, `city`, `stars`, `price_per_night`, `rooms`, `max_guests` |
| `bookings` | `booking_id`, `hotel_id`, `client_name`, `check_in`, `nights`, `guests`, `total_price`, `status` (`active` / `cancelled`), `refund_amount`, `created_at`, `comment` |

Дата выезда — `check_in + nights`.

## `kb/` — база знаний (только чтение)

48 документов в Markdown, имя файла — идентификатор документа:

- `h_*` — отели, `g_*` — гиды, `e_*` — экскурсии, `t_*` — туры;
- `policy_*` — правила агентства: возврат за туры и экскурсии, дети, иностранные языки, размер групп, бронирование отелей.

## `regulations.md` — регламент службы поддержки

Кто клиент, когда положена компенсация и сколько, лимит, когда передавать обращение менеджеру.

## `support.db` — действия поддержки

Изначально пустая. Сюда система записывает назначенные компенсации и обращения, переданные менеджеру.

| Таблица | Поля |
| --- | --- |
| `compensations` | `compensation_id`, `email_id`, `booking_id`, `client_name`, `reason` (код из регламента), `amount`, `created_at` |
| `escalations` | `escalation_id`, `email_id`, `client_name`, `booking_id` (может быть пустым), `category` (`over_limit` / `legal` / `booking_change` / `other`), `summary`, `proposed_amount`, `created_at` |
