from flask import Blueprint, render_template, request, jsonify, make_response
from flask_login import login_required, current_user
from datetime import date
from sqlalchemy import func, extract
import csv
from io import StringIO
from app.models import db
from app.models.income import Income
from app.models.expense import Expense
from app.models.category import Category

report_bp = Blueprint('report', __name__)

@report_bp.route('/')
@login_required
def index():
    """Monthly report page"""
    current_date = date.today()
    month = request.args.get('month', current_date.month, type=int)
    year = request.args.get('year', current_date.year, type=int)
    
    # Get monthly summary
    summary = get_monthly_report(current_user.id, month, year)
    
    return render_template('report/index.html',
                         summary=summary,
                         month=month,
                         year=year)

def get_monthly_report(user_id, month, year):
    """Generate detailed monthly report"""
    # Total income
    total_income = db.session.query(func.sum(Income.amount))\
        .filter(
            Income.user_id == user_id,
            extract('month', Income.date) == month,
            extract('year', Income.date) == year
        ).scalar() or 0.0
    
    # Income by source
    income_by_source = db.session.query(
        Income.source,
        func.sum(Income.amount).label('total')
    ).filter(
        Income.user_id == user_id,
        extract('month', Income.date) == month,
        extract('year', Income.date) == year
    ).group_by(Income.source).all()
    
    # Total expenses
    total_expenses = db.session.query(func.sum(Expense.amount))\
        .filter(
            Expense.user_id == user_id,
            extract('month', Expense.date) == month,
            extract('year', Expense.date) == year
        ).scalar() or 0.0
    
    # Expenses by category
    expenses_by_category = db.session.query(
        Category.name,
        func.sum(Expense.amount).label('total'),
        func.count(Expense.id).label('count')
    ).join(Expense)\
    .filter(
        Expense.user_id == user_id,
        extract('month', Expense.date) == month,
        extract('year', Expense.date) == year
    ).group_by(Category.name).all()
    
    # Calculate metrics
    balance = total_income - total_expenses
    savings_rate = (balance / total_income * 100) if total_income > 0 else 0
    
    return {
        'total_income': round(total_income, 2),
        'total_expenses': round(total_expenses, 2),
        'balance': round(balance, 2),
        'savings_rate': round(savings_rate, 2),
        'income_by_source': [
            {'source': source, 'amount': round(float(total), 2)}
            for source, total in income_by_source
        ],
        'expenses_by_category': [
            {
                'category': name,
                'amount': round(float(total), 2),
                'count': count,
                'percentage': round((float(total) / total_expenses * 100) if total_expenses > 0 else 0, 2)
            }
            for name, total, count in expenses_by_category
        ]
    }

@report_bp.route('/export/csv')
@login_required
def export_csv():
    """Export monthly report to CSV"""
    month = request.args.get('month', date.today().month, type=int)
    year = request.args.get('year', date.today().year, type=int)
    
    # Get all transactions for the month
    incomes = Income.query.filter(
        Income.user_id == current_user.id,
        extract('month', Income.date) == month,
        extract('year', Income.date) == year
    ).order_by(Income.date).all()
    
    expenses = Expense.query.filter(
        Expense.user_id == current_user.id,
        extract('month', Expense.date) == month,
        extract('year', Expense.date) == year
    ).order_by(Expense.date).all()
    
    # Create CSV
    output = StringIO()
    writer = csv.writer(output)
    
    # Write header
    writer.writerow(['Monthly Expense Report'])
    writer.writerow([f'Month: {month}/{year}'])
    writer.writerow([])
    
    # Write income section
    writer.writerow(['INCOME'])
    writer.writerow(['Date', 'Source', 'Amount', 'Description'])
    for income in incomes:
        writer.writerow([
            income.date.strftime('%Y-%m-%d'),
            income.source,
            f'${income.amount:.2f}',
            income.description or ''
        ])
    
    total_income = sum(i.amount for i in incomes)
    writer.writerow([])
    writer.writerow(['Total Income', '', f'${total_income:.2f}'])
    writer.writerow([])
    
    # Write expense section
    writer.writerow(['EXPENSES'])
    writer.writerow(['Date', 'Category', 'Amount', 'Description'])
    for expense in expenses:
        writer.writerow([
            expense.date.strftime('%Y-%m-%d'),
            expense.category.name if expense.category else 'Unknown',
            f'${expense.amount:.2f}',
            expense.description or ''
        ])
    
    total_expenses = sum(e.amount for e in expenses)
    writer.writerow([])
    writer.writerow(['Total Expenses', '', f'${total_expenses:.2f}'])
    writer.writerow([])
    
    # Write summary
    writer.writerow(['SUMMARY'])
    writer.writerow(['Total Income', f'${total_income:.2f}'])
    writer.writerow(['Total Expenses', f'${total_expenses:.2f}'])
    writer.writerow(['Balance', f'${(total_income - total_expenses):.2f}'])
    
    savings_rate = ((total_income - total_expenses) / total_income * 100) if total_income > 0 else 0
    writer.writerow(['Savings Rate', f'{savings_rate:.2f}%'])
    
    # Create response
    output.seek(0)
    response = make_response(output.getvalue())
    response.headers['Content-Type'] = 'text/csv'
    response.headers['Content-Disposition'] = f'attachment; filename=expense_report_{month}_{year}.csv'
    
    return response

@report_bp.route('/api/monthly/<int:month>/<int:year>')
@login_required
def api_monthly_report(month, year):
    """API endpoint for monthly report data"""
    report = get_monthly_report(current_user.id, month, year)
    return jsonify(report)

@report_bp.route('/api/yearly/<int:year>')
@login_required
def api_yearly_report(year):
    """API endpoint for yearly report data"""
    yearly_data = []
    
    for month in range(1, 13):
        summary = get_monthly_report(current_user.id, month, year)
        yearly_data.append({
            'month': month,
            'income': summary['total_income'],
            'expenses': summary['total_expenses'],
            'balance': summary['balance']
        })
    
    return jsonify(yearly_data)

