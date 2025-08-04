# Training Effectiveness Analysis Tool - API Documentation

## Overview

The Training Effectiveness Analysis Tool provides a comprehensive API for analyzing training effectiveness through data collection, performance metrics, engagement tracking, and ROI calculations.

## Base URL

```
http://localhost:8000/api
```

## Authentication

Currently, the API does not require authentication. In production, implement proper authentication mechanisms.

## Endpoints

### Health Check

#### GET /health
Check if the application is running.

**Response:**
```json
{
  "status": "healthy"
}
```

### Dashboard Metrics

#### GET /api/dashboard/metrics
Get overall dashboard metrics including total employees, active programs, average performance, and engagement scores.

**Response:**
```json
{
  "total_employees": 5,
  "active_training_programs": 4,
  "average_performance_score": 85.2,
  "average_engagement_score": 7.8,
  "total_roi_percentage": 45.5,
  "completion_rate": 88.0
}
```

### Performance Metrics

#### GET /api/metrics/performance
Get employee performance metrics with optional filtering.

**Query Parameters:**
- `department` (optional): Filter by department
- `start_date` (optional): Start date for filtering (ISO format)
- `end_date` (optional): End date for filtering (ISO format)

**Response:**
```json
[
  {
    "employee_id": 1,
    "employee_name": "John Smith",
    "department": "Engineering",
    "average_performance": 85.5,
    "performance_trend": [82, 84, 86, 88, 85, 87],
    "improvement_rate": 6.1,
    "last_assessment_date": "2024-01-15T00:00:00"
  }
]
```

#### GET /api/metrics/performance/trends
Get performance trends over time.

**Query Parameters:**
- `employee_id` (optional): Filter by specific employee
- `department` (optional): Filter by department
- `months` (optional): Number of months to analyze (default: 12)

**Response:**
```json
{
  "labels": ["2024-01", "2024-02", "2024-03"],
  "data": [85.2, 86.1, 87.3]
}
```

### Engagement Metrics

#### GET /api/metrics/engagement
Get employee engagement metrics.

**Query Parameters:**
- `department` (optional): Filter by department
- `start_date` (optional): Start date for filtering
- `end_date` (optional): End date for filtering

**Response:**
```json
[
  {
    "employee_id": 1,
    "employee_name": "John Smith",
    "department": "Engineering",
    "overall_engagement": 8,
    "engagement_trend": [7, 8, 8, 9, 8, 8],
    "survey_count": 6,
    "last_survey_date": "2024-01-15T00:00:00"
  }
]
```

#### GET /api/metrics/engagement/trends
Get engagement trends over time.

**Query Parameters:**
- `department` (optional): Filter by department
- `months` (optional): Number of months to analyze (default: 12)

**Response:**
```json
{
  "labels": ["2024-01", "2024-02", "2024-03"],
  "data": [7.8, 8.1, 8.3]
}
```

### ROI Metrics

#### GET /api/metrics/roi
Get ROI metrics for training programs.

**Query Parameters:**
- `training_program_id` (optional): Filter by specific training program
- `start_date` (optional): Start date for filtering
- `end_date` (optional): End date for filtering

**Response:**
```json
[
  {
    "training_program_id": 1,
    "program_name": "Leadership Development",
    "total_investment": 50000,
    "total_return": 75000,
    "roi_percentage": 50.0,
    "payback_period": 8.0,
    "net_present_value": 18181.82,
    "calculation_date": "2024-01-15T00:00:00"
  }
]
```

#### POST /api/metrics/roi/calculate
Calculate ROI for a training program.

**Request Body:**
```json
{
  "training_program_id": 1,
  "cost_data": {
    "total_cost": 50000
  },
  "benefit_data": {
    "total_benefits": 75000
  }
}
```

**Response:**
```json
{
  "success": true,
  "roi_percentage": 50.0,
  "payback_period_months": 8.0,
  "net_present_value": 18181.82
}
```

### Data Collection

#### POST /api/data/collect/performance
Collect performance data for an employee.

**Request Body:**
```json
{
  "employee_id": 1,
  "productivity_score": 85.5,
  "quality_score": 92.0,
  "efficiency_score": 78.5,
  "teamwork_score": 88.0,
  "overall_score": 86.0,
  "period_start": "2024-01-01T00:00:00",
  "period_end": "2024-01-31T00:00:00",
  "notes": "Monthly performance assessment"
}
```

**Response:**
```json
{
  "success": true,
  "record_id": 123
}
```

#### POST /api/data/collect/engagement
Collect engagement survey data.

**Request Body:**
```json
{
  "employee_id": 1,
  "job_satisfaction": 8,
  "training_satisfaction": 9,
  "career_growth_satisfaction": 7,
  "work_life_balance": 8,
  "team_collaboration": 9,
  "overall_engagement": 8,
  "comments": "Quarterly engagement survey"
}
```

**Response:**
```json
{
  "success": true,
  "survey_id": 456
}
```

#### POST /api/data/collect/training-metrics
Collect training metrics data.

**Request Body:**
```json
{
  "training_program_id": 1,
  "completion_rate": 85.0,
  "average_score": 88.5,
  "satisfaction_rating": 8.5,
  "knowledge_retention_rate": 75.0,
  "skill_improvement_rate": 80.0,
  "participant_count": 25
}
```

**Response:**
```json
{
  "success": true,
  "metrics_id": 789
}
```

### Reporting

#### GET /api/reports/generate
Generate comprehensive reports.

**Query Parameters:**
- `report_type`: Type of report (performance, engagement, roi)
- `department` (optional): Filter by department
- `start_date` (optional): Start date
- `end_date` (optional): End date
- `format`: Report format (json, csv)

**Response:**
```json
{
  "success": true,
  "format": "json",
  "data": [...],
  "total_count": 25,
  "filters_applied": {
    "department": "Engineering",
    "start_date": "2024-01-01",
    "end_date": "2024-01-31"
  }
}
```

### Employee Management

#### GET /api/employees
Get all employees with optional filtering.

**Query Parameters:**
- `department` (optional): Filter by department

**Response:**
```json
[
  {
    "id": 1,
    "employee_id": "EMP001",
    "name": "John Smith",
    "email": "john.smith@company.com",
    "department": "Engineering",
    "position": "Senior Developer",
    "hire_date": "2023-01-15T00:00:00"
  }
]
```

#### GET /api/training-programs
Get all training programs.

**Query Parameters:**
- `active_only` (optional): Show only active programs (default: true)

**Response:**
```json
[
  {
    "id": 1,
    "name": "Leadership Development",
    "description": "Comprehensive leadership training program",
    "category": "Leadership",
    "duration_hours": 40.0,
    "cost_per_participant": 2500.0,
    "is_active": true
  }
]
```

## Error Handling

The API returns appropriate HTTP status codes:

- `200 OK`: Request successful
- `400 Bad Request`: Invalid request parameters
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Server error

Error responses include a message:

```json
{
  "detail": "Error message describing the issue"
}
```

## Data Validation

### Performance Scores
- All scores must be between 0 and 100
- Overall score is calculated as average of individual scores

### Engagement Ratings
- All ratings must be between 1 and 10
- Overall engagement is calculated as average of individual ratings

### Training Metrics
- All percentages must be between 0 and 100
- Participant count must be positive integer

## Rate Limiting

Currently, no rate limiting is implemented. In production, implement appropriate rate limiting based on your requirements.

## CORS

The API supports CORS for cross-origin requests. All origins are currently allowed for development purposes.

## Examples

### Python Example

```python
import requests
import json

# Get dashboard metrics
response = requests.get("http://localhost:8000/api/dashboard/metrics")
metrics = response.json()
print(f"Total employees: {metrics['total_employees']}")

# Collect performance data
performance_data = {
    "employee_id": 1,
    "productivity_score": 85.5,
    "quality_score": 92.0,
    "efficiency_score": 78.5,
    "teamwork_score": 88.0,
    "overall_score": 86.0,
    "period_start": "2024-01-01T00:00:00",
    "period_end": "2024-01-31T00:00:00"
}

response = requests.post(
    "http://localhost:8000/api/data/collect/performance",
    json=performance_data
)
print(f"Performance data collected: {response.json()}")
```

### cURL Example

```bash
# Get performance metrics
curl -X GET "http://localhost:8000/api/metrics/performance?department=Engineering"

# Calculate ROI
curl -X POST "http://localhost:8000/api/metrics/roi/calculate" \
  -H "Content-Type: application/json" \
  -d '{
    "training_program_id": 1,
    "cost_data": {"total_cost": 50000},
    "benefit_data": {"total_benefits": 75000}
  }'
```

## Dashboard

Access the interactive dashboard at:
```
http://localhost:8000/dashboard
```

The dashboard provides real-time visualization of:
- Performance trends
- Engagement metrics
- ROI analysis
- Training completion rates
- Employee performance details

## Support

For questions or issues, please refer to the project documentation or create an issue in the project repository.