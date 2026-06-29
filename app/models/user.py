from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app.models import db
from config import Config

class User(UserMixin, db.Model):
    """User model for authentication and user management"""
    
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    first_name = db.Column(db.String(50))
    last_name = db.Column(db.String(50))
    currency = db.Column(db.String(3), default=Config.DEFAULT_CURRENCY, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    _is_active = db.Column('is_active', db.Boolean, default=True)
    
    @property
    def is_active(self):
        """Override UserMixin's is_active property to use database column"""
        return self._is_active
    
    @is_active.setter
    def is_active(self, value):
        """Allow setting is_active status"""
        self._is_active = value
    
    # Relationships
    incomes = db.relationship('Income', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    expenses = db.relationship('Expense', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    budgets = db.relationship('Budget', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    
    def __init__(self, username=None, email=None, first_name=None, last_name=None, currency=None, **kwargs):
        """Initialize user with provided attributes"""
        super(User, self).__init__(**kwargs)
        if username is not None:
            self.username = username
        if email is not None:
            self.email = email
        if first_name is not None:
            self.first_name = first_name
        if last_name is not None:
            self.last_name = last_name
        if currency is not None:
            self.currency = currency
        else:
            self.currency = Config.DEFAULT_CURRENCY
    
    def set_password(self, password):
        """Hash and set the user's password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Check if the provided password matches the hash"""
        return check_password_hash(self.password_hash, password)
    
    def get_currency_symbol(self):
        """Get the currency symbol for the user's preferred currency"""
        return Config.SUPPORTED_CURRENCIES.get(self.currency, {}).get('symbol', '$')
    
    def get_currency_info(self):
        """Get full currency information"""
        return Config.SUPPORTED_CURRENCIES.get(self.currency, Config.SUPPORTED_CURRENCIES['EUR'])
    
    def to_dict(self):
        """Convert user object to dictionary"""
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'currency': self.currency,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'is_active': self.is_active
        }
    
    def __repr__(self):
        return f'<User {self.username}>'

