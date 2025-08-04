#!/usr/bin/env python3
"""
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