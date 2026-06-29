from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_user, logout_user, login_required, current_user
from app.models import db
from app.models.user import User
from config import Config

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.index'))
    
    if request.method == 'POST':
        data = request.form
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        confirm_password = data.get('confirm_password')
        first_name = data.get('first_name')
        last_name = data.get('last_name')
        currency = data.get('currency', Config.DEFAULT_CURRENCY)
        
        # Validation
        if not all([username, email, password, confirm_password]):
            flash('All fields are required', 'error')
            return render_template('auth/register.html', currencies=Config.SUPPORTED_CURRENCIES)
        
        if password != confirm_password:
            flash('Passwords do not match', 'error')
            return render_template('auth/register.html', currencies=Config.SUPPORTED_CURRENCIES)
        
        if password and len(password) < 6:
            flash('Password must be at least 6 characters long', 'error')
            return render_template('auth/register.html', currencies=Config.SUPPORTED_CURRENCIES)
        
        # Check if user already exists
        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'error')
            return render_template('auth/register.html', currencies=Config.SUPPORTED_CURRENCIES)
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered', 'error')
            return render_template('auth/register.html', currencies=Config.SUPPORTED_CURRENCIES)
        
        # Create new user
        user = User(
            username=username,
            email=email,
            first_name=first_name,
            last_name=last_name,
            currency=currency if currency in Config.SUPPORTED_CURRENCIES else Config.DEFAULT_CURRENCY
        )
        user.set_password(password)
        
        try:
            db.session.add(user)
            db.session.commit()
            flash('Registration successful! Please log in.', 'success')
            return redirect(url_for('auth.login'))
        except Exception as e:
            db.session.rollback()
            flash(f'An error occurred: {str(e)}', 'error')
            return render_template('auth/register.html', currencies=Config.SUPPORTED_CURRENCIES)
    
    return render_template('auth/register.html', currencies=Config.SUPPORTED_CURRENCIES)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.index'))
    
    if request.method == 'POST':
        data = request.form
        username = data.get('username')
        password = data.get('password')
        remember = bool(data.get('remember', False))
        
        if not all([username, password]):
            flash('Username and password are required', 'error')
            return render_template('auth/login.html')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            if not user.is_active:
                flash('Your account has been deactivated', 'error')
                return render_template('auth/login.html')
            
            login_user(user, remember=remember)
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('dashboard.index'))
        else:
            flash('Invalid username or password', 'error')
            return render_template('auth/login.html')
    
    return render_template('auth/login.html')

@auth_bp.route('/logout')
@login_required
def logout():
    """User logout"""
    logout_user()
    flash('You have been logged out successfully', 'success')
    return redirect(url_for('auth.login'))

@auth_bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    """User profile management"""
    if request.method == 'POST':
        data = request.form
        new_email = data.get('email', current_user.email)
        
        # Check if email is already taken by another user (before updating)
        if new_email != current_user.email:
            existing_user = User.query.filter_by(email=new_email).first()
            if existing_user:
                flash('Email already in use by another account', 'error')
                return render_template('auth/profile.html', currencies=Config.SUPPORTED_CURRENCIES)
        
        # Update user information
        current_user.first_name = data.get('first_name', current_user.first_name)
        current_user.last_name = data.get('last_name', current_user.last_name)
        current_user.email = new_email
        
        # Update currency preference
        currency = data.get('currency')
        if currency and currency in Config.SUPPORTED_CURRENCIES:
            current_user.currency = currency
        
        # Update password if provided
        new_password = data.get('new_password')
        if new_password:
            if len(new_password) < 6:
                flash('Password must be at least 6 characters long', 'error')
                return render_template('auth/profile.html', currencies=Config.SUPPORTED_CURRENCIES)
            
            confirm_password = data.get('confirm_password')
            if new_password != confirm_password:
                flash('Passwords do not match', 'error')
                return render_template('auth/profile.html', currencies=Config.SUPPORTED_CURRENCIES)
            
            current_user.set_password(new_password)
        
        try:
            db.session.commit()
            flash('Profile updated successfully', 'success')
            return redirect(url_for('auth.profile'))
        except Exception as e:
            db.session.rollback()
            flash(f'An error occurred: {str(e)}', 'error')
    
    return render_template('auth/profile.html', currencies=Config.SUPPORTED_CURRENCIES)

@auth_bp.route('/delete-account', methods=['POST'])
@login_required
def delete_account():
    """Delete user account and all associated data"""
    password = request.form.get('password')
    
    if not password:
        flash('Password is required to delete your account', 'error')
        return redirect(url_for('auth.profile'))
    
    # Verify password
    if not current_user.check_password(password):
        flash('Incorrect password. Account deletion cancelled.', 'error')
        return redirect(url_for('auth.profile'))
    
    try:
        # Import models to delete related data
        from app.models.income import Income
        from app.models.expense import Expense
        from app.models.budget import Budget
        
        user_id = current_user.id
        
        # Delete all user's data
        Income.query.filter_by(user_id=user_id).delete()
        Expense.query.filter_by(user_id=user_id).delete()
        Budget.query.filter_by(user_id=user_id).delete()
        
        # Delete the user account
        db.session.delete(current_user)
        db.session.commit()
        
        # Logout the user
        logout_user()
        
        flash('Your account and all associated data have been permanently deleted.', 'success')
        return redirect(url_for('auth.register'))
        
    except Exception as e:
        db.session.rollback()
        flash(f'An error occurred while deleting your account: {str(e)}', 'error')
        return redirect(url_for('auth.profile'))


