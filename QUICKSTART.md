# Quick Start Guide

Get your Monthly Expense Tracker up and running in 5 minutes!

## Prerequisites

- Python 3.8+ installed
- Command line/terminal access

## Installation Steps

### 1. Navigate to Project Directory

```bash
cd expense-tracker
```

### 2. Create Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Create Environment File

```bash
# Windows
copy .env.example .env

# macOS/Linux
cp .env.example .env
```

### 5. Run the Application

```bash
python run.py
```

### 6. Open in Browser

Navigate to: **http://localhost:5000**

## First Steps

1. **Register** - Create your account at `/auth/register`
   - Choose your preferred currency (default: EUR)
2. **Login** - Sign in with your credentials
3. **Set Currency** - Change currency in Profile if needed
4. **Add Income** - Record your monthly income sources
5. **Add Expenses** - Track your spending by category
6. **Set Budgets** - Define spending limits for each category
7. **View Dashboard** - See your financial overview with charts

## Default Categories

The app comes with 15 pre-configured expense categories:
- Bills, Utilities, Mortgage/Rent
- Groceries, Transportation, Healthcare
- Insurance, Savings, Entertainment
- Dining Out, Shopping, Education
- Personal Care, Debt Payment, Other

## Key Features

✅ **No SQL Required** - SQLAlchemy ORM handles all database operations
✅ **Zero Configuration** - SQLite database created automatically
✅ **Responsive Design** - Works on desktop, tablet, and mobile
✅ **Interactive Charts** - Visualize your spending patterns
✅ **CSV Export** - Download your financial reports
✅ **Budget Tracking** - Monitor spending against budgets
✅ **Multi-Currency** - Support for 20 international currencies (USD, EUR, GBP, JPY, CAD, AUD, CHF, CNY, INR, NGN, ZAR, BRL, MXN, KRW, SEK, NOK, DKK, PLN, TRY, RUB)
✅ **Profile Management** - Update personal info, change password, manage preferences
✅ **Account Deletion** - Permanently delete your account and all data with password confirmation

## Troubleshooting

**Port 5000 already in use?**
- Edit `.env` and change `PORT=5000` to another port (e.g., `PORT=8000`)

**Import errors?**
- Make sure virtual environment is activated
- Run `pip install -r requirements.txt` again

**Database errors?**
- Delete `expense_tracker.db` file
- Restart the application

## Profile & Account Management

**Access Your Profile:**
1. Click on your username in the top-right corner
2. Select "Profile" from the dropdown

**Update Information:**
- Change your name and email
- Update password (requires confirmation)
- Switch currency preference

**Delete Account:**
⚠️ **Warning:** Account deletion is permanent!
1. Go to Profile page
2. Scroll to "Danger Zone" section
3. Click "Delete My Account"
4. Enter your password to confirm
5. All your data will be permanently deleted

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Explore the API endpoints for integration
- Customize categories for your needs
- Set up monthly budgets
- Export reports for analysis

## Support

Need help? Check the [README.md](README.md) for comprehensive documentation and troubleshooting tips.

---

**Happy Tracking! 💰**