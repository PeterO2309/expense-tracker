from datetime import datetime
from app.models import db
from sqlalchemy import func

class Budget(db.Model):
    """Budget model for setting spending limits per category"""
    
    __tablename__ = 'budgets'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=False, index=True)
    amount = db.Column(db.Float, nullable=False)
    month = db.Column(db.Integer, nullable=False)  # 1-12
    year = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationship
    category = db.relationship('Category', back_populates='budgets')
    
    # Unique constraint: one budget per user per category per month
    __table_args__ = (
        db.UniqueConstraint('user_id', 'category_id', 'month', 'year', name='unique_user_category_month'),
    )
    
    @property
    def spent(self):
        """Calculate total spent in this category for this month"""
        from app.models.expense import Expense
        total = db.session.query(func.sum(Expense.amount)).filter(
            Expense.user_id == self.user_id,
            Expense.category_id == self.category_id,
            func.extract('month', Expense.date) == self.month,
            func.extract('year', Expense.date) == self.year
        ).scalar()
        return total or 0.0
    
    @property
    def remaining(self):
        """Calculate remaining budget"""
        return self.amount - self.spent
    
    @property
    def percentage(self):
        """Calculate percentage of budget spent"""
        if self.amount == 0:
            return 0
        return (self.spent / self.amount) * 100
    
    def to_dict(self):
        """Convert budget object to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'category_id': self.category_id,
            'category_name': self.category.name if self.category else None,
            'amount': self.amount,
            'month': self.month,
            'year': self.year,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    def __repr__(self):
        return f'<Budget {self.category.name if self.category else "Unknown"} {self.month}/{self.year}: ${self.amount}>'

