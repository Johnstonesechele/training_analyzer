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

Startup script for Training Effectiveness Analysis Tool
"""

import os
import sys
import subprocess
import time
import webbrowser
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed"""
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
        import dash
        print("✅ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def setup_database():
    """Initialize the database with sample data"""
    print("🗄️  Setting up database...")
    try:
        result = subprocess.run([sys.executable, "scripts/init_db.py"], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Database setup completed")
            return True
        else:
            print(f"❌ Database setup failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Database setup error: {e}")
        return False

def start_api_server():
    """Start the FastAPI server"""
    print("🚀 Starting API server...")
    try:
        # Start the API server in the background
        api_process = subprocess.Popen([
            sys.executable, "-m", "uvicorn", "app.main:app", 
            "--host", "0.0.0.0", "--port", "8000", "--reload"
        ])
        
        # Wait a moment for the server to start
        time.sleep(3)
        
        # Check if server is running
        import requests
        try:
            response = requests.get("http://localhost:8000/health", timeout=5)
            if response.status_code == 200:
                print("✅ API server is running at http://localhost:8000")
                print("📚 API documentation available at http://localhost:8000/docs")
                return api_process
            else:
                print("❌ API server failed to start properly")
                return None
        except requests.exceptions.RequestException:
            print("❌ API server failed to start")
            return None
            
    except Exception as e:
        print(f"❌ Error starting API server: {e}")
        return None

def start_dashboard():
    """Start the Dash dashboard"""
    print("📊 Starting dashboard...")
    try:
        # Start the dashboard in the background
        dashboard_process = subprocess.Popen([
            sys.executable, "app/dashboard.py"
        ])
        
        # Wait a moment for the dashboard to start
        time.sleep(5)
        
        # Check if dashboard is running
        import requests
        try:
            response = requests.get("http://localhost:8050", timeout=5)
            if response.status_code == 200:
                print("✅ Dashboard is running at http://localhost:8050")
                return dashboard_process
            else:
                print("❌ Dashboard failed to start properly")
                return None
        except requests.exceptions.RequestException:
            print("❌ Dashboard failed to start")
            return None
            
    except Exception as e:
        print(f"❌ Error starting dashboard: {e}")
        return None

def open_browsers():
    """Open browsers to the application"""
    print("🌐 Opening application in browser...")
    try:
        # Open API documentation
        webbrowser.open("http://localhost:8000/docs")
        time.sleep(1)
        
        # Open dashboard
        webbrowser.open("http://localhost:8050")
        
        print("✅ Browsers opened successfully")
    except Exception as e:
        print(f"⚠️  Could not open browsers automatically: {e}")
        print("Please manually open:")
        print("  - API docs: http://localhost:8000/docs")
        print("  - Dashboard: http://localhost:8050")

def main():
    """Main startup function"""
    print("🎯 Training Effectiveness Analysis Tool")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        return
    
    # Setup database
    if not setup_database():
        return
    
    # Start API server
    api_process = start_api_server()
    if not api_process:
        return
    
    # Start dashboard
    dashboard_process = start_dashboard()
    if not dashboard_process:
        print("⚠️  Dashboard failed to start, but API server is running")
    
    # Open browsers
    open_browsers()
    
    print("\n🎉 Application is ready!")
    print("=" * 50)
    print("📚 API Documentation: http://localhost:8000/docs")
    print("📊 Dashboard: http://localhost:8050")
    print("🔍 Health Check: http://localhost:8000/health")
    print("\nPress Ctrl+C to stop the application")
    
    try:
        # Keep the application running
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 Shutting down application...")
        
        # Stop processes
        if api_process:
            api_process.terminate()
            print("✅ API server stopped")
        
        if dashboard_process:
            dashboard_process.terminate()
            print("✅ Dashboard stopped")
        
        print("👋 Application stopped successfully")

if __name__ == "__main__":
    main()