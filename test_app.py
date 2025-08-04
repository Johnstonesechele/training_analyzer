#!/usr/bin/env python3
"""
Test script for Training Effectiveness Analysis Tool
Demonstrates key features and API endpoints
"""

import requests
import json
from datetime import datetime, timedelta
import time

# Configuration
BASE_URL = "http://localhost:8000"
API_BASE = f"{BASE_URL}/api"

def test_health_check():
    """Test the health check endpoint"""
    print("🔍 Testing health check...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            print("✅ Health check passed")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the application. Make sure it's running on localhost:8000")
        return False

def test_dashboard_metrics():
    """Test dashboard metrics endpoint"""
    print("\n📊 Testing dashboard metrics...")
    try:
        response = requests.get(f"{API_BASE}/dashboard/metrics")
        if response.status_code == 200:
            data = response.json()
            print("✅ Dashboard metrics retrieved successfully")
            print(f"   Total Employees: {data['total_employees']}")
            print(f"   Active Programs: {data['active_training_programs']}")
            print(f"   Avg Performance: {data['average_performance_score']:.1f}%")
            print(f"   Avg Engagement: {data['average_engagement_score']:.1f}/10")
            return True
        else:
            print(f"❌ Dashboard metrics failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error getting dashboard metrics: {e}")
        return False

def test_performance_metrics():
    """Test performance metrics endpoint"""
    print("\n📈 Testing performance metrics...")
    try:
        response = requests.get(f"{API_BASE}/metrics/performance")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Performance metrics retrieved: {len(data)} records")
            if data:
                print(f"   Sample employee: {data[0]['employee_name']}")
                print(f"   Department: {data[0]['department']}")
                print(f"   Performance: {data[0]['average_performance']:.1f}%")
            return True
        else:
            print(f"❌ Performance metrics failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error getting performance metrics: {e}")
        return False

def test_engagement_metrics():
    """Test engagement metrics endpoint"""
    print("\n😊 Testing engagement metrics...")
    try:
        response = requests.get(f"{API_BASE}/metrics/engagement")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Engagement metrics retrieved: {len(data)} records")
            if data:
                print(f"   Sample employee: {data[0]['employee_name']}")
                print(f"   Engagement: {data[0]['overall_engagement']}/10")
                print(f"   Survey count: {data[0]['survey_count']}")
            return True
        else:
            print(f"❌ Engagement metrics failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error getting engagement metrics: {e}")
        return False

def test_roi_metrics():
    """Test ROI metrics endpoint"""
    print("\n💰 Testing ROI metrics...")
    try:
        response = requests.get(f"{API_BASE}/metrics/roi")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ ROI metrics retrieved: {len(data)} records")
            if data:
                print(f"   Sample program: {data[0]['program_name']}")
                print(f"   ROI: {data[0]['roi_percentage']:.1f}%")
                print(f"   Payback period: {data[0]['payback_period']:.1f} months")
            return True
        else:
            print(f"❌ ROI metrics failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error getting ROI metrics: {e}")
        return False

def test_data_collection():
    """Test data collection endpoints"""
    print("\n📝 Testing data collection...")
    
    # Test performance data collection
    try:
        performance_data = {
            "employee_id": 1,
            "productivity_score": 85.5,
            "quality_score": 92.0,
            "efficiency_score": 78.5,
            "teamwork_score": 88.0,
            "overall_score": 86.0,
            "period_start": datetime.now() - timedelta(days=30),
            "period_end": datetime.now(),
            "notes": "Test performance record"
        }
        
        response = requests.post(f"{API_BASE}/data/collect/performance", json=performance_data)
        if response.status_code == 200:
            print("✅ Performance data collected successfully")
        else:
            print(f"❌ Performance data collection failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error collecting performance data: {e}")
        return False
    
    # Test engagement data collection
    try:
        engagement_data = {
            "employee_id": 1,
            "job_satisfaction": 8,
            "training_satisfaction": 9,
            "career_growth_satisfaction": 7,
            "work_life_balance": 8,
            "team_collaboration": 9,
            "overall_engagement": 8,
            "comments": "Test engagement survey"
        }
        
        response = requests.post(f"{API_BASE}/data/collect/engagement", json=engagement_data)
        if response.status_code == 200:
            print("✅ Engagement data collected successfully")
        else:
            print(f"❌ Engagement data collection failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error collecting engagement data: {e}")
        return False
    
    return True

def test_report_generation():
    """Test report generation endpoint"""
    print("\n📋 Testing report generation...")
    try:
        response = requests.get(
            f"{API_BASE}/reports/generate",
            params={
                "report_type": "performance",
                "format": "json"
            }
        )
        if response.status_code == 200:
            data = response.json()
            print("✅ Report generated successfully")
            print(f"   Total records: {data['total_count']}")
            print(f"   Format: {data['format']}")
            return True
        else:
            print(f"❌ Report generation failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error generating report: {e}")
        return False

def test_roi_calculation():
    """Test ROI calculation endpoint"""
    print("\n🧮 Testing ROI calculation...")
    try:
        cost_data = {"total_cost": 50000}
        benefit_data = {"total_benefits": 75000}
        
        response = requests.post(
            f"{API_BASE}/metrics/roi/calculate",
            json={
                "training_program_id": 1,
                "cost_data": cost_data,
                "benefit_data": benefit_data
            }
        )
        if response.status_code == 200:
            data = response.json()
            print("✅ ROI calculation completed successfully")
            print(f"   ROI: {data['roi_percentage']:.1f}%")
            print(f"   Payback period: {data['payback_period_months']:.1f} months")
            print(f"   NPV: ${data['net_present_value']:.2f}")
            return True
        else:
            print(f"❌ ROI calculation failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error calculating ROI: {e}")
        return False

def test_trends():
    """Test trend analysis endpoints"""
    print("\n📈 Testing trend analysis...")
    
    # Test performance trends
    try:
        response = requests.get(f"{API_BASE}/metrics/performance/trends")
        if response.status_code == 200:
            data = response.json()
            print("✅ Performance trends retrieved")
            print(f"   Data points: {len(data['data'])}")
        else:
            print(f"❌ Performance trends failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error getting performance trends: {e}")
    
    # Test engagement trends
    try:
        response = requests.get(f"{API_BASE}/metrics/engagement/trends")
        if response.status_code == 200:
            data = response.json()
            print("✅ Engagement trends retrieved")
            print(f"   Data points: {len(data['data'])}")
        else:
            print(f"❌ Engagement trends failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error getting engagement trends: {e}")

def main():
    """Main test function"""
    print("🧪 Training Effectiveness Analysis Tool - Test Suite")
    print("=" * 60)
    
    # Check if application is running
    if not test_health_check():
        print("\n❌ Application is not running. Please start it with: python main.py")
        return
    
    # Run all tests
    tests = [
        test_dashboard_metrics,
        test_performance_metrics,
        test_engagement_metrics,
        test_roi_metrics,
        test_data_collection,
        test_report_generation,
        test_roi_calculation,
        test_trends
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"❌ Test failed with exception: {e}")
    
    print("\n" + "=" * 60)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The application is working correctly.")
    else:
        print("⚠️  Some tests failed. Check the application logs for details.")
    
    print("\n🌐 Access the application:")
    print(f"   API Documentation: {BASE_URL}/docs")
    print(f"   Dashboard: {BASE_URL}/dashboard")
    print(f"   Health Check: {BASE_URL}/health")

if __name__ == "__main__":
    main()