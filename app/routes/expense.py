from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from datetime import datetime
from app.models import db
from app.models.expense import Expense
from app.models.category import Category

expense_bp = Blueprint('expense', __name__)

@expense_bp.route('/')
@login_required
def index():
    """List all expense records"""
    page = request.args.get('page', 1, type=int)
    month = request.args.get('month', type=int)
    year = request.args.get('year', type=int)
    category_id = request.args.get('category', type=int)
    
    query = Expense.query.filter_by(user_id=current_user.id)
    
    # Filter by month and year if provided
    if month and year:
        query = query.filter(
            db.extract('month', Expense.date) == month,
            db.extract('year', Expense.date) == year
        )
    
    # Filter by category if provided
    if category_id:
        query = query.filter_by(category_id=category_id)
    
    expenses = query.order_by(Expense.date.desc()).paginate(
        page=page, per_page=20, error_out=False
    )
    
    categories = Category.query.all()
    
    return render_template('expense/index.html', expenses=expenses, categories=categories)

@expense_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    """Add new expense record"""
    categories = Category.query.all()
    
    if request.method == 'POST':
        data = request.form
        category_id = data.get('category_id')
        amount = data.get('amount')
        date_str = data.get('date')
        description = data.get('description')
        is_recurring = data.get('is_recurring') == 'on'
        
        # Validation
        if not all([category_id, amount, date_str]):
            flash('Category, amount, and date are required', 'error')
            return render_template('expense/add.html', categories=categories)
        
        try:
            amount = float(amount)
            if amount <= 0:
                flash('Amount must be greater than zero', 'error')
                return render_template('expense/add.html', categories=categories)
        except ValueError:
            flash('Invalid amount', 'error')
            return render_template('expense/add.html', categories=categories)
        
        try:
            expense_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        except ValueError:
            flash('Invalid date format', 'error')
            return render_template('expense/add.html', categories=categories)
        
        # Verify category exists
        category = db.session.get(Category, category_id)
        if not category:
            flash('Invalid category', 'error')
            return render_template('expense/add.html', categories=categories)
        
        # Create expense record
        expense = Expense(
            user_id=current_user.id,
            category_id=category_id,
            amount=amount,
            date=expense_date,
            description=description,
            is_recurring=is_recurring
        )
        
        try:
            db.session.add(expense)
            db.session.commit()
            flash('Expense added successfully', 'success')
            return redirect(url_for('expense.index'))
        except Exception as e:
            db.session.rollback()
            flash(f'An error occurred: {str(e)}', 'error')
    
    return render_template('expense/add.html', categories=categories)

@expense_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    """Edit expense record"""
    expense = Expense.query.filter_by(id=id, user_id=current_user.id).first_or_404()
    categories = Category.query.all()
    
    if request.method == 'POST':
        data = request.form
        expense.category_id = data.get('category_id', expense.category_id)
        expense.description = data.get('description', expense.description)
        expense.is_recurring = data.get('is_recurring') == 'on'
        
        # Update amount
        try:
            amount = float(data.get('amount'))
            if amount <= 0:
                flash('Amount must be greater than zero', 'error')
                return render_template('expense/edit.html', expense=expense, categories=categories)
            expense.amount = amount
        except ValueError:
            flash('Invalid amount', 'error')
            return render_template('expense/edit.html', expense=expense, categories=categories)
        
        # Update date
        try:
            date_str = data.get('date')
            expense.date = datetime.strptime(date_str, '%Y-%m-%d').date()
        except ValueError:
            flash('Invalid date format', 'error')
            return render_template('expense/edit.html', expense=expense, categories=categories)
        
        try:
            db.session.commit()
            flash('Expense updated successfully', 'success')
            return redirect(url_for('expense.index'))
        except Exception as e:
            db.session.rollback()
            flash(f'An error occurred: {str(e)}', 'error')
    
    return render_template('expense/edit.html', expense=expense, categories=categories)

@expense_bp.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete(id):
    """Delete expense record"""
    expense = Expense.query.filter_by(id=id, user_id=current_user.id).first_or_404()
    
    try:
        db.session.delete(expense)
        db.session.commit()
        flash('Expense deleted successfully', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'An error occurred: {str(e)}', 'error')
    
    return redirect(url_for('expense.index'))

@expense_bp.route('/api/list')
@login_required
def api_list():
    """API endpoint to list expense records"""
    month = request.args.get('month', type=int)
    year = request.args.get('year', type=int)
    category_id = request.args.get('category', type=int)
    
    query = Expense.query.filter_by(user_id=current_user.id)
    
    if month and year:
        query = query.filter(
            db.extract('month', Expense.date) == month,
            db.extract('year', Expense.date) == year
        )
    
    if category_id:
        query = query.filter_by(category_id=category_id)
    
    expenses = query.order_by(Expense.date.desc()).all()
    return jsonify([expense.to_dict() for expense in expenses])

@expense_bp.route('/api/search')
@login_required
def api_search():
    """API endpoint to search expenses"""
    search_term = request.args.get('q', '')
    
    if not search_term:
        return jsonify([])
    
    expenses = Expense.query.filter(
        Expense.user_id == current_user.id,
        Expense.description.ilike(f'%{search_term}%')
    ).order_by(Expense.date.desc()).limit(20).all()
    
    return jsonify([expense.to_dict() for expense in expenses])


