#!/usr/bin/env python3
"""
Training Effectiveness Analysis Tool - Startup Script

This script starts the FastAPI application with sample data generation option.
"""

import argparse
import sys
import os
import subprocess

def generate_sample_data():
    """Generate sample data for the application"""
    print("🚀 Generating sample data...")
    try:
        from sample_data.generate_sample_data import main as generate_data
        generate_data()
        print("✅ Sample data generated successfully!")
        return True
    except Exception as e:
        print(f"❌ Error generating sample data: {e}")
        return False

def start_application(host="0.0.0.0", port=8000, reload=True):
    """Start the FastAPI application"""
    print(f"🌟 Starting Training Effectiveness Analysis Tool...")
    print(f"📍 Server will be available at: http://{host}:{port}")
    print(f"📚 API Documentation: http://{host}:{port}/api/docs")
    print(f"🎯 Dashboard: http://{host}:{port}")
    
    try:
        import uvicorn
        uvicorn.run(
            "app.main:app",
            host=host,
            port=port,
            reload=reload,
            log_level="info"
        )
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Error starting application: {e}")

def check_dependencies():
    """Check if all required dependencies are installed"""
    try:
        import fastapi
        import uvicorn
        import sqlalchemy
        import pandas
        import numpy
        import plotly
        import faker
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("💡 Please install dependencies with: pip install -r requirements.txt")
        return False

def main():
    parser = argparse.ArgumentParser(
        description="Training Effectiveness Analysis Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run.py                    # Start with existing data
  python run.py --sample-data      # Generate sample data and start
  python run.py --port 3000        # Start on port 3000
  python run.py --no-reload        # Start without auto-reload
        """
    )
    
    parser.add_argument(
        "--sample-data",
        action="store_true",
        help="Generate sample data before starting the application"
    )
    
    parser.add_argument(
        "--host",
        default="0.0.0.0",
        help="Host to bind the server to (default: 0.0.0.0)"
    )
    
    parser.add_argument(
        "--port",
        type=int,
        default=8000,
        help="Port to bind the server to (default: 8000)"
    )
    
    parser.add_argument(
        "--no-reload",
        action="store_true",
        help="Disable auto-reload in development mode"
    )
    
    parser.add_argument(
        "--check-deps",
        action="store_true",
        help="Check if all dependencies are installed"
    )
    
    args = parser.parse_args()
    
    # Check dependencies if requested
    if args.check_deps:
        if check_dependencies():
            print("✅ All dependencies are installed!")
        sys.exit(0)
    
    # Check dependencies before starting
    if not check_dependencies():
        sys.exit(1)
    
    # Generate sample data if requested
    if args.sample_data:
        if not generate_sample_data():
            print("❌ Failed to generate sample data. Exiting.")
            sys.exit(1)
        print()  # Add blank line before starting server
    
    # Start the application
    start_application(
        host=args.host,
        port=args.port,
        reload=not args.no_reload
    )

if __name__ == "__main__":
    main()