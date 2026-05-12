class CourierError:
    DUPLICATE_LOGIN = "Этот логин уже используется. Попробуйте другой."
    MISSING_FIELDS = "Недостаточно данных для создания учетной записи"
    ACCOUNT_NOT_FOUND = "Учетная запись не найдена"

class OrderData:
    DEFAULT_ORDER = {
        "firstName": "Arcadiy",
        "lastName": "Parovoz",
        "address": "konoha, 142",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2026-05-12",
        "comment": "Saske, come back to Konoha"
    }