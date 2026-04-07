"""
Routes package - API endpoints organized by functionality
"""

from flask import Blueprint

# Import all route modules
from routes.health_routes import health_bp
from routes.stats_routes import stats_bp
from routes.prediction_routes import prediction_bp
from routes.data_routes import data_bp

__all__ = ['health_bp', 'stats_bp', 'prediction_bp', 'data_bp']
