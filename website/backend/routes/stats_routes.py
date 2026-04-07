"""
Statistics Routes
Endpoints: /api/stats, /api/model-info, /api/feature-stats
"""

from flask import Blueprint, jsonify
from services import LoanPredictor, DataPreprocessor
from utils import load_dataset_stats
from config import DATASET_PATH

stats_bp = Blueprint('stats', __name__, url_prefix='/api')

# Initialize services
predictor = LoanPredictor()
preprocessor = DataPreprocessor()
df_original = preprocessor.load_and_preprocess(DATASET_PATH)
predictor.get_feature_names(df_original)


@stats_bp.route('/stats', methods=['GET'])
def get_stats():
    """Get dashboard statistics"""
    try:
        stats = load_dataset_stats()
        return jsonify({
            'success': True,
            'data': stats
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@stats_bp.route('/model-info', methods=['GET'])
def get_model_info():
    """Get model information"""
    try:
        info = predictor.get_model_info()
        return jsonify({
            'success': True,
            'data': info
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@stats_bp.route('/feature-stats', methods=['GET'])
def get_feature_stats():
    """Get feature statistics for form validation"""
    try:
        stats = preprocessor.get_feature_stats(df_original)
        return jsonify({
            'success': True,
            'data': stats
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
