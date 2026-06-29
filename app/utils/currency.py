"""Currency utility functions for formatting and display"""
from flask_login import current_user
from config import Config


def format_currency(amount, currency_code=None):
    """
    Format amount with currency symbol
    
    Args:
        amount: The numeric amount to format
        currency_code: Optional currency code (uses current user's preference if not provided)
    
    Returns:
        Formatted string with currency symbol
    """
    if currency_code is None and current_user.is_authenticated:
        currency_code = current_user.currency
    elif currency_code is None:
        currency_code = Config.DEFAULT_CURRENCY
    
    currency_info = Config.SUPPORTED_CURRENCIES.get(currency_code, Config.SUPPORTED_CURRENCIES[Config.DEFAULT_CURRENCY])
    symbol = currency_info['symbol']
    
    # Format the amount with 2 decimal places
    formatted_amount = f"{float(amount):.2f}"
    
    # Some currencies have symbol after the amount
    if currency_code in ['EUR', 'SEK', 'NOK', 'DKK', 'PLN', 'TRY', 'RUB']:
        return f"{formatted_amount}{symbol}"
    else:
        return f"{symbol}{formatted_amount}"


def get_currency_symbol(currency_code=None):
    """
    Get currency symbol
    
    Args:
        currency_code: Optional currency code (uses current user's preference if not provided)
    
    Returns:
        Currency symbol string
    """
    if currency_code is None and current_user.is_authenticated:
        currency_code = current_user.currency
    elif currency_code is None:
        currency_code = Config.DEFAULT_CURRENCY
    
    currency_info = Config.SUPPORTED_CURRENCIES.get(currency_code, Config.SUPPORTED_CURRENCIES[Config.DEFAULT_CURRENCY])
    return currency_info['symbol']


def get_all_currencies():
    """
    Get list of all supported currencies
    
    Returns:
        Dictionary of all supported currencies
    """
    return Config.SUPPORTED_CURRENCIES


def get_currency_info(currency_code=None):
    """
    Get full currency information
    
    Args:
        currency_code: Optional currency code (uses current user's preference if not provided)
    
    Returns:
        Dictionary with currency information
    """
    if currency_code is None and current_user.is_authenticated:
        currency_code = current_user.currency
    elif currency_code is None:
        currency_code = Config.DEFAULT_CURRENCY
    
    return Config.SUPPORTED_CURRENCIES.get(currency_code, Config.SUPPORTED_CURRENCIES[Config.DEFAULT_CURRENCY])

