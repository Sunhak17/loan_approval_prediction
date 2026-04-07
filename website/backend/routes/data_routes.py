"""
Data Routes
Endpoint: /api/dataset
"""

from flask import Blueprint, request, jsonify
import pandas as pd
from config import DATASET_PATH

data_bp = Blueprint('data', __name__, url_prefix='/api')


@data_bp.route('/dataset', methods=['GET'])
def get_dataset():
    """Get dataset for viewing"""
    try:
        # Read raw dataset (without preprocessing)
        df = pd.read_csv(DATASET_PATH, encoding='latin1')
        
        # Get pagination params
        page = request.args.get('page', 1, type=int)
        limit = request.args.get('limit', 20, type=int)
        
        # Calculate pagination
        total = len(df)
        start_idx = (page - 1) * limit
        end_idx = start_idx + limit
        df_page = df.iloc[start_idx:end_idx]
        
        # Convert to dict, handling special types
        records = []
        for _, row in df_page.iterrows():
            record = {}
            for col in df_page.columns:
                val = row[col]
                # Handle NaN values
                if pd.isna(val):
                    record[col] = None
                # Convert numpy types to Python types
                elif hasattr(val, 'item'):
                    record[col] = val.item()
                else:
                    record[col] = str(val) if not isinstance(val, (int, float, bool, type(None))) else val
            records.append(record)
        
        return jsonify({
            'success': True,
            'data': {
                'records': records,
                'total': int(total),
                'page': page,
                'limit': limit,
                'pages': (total + limit - 1) // limit,
                'columns': list(df.columns)
            }
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
