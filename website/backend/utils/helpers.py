"""
Helper functions - encoding, formatting, etc.
Moved from: utils.py
"""

# Encoding mappings (match cleaned data)
ENCODINGS = {
    'gender': {'Female': 0, 'Male': 1},
    'married': {'No': 0, 'Yes': 1},
    'education': {'Not Graduate': 0, 'Graduate': 1},
    'employment_status': {'Unemployed': 0, 'Salaried': 1, 'Self-Employed': 2},
    'property_area': {'Rural': 0, 'Urban': 1, 'Semiurban': 2}
}


def encode_categorical(field_name: str, value: str) -> int:
    """Convert categorical string to numeric value"""
    if field_name in ENCODINGS:
        return ENCODINGS[field_name].get(value, -1)  # -1 for unknown
    return int(value)


def format_currency(value: float) -> str:
    """Format value as currency"""
    if value >= 1_000_000:
        return f"${value/1_000_000:.1f}M"
    elif value >= 1_000:
        return f"${value/1_000:.1f}K"
    else:
        return f"${value:.2f}"


def format_number(value: float, decimals: int = 2) -> str:
    """Format number with thousands separator"""
    return f"{value:,.{decimals}f}"


def get_prediction_label(prediction: int) -> str:
    """Get label for prediction (0=Rejected, 1=Approved)"""
    return "✅ APPROVED" if prediction == 1 else "❌ REJECTED"


def get_prediction_color(prediction: int) -> str:
    """Get color for prediction"""
    return "#d4edda" if prediction == 1 else "#f8d7da"
