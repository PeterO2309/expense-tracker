# Monthly Expense Tracker

A comprehensive web-based expense tracking application built with Python Flask, SQLAlchemy ORM, and Bootstrap. Track your monthly income, expenses, budgets, and visualize your financial data with interactive charts.

## Features

### Core Functionality
- ✅ **User Authentication** - Secure registration, login, and session management
- 💰 **Income Tracking** - Record and manage multiple income sources
- 💳 **Expense Management** - Track expenses across multiple categories
- 📊 **Budget Planning** - Set monthly budgets for each category with progress tracking
- 📈 **Data Visualization** - Interactive charts showing spending patterns and trends
- 📑 **Monthly Reports** - Detailed breakdown of income and expenses
- 📥 **CSV Export** - Export your financial data for backup or analysis
- 🔍 **Search & Filter** - Find transactions by date, category, or description
- 💱 **Multi-Currency Support** - Choose from 20 international currencies
- 👤 **Profile Management** - Update personal information, change password, and manage currency preferences
- 🗑️ **Account Deletion** - Permanently delete your account and all associated data

### Categories
Pre-configured expense categories include:
- Bills
- Utilities
- Mortgage/Rent
- Groceries
- Transportation
- Healthcare
- Insurance
- Savings
- Entertainment
- Dining Out
- Shopping
- Education
- Personal Care
- Debt Payment
- Other

### Supported Currencies
The application supports 20 international currencies:
- 🇺🇸 USD (US Dollar) - $
- 🇪🇺 EUR (Euro) - €
- 🇬🇧 GBP (British Pound) - £
- 🇯🇵 JPY (Japanese Yen) - ¥
- 🇨🇦 CAD (Canadian Dollar) - C$
- 🇦🇺 AUD (Australian Dollar) - A$
- 🇨🇭 CHF (Swiss Franc) - CHF
- 🇨🇳 CNY (Chinese Yuan) - ¥
- 🇮🇳 INR (Indian Rupee) - ₹
- 🇳🇬 NGN (Nigerian Naira) - ₦
- 🇿🇦 ZAR (South African Rand) - R
- 🇧🇷 BRL (Brazilian Real) - R$
- 🇲🇽 MXN (Mexican Peso) - $
- 🇰🇷 KRW (South Korean Won) - ₩
- 🇸🇪 SEK (Swedish Krona) - kr
- 🇳🇴 NOK (Norwegian Krone) - kr
- 🇩🇰 DKK (Danish Krone) - kr
- 🇵🇱 PLN (Polish Zloty) - zł
- 🇹🇷 TRY (Turkish Lira) - ₺
- 🇷🇺 RUB (Russian Ruble) - ₽

**Default Currency:** EUR (Euro)

You can change your preferred currency in your user profile settings. All amounts throughout the application will be displayed in your selected currency.

## Technology Stack

### Backend
- **Python 3.8+**
- **Flask 3.0** - Web framework
- **SQLAlchemy** - ORM for database operations (no SQL writing required!)
- **Flask-Login** - User session management
- **Flask-CORS** - Cross-origin resource sharing
- **SQLite** - Lightweight database (no setup required)

### Frontend
- **Bootstrap 5.3** - Responsive UI framework
- **Chart.js 4.4** - Interactive data visualizations
- **Bootstrap Icons** - Icon library
- **Vanilla JavaScript** - Client-side functionality

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git (optional)

### Step 1: Clone or Download the Project

```bash
# Using Git
git clone <repository-url>
cd expense-tracker

# Or download and extract the ZIP file
```

### Step 2: Create Virtual Environment

**Windows:**
```powershell
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root:

```bash
# Copy the example file
cp .env.example .env
```

Edit `.env` and set your configuration:

```env
FLASK_ENV=development
SECRET_KEY=your-secret-key-here-change-in-production
PORT=5000
DATABASE_URL=sqlite:///expense_tracker.db
```

### Step 5: Run the Application

```bash
python run.py
```

The application will be available at: `http://localhost:5000`

## Usage Guide

### First Time Setup

1. **Register an Account**
   - Navigate to `http://localhost:5000/auth/register`
   - Fill in your details (username, email, password)
   - Click "Register"

2. **Login**
   - Go to `http://localhost:5000/auth/login`
   - Enter your credentials
   - Click "Login"

### Adding Income

1. Navigate to **Income** from the menu
2. Click **"Add Income"**
3. Fill in:
   - Source (e.g., Salary, Freelance)
   - Amount
   - Date
   - Description (optional)
   - Mark as recurring if applicable
4. Click **"Add"**

### Adding Expenses

1. Navigate to **Expenses** from the menu
2. Click **"Add Expense"**
3. Fill in:
   - Category (select from dropdown)
   - Amount
   - Date
   - Description (optional)
   - Mark as recurring if applicable
4. Click **"Add"**

### Setting Budgets

1. Navigate to **Budgets** from the menu
2. Click **"Add Budget"**
3. Select:
   - Category
   - Amount limit
   - Month and Year
4. Click **"Add"**

The dashboard will show your budget progress with color-coded indicators:
- 🟢 Green: Under 80% of budget
- 🟡 Yellow: 80-100% of budget
- 🔴 Red: Over budget

### Viewing Reports

1. Navigate to **Reports** from the menu
2. Select month and year
3. View detailed breakdown by category
4. Click **"Export to CSV"** to download the report

### Dashboard Overview

The dashboard displays:
- **Summary Cards**: Total income, expenses, balance, and savings rate
- **Pie Chart**: Expense distribution by category
- **Line Chart**: 6-month spending trend
- **Budget Status**: Progress bars for each budget
- **Recent Transactions**: Latest income and expense entries

### Profile Management

Access your profile settings to:
- Update personal information (name, email)
- Change your password
- Select preferred currency from 20 supported options
- View account creation and last update dates
- **Delete your account** (with password confirmation)

**Account Deletion:**
- Permanently removes your user profile
- Deletes all income records
- Deletes all expense records
- Deletes all budget settings
- Removes all financial data
- **This action cannot be undone!**

## API Documentation

### Authentication Endpoints

#### Register User
```
POST /auth/register
Content-Type: application/x-www-form-urlencoded

username=johndoe&email=john@example.com&password=secret123&confirm_password=secret123
```

#### Login
```
POST /auth/login
Content-Type: application/x-www-form-urlencoded

username=johndoe&password=secret123
```

#### Logout
```
GET /auth/logout
```

### Income Endpoints

#### List Income
```
GET /income/api/list?month=6&year=2026
```

#### Add Income
```
POST /income/add
Content-Type: application/x-www-form-urlencoded

source=Salary&amount=5000&date=2026-06-01&description=Monthly salary
```

### Expense Endpoints

#### List Expenses
```
GET /expense/api/list?month=6&year=2026&category=1
```

#### Search Expenses
```
GET /expense/api/search?q=grocery
```

### Budget Endpoints

#### List Budgets
```
GET /budget/api/list?month=6&year=2026
```

### Report Endpoints

#### Monthly Report
```
GET /report/api/monthly/6/2026
```

#### Export CSV
```
GET /report/export/csv?month=6&year=2026
```

### Category Endpoints

#### List Categories
```
GET /api/categories
```

#### Create Category
```
POST /api/categories
Content-Type: application/json

{
  "name": "Custom Category",
  "description": "My custom category"
}
```

## Database Schema

The application uses SQLAlchemy ORM with the following models:

### User
- id (Primary Key)
- username (Unique)
- email (Unique)
- password_hash
- first_name, last_name
- currency (3-letter currency code, default: EUR)
- created_at, updated_at
- is_active

### Income
- id (Primary Key)
- user_id (Foreign Key)
- source
- amount
- date
- description
- is_recurring
- created_at, updated_at

### Expense
- id (Primary Key)
- user_id (Foreign Key)
- category_id (Foreign Key)
- amount
- date
- description
- is_recurring
- created_at, updated_at

### Category
- id (Primary Key)
- name (Unique)
- description
- is_default
- created_at

### Budget
- id (Primary Key)
- user_id (Foreign Key)
- category_id (Foreign Key)
- amount
- month, year
- created_at, updated_at

## Project Structure

```
expense-tracker/
├── app/
│   ├── __init__.py           # Application factory
│   ├── models/               # Database models
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── income.py
│   │   ├── expense.py
│   │   ├── category.py
│   │   └── budget.py
│   ├── routes/               # Route handlers
│   │   ├── __init__.py
│   │   ├── auth.py          # Authentication routes
│   │   ├── dashboard.py     # Dashboard routes
│   │   ├── income.py        # Income routes
│   │   ├── expense.py       # Expense routes
│   │   ├── budget.py        # Budget routes
│   │   ├── report.py        # Report routes
│   │   └── api.py           # API routes
│   ├── utils/               # Utility functions
│   │   ├── __init__.py
│   │   └── currency.py      # Currency formatting
│   ├── static/              # Static files
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   │       └── main.js
│   └── templates/           # HTML templates
│       ├── base.html
│       ├── macros/
│       │   └── currency.html # Currency display macros
│       ├── auth/
│       ├── dashboard/
│       ├── income/
│       ├── expense/
│       ├── budget/
│       └── report/
├── config.py                # Configuration
├── run.py                   # Application entry point
├── requirements.txt         # Python dependencies
├── .env.example            # Environment variables template
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## Development

### Running in Development Mode

```bash
# Activate virtual environment
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Set environment
export FLASK_ENV=development  # or $env:FLASK_ENV="development" on Windows

# Run application
python run.py
```

### Database Management

The database is automatically created when you first run the application. To reset the database:

```bash
# Delete the database file
rm expense_tracker.db  # or del expense_tracker.db on Windows

# Run the application again to recreate
python run.py
```

## Troubleshooting

### Import Errors
If you see import errors, ensure:
1. Virtual environment is activated
2. All dependencies are installed: `pip install -r requirements.txt`
3. You're in the correct directory

### Database Errors
If you encounter database errors:
1. Delete the `expense_tracker.db` file
2. Restart the application to recreate the database

### Port Already in Use
If port 5000 is already in use:
1. Change the PORT in `.env` file
2. Or stop the process using port 5000

## Security Notes

⚠️ **Important for Production:**

1. Change the `SECRET_KEY` in `.env` to a strong random value
2. Set `FLASK_ENV=production`
3. Use HTTPS in production
4. Consider using PostgreSQL instead of SQLite for production
5. Implement rate limiting for API endpoints
6. Add CSRF protection for forms
7. Regular backups of the database

## Deployment

Ready to deploy your expense tracker to the cloud? See the comprehensive [DEPLOYMENT.md](DEPLOYMENT.md) guide for:

- **AWS Elastic Beanstalk** - Easiest deployment option (recommended)
- **AWS EC2** - Full control over your server
- **AWS Lambda** - Serverless deployment for cost efficiency
- Database setup with Amazon RDS
- SSL/HTTPS configuration
- Security best practices
- Monitoring and maintenance

**Quick Deploy to AWS Elastic Beanstalk:**
```bash
# Install EB CLI
pip install awsebcli

# Initialize and deploy
eb init -p python-3.11 expense-tracker
eb create expense-tracker-env
eb open
```

See [DEPLOYMENT.md](DEPLOYMENT.md) for complete instructions.

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## License

This project is open source and available for personal and educational use.

## Support

For questions or issues, please create an issue in the repository.

## Acknowledgments

- Built with Flask and SQLAlchemy
- UI powered by Bootstrap 5
- Charts powered by Chart.js
- Icons by Bootstrap Icons

---

**Happy Expense Tracking! 💰📊**