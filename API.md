# API Documentation

Complete REST API documentation for the Monthly Expense Tracker application.

## Base URL

```
http://localhost:5000
```

## Authentication

Most endpoints require user authentication via Flask-Login session cookies. Users must be logged in to access protected routes.

## Response Format

All API responses return JSON with the following structure:

**Success Response:**
```json
{
  "data": { ... },
  "status": "success"
}
```

**Error Response:**
```json
{
  "error": "Error message",
  "status": "error"
}
```

---

## Authentication Endpoints

### Register User

Create a new user account.

**Endpoint:** `POST /auth/register`

**Content-Type:** `application/x-www-form-urlencoded`

**Parameters:**
- `username` (required) - Unique username
- `email` (required) - Valid email address
- `password` (required) - Minimum 6 characters
- `confirm_password` (required) - Must match password
- `first_name` (optional) - User's first name
- `last_name` (optional) - User's last name
- `currency` (optional) - 3-letter currency code (default: EUR)

**Example:**
```bash
curl -X POST http://localhost:5000/auth/register \
  -d "username=johndoe" \
  -d "email=john@example.com" \
  -d "password=secret123" \
  -d "confirm_password=secret123" \
  -d "first_name=John" \
  -d "last_name=Doe"
```

### Login

Authenticate user and create session.

**Endpoint:** `POST /auth/login`

**Parameters:**
- `username` (required)
- `password` (required)
- `remember` (optional) - Boolean for "remember me"

**Example:**
```bash
curl -X POST http://localhost:5000/auth/login \
  -d "username=johndoe" \
  -d "password=secret123" \
  -c cookies.txt
```

### Logout

End user session.

**Endpoint:** `GET /auth/logout`

**Example:**
```bash
curl -X GET http://localhost:5000/auth/logout \
  -b cookies.txt
```

---

## Income Endpoints

### List Income Records

Get all income records for the authenticated user.

**Endpoint:** `GET /income/api/list`

**Query Parameters:**
- `month` (optional) - Filter by month (1-12)
- `year` (optional) - Filter by year

**Response:**
```json
[
  {
    "id": 1,
    "user_id": 1,
    "source": "Salary",
    "amount": 5000.00,
    "date": "2026-06-01",
    "description": "Monthly salary",
    "is_recurring": true,
    "created_at": "2026-06-01T10:00:00",
    "updated_at": "2026-06-01T10:00:00"
  }
]
```

**Example:**
```bash
curl -X GET "http://localhost:5000/income/api/list?month=6&year=2026" \
  -b cookies.txt
```

### Add Income

Create a new income record.

**Endpoint:** `POST /income/add`

**Parameters:**
- `source` (required) - Income source name
- `amount` (required) - Amount (positive number)
- `date` (required) - Date in YYYY-MM-DD format
- `description` (optional) - Additional details
- `is_recurring` (optional) - Checkbox for recurring income

**Example:**
```bash
curl -X POST http://localhost:5000/income/add \
  -b cookies.txt \
  -d "source=Freelance" \
  -d "amount=1500" \
  -d "date=2026-06-15" \
  -d "description=Web development project"
```

### Edit Income

Update an existing income record.

**Endpoint:** `POST /income/edit/<id>`

**Parameters:** Same as Add Income

### Delete Income

Delete an income record.

**Endpoint:** `POST /income/delete/<id>`

---

## Expense Endpoints

### List Expenses

Get all expense records for the authenticated user.

**Endpoint:** `GET /expense/api/list`

**Query Parameters:**
- `month` (optional) - Filter by month (1-12)
- `year` (optional) - Filter by year
- `category` (optional) - Filter by category ID

**Response:**
```json
[
  {
    "id": 1,
    "user_id": 1,
    "category_id": 2,
    "category_name": "Groceries",
    "amount": 250.50,
    "date": "2026-06-05",
    "description": "Weekly shopping",
    "is_recurring": false,
    "created_at": "2026-06-05T14:30:00",
    "updated_at": "2026-06-05T14:30:00"
  }
]
```

**Example:**
```bash
curl -X GET "http://localhost:5000/expense/api/list?month=6&year=2026&category=2" \
  -b cookies.txt
```

### Search Expenses

Search expenses by description.

**Endpoint:** `GET /expense/api/search`

**Query Parameters:**
- `q` (required) - Search query

**Example:**
```bash
curl -X GET "http://localhost:5000/expense/api/search?q=grocery" \
  -b cookies.txt
```

### Add Expense

Create a new expense record.

**Endpoint:** `POST /expense/add`

**Parameters:**
- `category_id` (required) - Category ID
- `amount` (required) - Amount (positive number)
- `date` (required) - Date in YYYY-MM-DD format
- `description` (optional) - Additional details
- `is_recurring` (optional) - Checkbox for recurring expense

### Edit Expense

Update an existing expense record.

**Endpoint:** `POST /expense/edit/<id>`

### Delete Expense

Delete an expense record.

**Endpoint:** `POST /expense/delete/<id>`

---

## Budget Endpoints

### List Budgets

Get all budgets for a specific month.

**Endpoint:** `GET /budget/api/list`

**Query Parameters:**
- `month` (optional) - Month (1-12), defaults to current
- `year` (optional) - Year, defaults to current

**Response:**
```json
[
  {
    "id": 1,
    "user_id": 1,
    "category_id": 2,
    "category_name": "Groceries",
    "amount": 500.00,
    "month": 6,
    "year": 2026,
    "created_at": "2026-06-01T09:00:00",
    "updated_at": "2026-06-01T09:00:00"
  }
]
```

### Add Budget

Create a new budget for a category.

**Endpoint:** `POST /budget/add`

**Parameters:**
- `category_id` (required) - Category ID
- `amount` (required) - Budget amount
- `month` (required) - Month (1-12)
- `year` (required) - Year

### Edit Budget

Update an existing budget.

**Endpoint:** `POST /budget/edit/<id>`

### Delete Budget

Delete a budget.

**Endpoint:** `POST /budget/delete/<id>`

---

## Report Endpoints

### Monthly Report

Get detailed monthly financial report.

**Endpoint:** `GET /report/api/monthly/<month>/<year>`

**Response:**
```json
{
  "total_income": 5000.00,
  "total_expenses": 3500.00,
  "balance": 1500.00,
  "savings_rate": 30.00,
  "income_by_source": [
    {
      "source": "Salary",
      "amount": 5000.00
    }
  ],
  "expenses_by_category": [
    {
      "category": "Groceries",
      "amount": 500.00,
      "count": 12,
      "percentage": 14.29
    }
  ]
}
```

**Example:**
```bash
curl -X GET http://localhost:5000/report/api/monthly/6/2026 \
  -b cookies.txt
```

### Yearly Report

Get financial data for all months in a year.

**Endpoint:** `GET /report/api/yearly/<year>`

**Response:**
```json
[
  {
    "month": 1,
    "income": 5000.00,
    "expenses": 3500.00,
    "balance": 1500.00
  },
  ...
]
```

### Export CSV

Download monthly report as CSV file.

**Endpoint:** `GET /report/export/csv`

**Query Parameters:**
- `month` (optional) - Month (1-12)
- `year` (optional) - Year

**Example:**
```bash
curl -X GET "http://localhost:5000/report/export/csv?month=6&year=2026" \
  -b cookies.txt \
  -o report.csv
```

---

## Category Endpoints

### List Categories

Get all expense categories.

**Endpoint:** `GET /api/categories`

**Response:**
```json
[
  {
    "id": 1,
    "name": "Bills",
    "description": null,
    "is_default": true,
    "created_at": "2026-06-01T00:00:00"
  }
]
```

**Example:**
```bash
curl -X GET http://localhost:5000/api/categories \
  -b cookies.txt
```

### Get Category

Get a specific category by ID.

**Endpoint:** `GET /api/categories/<id>`

### Create Category

Create a custom category.

**Endpoint:** `POST /api/categories`

**Content-Type:** `application/json`

**Body:**
```json
{
  "name": "Custom Category",
  "description": "My custom expense category"
}
```

**Example:**
```bash
curl -X POST http://localhost:5000/api/categories \
  -b cookies.txt \
  -H "Content-Type: application/json" \
  -d '{"name":"Pets","description":"Pet-related expenses"}'
```

### Update Category

Update a custom category (default categories cannot be modified).

**Endpoint:** `PUT /api/categories/<id>`

**Content-Type:** `application/json`

**Body:**
```json
{
  "name": "Updated Name",
  "description": "Updated description"
}
```

### Delete Category

Delete a custom category (default categories cannot be deleted).

**Endpoint:** `DELETE /api/categories/<id>`

---

## Dashboard Endpoints

### Monthly Summary

Get summary data for a specific month.

**Endpoint:** `GET /api/monthly-summary/<month>/<year>`

**Response:**
```json
{
  "total_income": 5000.00,
  "total_expenses": 3500.00,
  "balance": 1500.00,
  "savings_rate": 30.00
}
```

### Category Breakdown

Get expense breakdown by category.

**Endpoint:** `GET /api/category-breakdown/<month>/<year>`

**Response:**
```json
[
  {
    "category": "Groceries",
    "category_id": 2,
    "amount": 500.00
  }
]
```

### Spending Trend

Get spending trend over multiple months.

**Endpoint:** `GET /api/spending-trend/<months>`

**Parameters:**
- `months` - Number of months to include (default: 6)

**Response:**
```json
[
  {
    "month": 1,
    "year": 2026,
    "income": 5000.00,
    "expenses": 3500.00,
    "balance": 1500.00
  }
]
```

---

## Health Check

### Health Status

Check if the API is running.

**Endpoint:** `GET /api/health`

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2026-06-03"
}
```

**Example:**
```bash
curl -X GET http://localhost:5000/api/health
```

---

## Error Codes

| Code | Description |
|------|-------------|
| 200 | Success |
| 201 | Created |
| 400 | Bad Request - Invalid parameters |
| 401 | Unauthorized - Login required |
| 403 | Forbidden - Insufficient permissions |
| 404 | Not Found - Resource doesn't exist |
| 500 | Internal Server Error |

---

## Rate Limiting

Currently, there are no rate limits implemented. For production use, consider implementing rate limiting to prevent abuse.

## CORS

CORS is enabled for all origins in development. Configure appropriately for production.

## Currency Support

The application supports 20 international currencies. Users can select their preferred currency during registration or change it in their profile settings.

**Supported Currencies:**
- USD, EUR, GBP, JPY, CAD, AUD, CHF, CNY, INR, NGN
- ZAR, BRL, MXN, KRW, SEK, NOK, DKK, PLN, TRY, RUB

**Default Currency:** EUR (Euro)

All monetary amounts in API responses will be displayed as numbers without currency symbols. The currency symbol is applied on the frontend based on the user's preference.

### User Profile Endpoints

**Get User Profile:**
```
GET /auth/profile
```

**Update User Profile:**
```
POST /auth/profile
Content-Type: application/x-www-form-urlencoded

first_name=John&last_name=Doe&currency=NGN&new_password=newpass123&confirm_password=newpass123
```

**Response:** Redirects to profile page with success/error message

**Delete User Account:**
```
POST /auth/delete-account
Content-Type: application/x-www-form-urlencoded

password=current_password
```

**Response:**
- Success: Logs out user and redirects to registration page
- Error: Redirects to profile with error message

**Important:** Account deletion is permanent and irreversible. It will delete:
- User profile and account information
- All income records
- All expense records
- All budget settings
- All financial data

**Example:**
```bash
curl -X POST http://localhost:5000/auth/delete-account \
  -b cookies.txt \
  -d "password=mypassword123"
```

## Notes

- All dates should be in ISO 8601 format (YYYY-MM-DD)
- All monetary amounts are numeric values (currency formatting applied on frontend)
- Session cookies are used for authentication
- CSRF protection should be enabled in production
- Currency preference is stored per user and applies to all their transactions

---

For more information, see the [README.md](README.md) file.