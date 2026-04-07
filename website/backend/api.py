"""
Main Flask Application Entry Point
Runs the Loan Approval Prediction API
"""

from app_factory import create_app
import os
from dotenv import load_dotenv

load_dotenv()

app = create_app()

if __name__ == '__main__':
    host = os.getenv('FLASK_HOST', '127.0.0.1')
    port = int(os.getenv('FLASK_PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    print("\n" + "="*70)
    print("🚀 LOAN APPROVAL PREDICTION API")
    print("="*70)
    print(f"\n✓ Server running on: http://{host}:{port}")
    print(f"✓ Frontend (React): http://localhost:3000")
    print(f"✓ Debug mode: {debug}")
    print("\n" + "="*70 + "\n")
    
    # Run Flask app
    app.run(host=host, port=port, debug=debug)
