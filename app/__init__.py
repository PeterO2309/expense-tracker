from flask import Flask
from flask_cors import CORS
from config import config
from app.models import db, login_manager

def create_app(config_name='default'):
    """Application factory pattern"""
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    CORS(app)
    
    # Configure login manager
    login_manager.login_view = 'auth.login'  # type: ignore
    login_manager.login_message = 'Please log in to access this page.'
    
    # Register template filters and context processors
    register_template_utilities(app)
    
    # User loader callback for Flask-Login
    from app.models.user import User
    
    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))
    
    # Register blueprints
    from app.routes.auth import auth_bp
    from app.routes.dashboard import dashboard_bp
    from app.routes.income import income_bp
    from app.routes.expense import expense_bp
    from app.routes.budget import budget_bp
    from app.routes.report import report_bp
    from app.routes.api import api_bp
    
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(dashboard_bp, url_prefix='/')
    app.register_blueprint(income_bp, url_prefix='/income')
    app.register_blueprint(expense_bp, url_prefix='/expense')
    app.register_blueprint(budget_bp, url_prefix='/budget')
    app.register_blueprint(report_bp, url_prefix='/report')
    app.register_blueprint(api_bp, url_prefix='/api')
    
    # Create database tables and initialize default categories
    with app.app_context():
        db.create_all()
        initialize_default_categories()
    
    return app

def register_template_utilities(app):
    """Register custom template filters and context processors"""
    try:
        from app.utils.currency import format_currency, get_currency_symbol, get_all_currencies
        
        # Register template filters
        app.jinja_env.filters['currency'] = format_currency
        
        # Register context processor to make currency functions available in all templates
        @app.context_processor
        def utility_processor():
            return {
                'format_currency': format_currency,
                'get_currency_symbol': get_currency_symbol,
                'get_all_currencies': get_all_currencies
            }
    except ImportError as e:
        print(f"Warning: Could not import currency utilities: {e}")

def initialize_default_categories():
    """Initialize default expense categories if they don't exist"""
    from app.models.category import Category
    from config import Config
    
    for category_name in Config.DEFAULT_CATEGORIES:
        existing = Category.query.filter_by(name=category_name).first()
        if not existing:
            category = Category(name=category_name, is_default=True)
            db.session.add(category)
    
    try:
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print(f"Error initializing categories: {e}")


