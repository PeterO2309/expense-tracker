from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from datetime import datetime
from app.models import db
from app.models.income import Income

income_bp = Blueprint('income', __name__)

@income_bp.route('/')
@login_required
def index():
    """List all income records"""
    page = request.args.get('page', 1, type=int)
    month = request.args.get('month', type=int)
    year = request.args.get('year', type=int)
    
    query = Income.query.filter_by(user_id=current_user.id)
    
    # Filter by month and year if provided
    if month and year:
        query = query.filter(
            db.extract('month', Income.date) == month,
            db.extract('year', Income.date) == year
        )
    
    incomes = query.order_by(Income.date.desc()).paginate(
        page=page, per_page=20, error_out=False
    )
    
    return render_template('income/index.html', incomes=incomes)

@income_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    """Add new income record"""
    if request.method == 'POST':
        data = request.form
        source = data.get('source')
        amount = data.get('amount')
        date_str = data.get('date')
        description = data.get('description')
        is_recurring = data.get('is_recurring') == 'on'
        
        # Validation
        if not all([source, amount, date_str]):
            flash('Source, amount, and date are required', 'error')
            return render_template('income/add.html')
        
        try:
            amount = float(amount)
            if amount <= 0:
                flash('Amount must be greater than zero', 'error')
                return render_template('income/add.html')
        except ValueError:
            flash('Invalid amount', 'error')
            return render_template('income/add.html')
        
        try:
            income_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        except ValueError:
            flash('Invalid date format', 'error')
            return render_template('income/add.html')
        
        # Create income record
        income = Income(
            user_id=current_user.id,
            source=source,
            amount=amount,
            date=income_date,
            description=description,
            is_recurring=is_recurring
        )
        
        try:
            db.session.add(income)
            db.session.commit()
            flash('Income added successfully', 'success')
            return redirect(url_for('income.index'))
        except Exception as e:
            db.session.rollback()
            flash(f'An error occurred: {str(e)}', 'error')
    
    return render_template('income/add.html')

@income_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    """Edit income record"""
    income = Income.query.filter_by(id=id, user_id=current_user.id).first_or_404()
    
    if request.method == 'POST':
        data = request.form
        income.source = data.get('source', income.source)
        income.description = data.get('description', income.description)
        income.is_recurring = data.get('is_recurring') == 'on'
        
        # Update amount
        try:
            amount = float(data.get('amount'))
            if amount <= 0:
                flash('Amount must be greater than zero', 'error')
                return render_template('income/edit.html', income=income)
            income.amount = amount
        except ValueError:
            flash('Invalid amount', 'error')
            return render_template('income/edit.html', income=income)
        
        # Update date
        try:
            date_str = data.get('date')
            income.date = datetime.strptime(date_str, '%Y-%m-%d').date()
        except ValueError:
            flash('Invalid date format', 'error')
            return render_template('income/edit.html', income=income)
        
        try:
            db.session.commit()
            flash('Income updated successfully', 'success')
            return redirect(url_for('income.index'))
        except Exception as e:
            db.session.rollback()
            flash(f'An error occurred: {str(e)}', 'error')
    
    return render_template('income/edit.html', income=income)

@income_bp.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete(id):
    """Delete income record"""
    income = Income.query.filter_by(id=id, user_id=current_user.id).first_or_404()
    
    try:
        db.session.delete(income)
        db.session.commit()
        flash('Income deleted successfully', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'An error occurred: {str(e)}', 'error')
    
    return redirect(url_for('income.index'))

@income_bp.route('/api/list')
@login_required
def api_list():
    """API endpoint to list income records"""
    month = request.args.get('month', type=int)
    year = request.args.get('year', type=int)
    
    query = Income.query.filter_by(user_id=current_user.id)
    
    if month and year:
        query = query.filter(
            db.extract('month', Income.date) == month,
            db.extract('year', Income.date) == year
        )
    
    incomes = query.order_by(Income.date.desc()).all()
    return jsonify([income.to_dict() for income in incomes])


