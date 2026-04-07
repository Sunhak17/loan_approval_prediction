"""
Application Factory
Initializes Flask app with all blueprints and middleware
"""

from flask import Flask, jsonify
from flask_cors import CORS
from routes import health_bp, stats_bp, prediction_bp, data_bp


def create_app():
    """Create and configure Flask application"""
    app = Flask(__name__)
    
    # Enable CORS for React frontend
    CORS(app, resources={
        r"/api/*": {
            "origins": ["http://localhost:3000", "http://127.0.0.1:3000"],
            "methods": ["GET", "POST", "OPTIONS"],
            "allow_headers": ["Content-Type"]
        }
    })
    
    # Register blueprints
    app.register_blueprint(health_bp)
    app.register_blueprint(stats_bp)
    app.register_blueprint(prediction_bp)
    app.register_blueprint(data_bp)
    
    # Error handler for 404
    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 errors"""
        return jsonify({
            'success': False,
            'error': 'Endpoint not found'
        }), 404
    
    # Error handler for 500
    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 errors"""
        return jsonify({
            'success': False,
            'error': 'Internal server error'
        }), 500
    
    return app


# Create app instance
app = create_app()


if __name__ == '__main__':
    app.run(debug=True, port=5000)
