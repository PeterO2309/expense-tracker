from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from datetime import date
from app.models import db
from app.models.budget import Budget
from app.models.category import Category

budget_bp = Blueprint('budget', __name__)

@budget_bp.route('/')
@login_required
def index():
    """List all budgets"""
    current_date = date.today()
    month = request.args.get('month', current_date.month, type=int)
    year = request.args.get('year', current_date.year, type=int)
    
    budgets = Budget.query.filter_by(
        user_id=current_user.id,
        month=month,
        year=year
    ).all()
    
    categories = Category.query.all()
    
    return render_template('budget/index.html', 
                         budgets=budgets, 
                         categories=categories,
                         month=month,
                         year=year)

@budget_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    """Add new budget"""
    categories = Category.query.all()
    current_date = date.today()
    
    if request.method == 'POST':
        data = request.form
        category_id = data.get('category_id')
        amount = data.get('amount')
        month = int(data.get('month') or current_date.month)
        year = int(data.get('year') or current_date.year)
        
        # Validation
        if not all([category_id, amount, month, year]):
            flash('All fields are required', 'error')
            return render_template('budget/add.html', categories=categories)
        
        try:
            amount = float(amount)
            if amount <= 0:
                flash('Amount must be greater than zero', 'error')
                return render_template('budget/add.html', categories=categories)
        except ValueError:
            flash('Invalid amount', 'error')
            return render_template('budget/add.html', categories=categories)
        
        # Check if budget already exists for this category and month
        existing = Budget.query.filter_by(
            user_id=current_user.id,
            category_id=category_id,
            month=month,
            year=year
        ).first()
        
        if existing:
            flash('Budget already exists for this category and month', 'error')
            return render_template('budget/add.html', categories=categories)
        
        # Create budget
        budget = Budget(
            user_id=current_user.id,
            category_id=category_id,
            amount=amount,
            month=month,
            year=year
        )
        
        try:
            db.session.add(budget)
            db.session.commit()
            flash('Budget added successfully', 'success')
            return redirect(url_for('budget.index'))
        except Exception as e:
            db.session.rollback()
            flash(f'An error occurred: {str(e)}', 'error')
    
    return render_template('budget/add.html', categories=categories)

@budget_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    """Edit budget"""
    budget = Budget.query.filter_by(id=id, user_id=current_user.id).first_or_404()
    categories = Category.query.all()
    
    if request.method == 'POST':
        data = request.form
        
        # Update amount
        try:
            amount = float(data.get('amount'))
            if amount <= 0:
                flash('Amount must be greater than zero', 'error')
                return render_template('budget/edit.html', budget=budget, categories=categories)
            budget.amount = amount
        except ValueError:
            flash('Invalid amount', 'error')
            return render_template('budget/edit.html', budget=budget, categories=categories)
        
        try:
            db.session.commit()
            flash('Budget updated successfully', 'success')
            return redirect(url_for('budget.index'))
        except Exception as e:
            db.session.rollback()
            flash(f'An error occurred: {str(e)}', 'error')
    
    return render_template('budget/edit.html', budget=budget, categories=categories)

@budget_bp.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete(id):
    """Delete budget"""
    budget = Budget.query.filter_by(id=id, user_id=current_user.id).first_or_404()
    
    try:
        db.session.delete(budget)
        db.session.commit()
        flash('Budget deleted successfully', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'An error occurred: {str(e)}', 'error')
    
    return redirect(url_for('budget.index'))

@budget_bp.route('/api/list')
@login_required
def api_list():
    """API endpoint to list budgets"""
    month = request.args.get('month', type=int)
    year = request.args.get('year', type=int)
    
    if not month or not year:
        current_date = date.today()
        month = month or current_date.month
        year = year or current_date.year
    
    budgets = Budget.query.filter_by(
        user_id=current_user.id,
        month=month,
        year=year
    ).all()
    
    return jsonify([budget.to_dict() for budget in budgets])


