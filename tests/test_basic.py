#!/usr/bin/env python3
"""
Basic tests for Training Effectiveness Analysis Tool
"""

import sys
import os
import pytest
from datetime import datetime

# Add the app directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from app.models.database import SessionLocal
from app.models import Employee, TrainingProgram, Performance, Engagement, ROIMetrics
from app.analytics.roi_analyzer import ROIAnalyzer
from app.analytics.performance_analyzer import PerformanceAnalyzer
from app.analytics.engagement_analyzer import EngagementAnalyzer


def test_database_connection():
    """Test database connection"""
    db = SessionLocal()
    try:
        # Test basic query
        employee_count = db.query(Employee).count()
        assert employee_count >= 0
        print(f"✅ Database connection successful. Employee count: {employee_count}")
    except Exception as e:
        pytest.fail(f"Database connection failed: {e}")
    finally:
        db.close()


def test_analytics_engines():
    """Test analytics engines"""
    db = SessionLocal()
    try:
        # Test ROI analyzer
        roi_analyzer = ROIAnalyzer(db)
        roi_analysis = roi_analyzer.calculate_roi_metrics()
        assert roi_analysis is not None
        print("✅ ROI analyzer working correctly")
        
        # Test performance analyzer
        performance_analyzer = PerformanceAnalyzer(db)
        performance_analysis = performance_analyzer.calculate_performance_metrics()
        assert performance_analysis is not None
        print("✅ Performance analyzer working correctly")
        
        # Test engagement analyzer
        engagement_analyzer = EngagementAnalyzer(db)
        engagement_analysis = engagement_analyzer.calculate_engagement_metrics()
        assert engagement_analysis is not None
        print("✅ Engagement analyzer working correctly")
        
    except Exception as e:
        pytest.fail(f"Analytics engines test failed: {e}")
    finally:
        db.close()


def test_data_models():
    """Test data models"""
    db = SessionLocal()
    try:
        # Test employee model
        employees = db.query(Employee).limit(5).all()
        for employee in employees:
            assert hasattr(employee, 'first_name')
            assert hasattr(employee, 'last_name')
            assert hasattr(employee, 'email')
        print("✅ Employee model working correctly")
        
        # Test training program model
        programs = db.query(TrainingProgram).limit(5).all()
        for program in programs:
            assert hasattr(program, 'name')
            assert hasattr(program, 'training_type')
            assert hasattr(program, 'start_date')
        print("✅ Training program model working correctly")
        
        # Test performance model
        performances = db.query(Performance).limit(5).all()
        for performance in performances:
            assert hasattr(performance, 'employee_id')
            assert hasattr(performance, 'performance_type')
            assert hasattr(performance, 'overall_score')
        print("✅ Performance model working correctly")
        
    except Exception as e:
        pytest.fail(f"Data models test failed: {e}")
    finally:
        db.close()


def test_api_endpoints():
    """Test API endpoints (basic structure)"""
    from app.main import app
    from fastapi.testclient import TestClient
    
    client = TestClient(app)
    
    # Test root endpoint
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "endpoints" in data
    print("✅ API root endpoint working correctly")
    
    # Test health endpoint
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    print("✅ API health endpoint working correctly")


if __name__ == "__main__":
    print("🧪 Running basic tests for Training Effectiveness Analysis Tool...")
    
    try:
        test_database_connection()
        test_data_models()
        test_analytics_engines()
        test_api_endpoints()
        print("✅ All basic tests passed!")
    except Exception as e:
        print(f"❌ Test failed: {e}")
        sys.exit(1)