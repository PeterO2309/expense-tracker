from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()
login_manager = LoginManager()

# Import models after db initialization to avoid circular imports
from app.models.user import User
from app.models.category import Category
from app.models.income import Income
from app.models.expense import Expense
from app.models.budget import Budget

__all__ = ['db', 'login_manager', 'User', 'Category', 'Income', 'Expense', 'Budget']

