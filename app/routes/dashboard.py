from flask import Blueprint, render_template, jsonify
from flask_login import login_required, current_user
from datetime import datetime, date
from sqlalchemy import func, extract
from app.models import db
from app.models.income import Income
from app.models.expense import Expense
from app.models.budget import Budget
from app.models.category import Category

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
@login_required
def index():
    """Main dashboard showing current month overview"""
    current_date = date.today()
    current_month = current_date.month
    current_year = current_date.year
    
    # Get monthly summary
    summary = get_monthly_summary(current_user.id, current_month, current_year)
    
    # Get recent transactions
    recent_expenses = Expense.query.filter_by(user_id=current_user.id)\
        .order_by(Expense.date.desc())\
        .limit(5)\
        .all()
    
    recent_incomes = Income.query.filter_by(user_id=current_user.id)\
        .order_by(Income.date.desc())\
        .limit(5)\
        .all()
    
    # Get expense breakdown by category
    category_breakdown = get_category_breakdown(current_user.id, current_month, current_year)
    
    # Get budget status
    budget_status = get_budget_status(current_user.id, current_month, current_year)
    
    return render_template('dashboard/index.html',
                         summary=summary,
                         recent_expenses=recent_expenses,
                         recent_incomes=recent_incomes,
                         category_breakdown=category_breakdown,
                         budget_status=budget_status,
                         current_month=current_month,
                         current_year=current_year)

def get_monthly_summary(user_id, month, year):
    """Calculate monthly income, expenses, and balance"""
    # Total income for the month
    total_income = db.session.query(func.sum(Income.amount))\
        .filter(
            Income.user_id == user_id,
            extract('month', Income.date) == month,
            extract('year', Income.date) == year
        ).scalar() or 0.0
    
    # Total expenses for the month
    total_expenses = db.session.query(func.sum(Expense.amount))\
        .filter(
            Expense.user_id == user_id,
            extract('month', Expense.date) == month,
            extract('year', Expense.date) == year
        ).scalar() or 0.0
    
    # Calculate balance and savings rate
    balance = total_income - total_expenses
    savings_rate = (balance / total_income * 100) if total_income > 0 else 0
    
    return {
        'total_income': round(total_income, 2),
        'total_expenses': round(total_expenses, 2),
        'balance': round(balance, 2),
        'savings_rate': round(savings_rate, 2)
    }

def get_category_breakdown(user_id, month, year):
    """Get expense breakdown by category for the month"""
    breakdown = db.session.query(
        Category.name,
        Category.id,
        func.sum(Expense.amount).label('total')
    ).join(Expense)\
    .filter(
        Expense.user_id == user_id,
        extract('month', Expense.date) == month,
        extract('year', Expense.date) == year
    ).group_by(Category.id, Category.name)\
    .all()
    
    return [{'category': name, 'category_id': cat_id, 'amount': round(float(total), 2)} 
            for name, cat_id, total in breakdown]

def get_budget_status(user_id, month, year):
    """Get budget vs actual spending for each category"""
    budgets = Budget.query.filter_by(
        user_id=user_id,
        month=month,
        year=year
    ).all()
    
    status = []
    for budget in budgets:
        # Get actual spending for this category
        actual = db.session.query(func.sum(Expense.amount))\
            .filter(
                Expense.user_id == user_id,
                Expense.category_id == budget.category_id,
                extract('month', Expense.date) == month,
                extract('year', Expense.date) == year
            ).scalar() or 0.0
        
        percentage = (actual / budget.amount * 100) if budget.amount > 0 else 0
        
        status.append({
            'category': budget.category.name,
            'budget': round(budget.amount, 2),
            'actual': round(actual, 2),
            'remaining': round(budget.amount - actual, 2),
            'percentage': round(percentage, 2),
            'status': 'over' if actual > budget.amount else 'under'
        })
    
    return status

@dashboard_bp.route('/api/monthly-summary/<int:month>/<int:year>')
@login_required
def api_monthly_summary(month, year):
    """API endpoint for monthly summary data"""
    summary = get_monthly_summary(current_user.id, month, year)
    return jsonify(summary)

@dashboard_bp.route('/api/category-breakdown/<int:month>/<int:year>')
@login_required
def api_category_breakdown(month, year):
    """API endpoint for category breakdown data"""
    breakdown = get_category_breakdown(current_user.id, month, year)
    return jsonify(breakdown)

@dashboard_bp.route('/api/spending-trend/<int:months>')
@login_required
def api_spending_trend(months=6):
    """API endpoint for spending trend over multiple months"""
    current_date = date.today()
    trend_data = []
    
    for i in range(months):
        month = ((current_date.month - i - 1) % 12) + 1
        year = current_date.year if current_date.month > i else current_date.year - 1
        
        summary = get_monthly_summary(current_user.id, month, year)
        trend_data.append({
            'month': month,
            'year': year,
            'income': summary['total_income'],
            'expenses': summary['total_expenses'],
            'balance': summary['balance']
        })
    
    return jsonify(list(reversed(trend_data)))


