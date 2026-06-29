from flask import Blueprint, jsonify, request
from flask_login import login_required, current_user
from datetime import date
from app.models import db
from app.models.category import Category

api_bp = Blueprint('api', __name__)

@api_bp.route('/categories')
@login_required
def get_categories():
    """Get all expense categories"""
    categories = Category.query.all()
    return jsonify([category.to_dict() for category in categories])

@api_bp.route('/categories/<int:id>')
@login_required
def get_category(id):
    """Get a specific category"""
    category = db.session.get(Category, id)
    if category is None:
        return jsonify({'error': 'Resource not found'}), 404
    return jsonify(category.to_dict())

@api_bp.route('/categories', methods=['POST'])
@login_required
def create_category():
    """Create a new custom category"""
    data = request.get_json()
    
    if not data or not data.get('name'):
        return jsonify({'error': 'Category name is required'}), 400
    
    # Check if category already exists
    existing = Category.query.filter_by(name=data['name']).first()
    if existing:
        return jsonify({'error': 'Category already exists'}), 400
    
    category = Category(
        name=data['name'],
        description=data.get('description'),
        is_default=False
    )
    
    try:
        db.session.add(category)
        db.session.commit()
        return jsonify(category.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_bp.route('/categories/<int:id>', methods=['PUT'])
@login_required
def update_category(id):
    """Update a category (only custom categories)"""
    category = db.session.get(Category, id)
    if category is None:
        return jsonify({'error': 'Resource not found'}), 404
    
    if category.is_default:
        return jsonify({'error': 'Cannot modify default categories'}), 403
    
    data = request.get_json()
    
    if data.get('name'):
        category.name = data['name']
    if data.get('description'):
        category.description = data['description']
    
    try:
        db.session.commit()
        return jsonify(category.to_dict())
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_bp.route('/categories/<int:id>', methods=['DELETE'])
@login_required
def delete_category(id):
    """Delete a category (only custom categories)"""
    category = db.session.get(Category, id)
    if category is None:
        return jsonify({'error': 'Resource not found'}), 404
    
    if category.is_default:
        return jsonify({'error': 'Cannot delete default categories'}), 403
    
    # Check if category has expenses
    if category.expenses.count() > 0:
        return jsonify({'error': 'Cannot delete category with existing expenses'}), 400
    
    try:
        db.session.delete(category)
        db.session.commit()
        return jsonify({'message': 'Category deleted successfully'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_bp.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': date.today().isoformat()
    })

@api_bp.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Resource not found'}), 404

@api_bp.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    db.session.rollback()
    return jsonify({'error': 'Internal server error'}), 500

