# Backend система аутентификации

## Структура БД

Модел| Модель | Назначение | Основные поля |
|--------|-----------|---------------|
| User | Пользователь | first_name, last_name, patronomic, email, password, is_active |
| AuthToken | Токен аутентификации | user, key |
| Role | Роль | name, desc(опционально) |
| Permission | Разрешение | code, desc(опционально) |
| RolePermissions | Связь Role → Permission | role, permission (уникально) |
| UserRole | Связь User → Role | user, role (уникально) |

## логика прав доступа 

Пользователь может иметь несколько ролей 
Роль может иметь несколь разрешений(permission)
Проверка доступа:
    - Берем роли пользователя (UserRole)
    - Берем разрешения этой роли (RolePermissions)
    - Если нужное разрешение есть(permission) - доступ разрешен
    - если нет - 403 (forbidden)
    - если не залогинен - 401 (Unauthorized)

## API 

| Endpoint | Метод | Описание | Требуется токен | Разрешение |
|----------|------|----------|----------------|------------|
| `/api/users/register` | POST | Регистрация пользователя | нет | — |
| `/api/users/login` | POST | Логин и получение токена | нет | — |
| `/api/users/logout` | POST | Выход из системы | да | — |
| `/api/users/profile` | GET | Получение профиля | да | — |
| `/api/orders` | GET | Получение списка заказов | да | `view_orders` |

**Токен передаётся в заголовке:** 

## пример запросов:


Регистрация:
    POST /api/users/register
    {
    "first_name": "Иван",
    "last_name": "Иванов",
    "patronomic": "Иванович",
    "email": "ivan@mail.com",
    "password": "qwerty",
    "password_confirm": "qwerty"
    }

Авторизация:
    {
    "email": "ivan@mail.com",
    "password": "qwerty"
    }

Ответ:
    {
    "token": "abcd1234efgh5678"
    }

Получение заказов:

GET /api/access
Authorization: Token abcd1234efgh5678

можно использовать для проверки:
fetch('http://127.0.0.1:8000/api/access/orders', {
  method: 'GET',
  headers: {
    'Authorization': 'Token "Сюда токен"'
  }
})
.then(res => res.json())
.then(data => console.log(data))

