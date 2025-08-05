# Training Effectiveness Analysis Tool


A comprehensive tool for analyzing training program effectiveness through data collection, performance tracking, and ROI reporting.

## Features

- **Employee Performance Tracking**: Monitor pre/post training performance metrics
- **Engagement Level Analysis**: Track participation, completion rates, and satisfaction scores
- **ROI Calculation**: Calculate return on investment for training programs
- **Comprehensive Reporting**: Generate detailed reports with visualizations
- **Web Dashboard**: User-friendly interface for managing training data and viewing reports
- **REST API**: Full API for integration with existing systems

## Key Metrics Tracked

### Performance Metrics
- Pre-training and post-training assessment scores
- Skill improvement percentages
- Performance ratings over time
- Goal achievement rates

### Engagement Metrics
- Training completion rates
- Participation levels
- Satisfaction scores
- Time spent in training
- Module engagement rates

### ROI Metrics
- Training costs vs. performance improvements
- Productivity gains
- Employee retention impact
- Revenue impact from improved performance

## Installation

1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your database credentials
```

4. Initialize the database:
```bash
python -c "from app.database import init_db; init_db()"
```

5. Run the application:
```bash
uvicorn app.main:app --reload
```

## Usage

### Web Dashboard
Access the web dashboard at `http://localhost:8000` to:
- View training effectiveness reports
- Manage employee and training program data
- Generate custom reports
- Export data and visualizations

### API Endpoints
- `/api/employees/` - Employee management
- `/api/training-programs/` - Training program management
- `/api/assessments/` - Assessment data
- `/api/reports/` - Report generation
- `/api/analytics/` - Analytics and metrics

## Project Structure

```
├── app/
│   ├── main.py              # FastAPI application
│   ├── database.py          # Database configuration
│   ├── models/              # Data models
│   ├── api/                 # API endpoints
│   ├── analytics/           # Analytics engine
│   ├── reports/             # Report generation
│   └── templates/           # HTML templates
├── static/                  # CSS, JS, images
├── tests/                   # Test files
└── sample_data/             # Sample data for testing
```
=======
A comprehensive tool for analyzing training effectiveness through data collection, analysis, and reporting. This tool provides insights into employee performance, engagement levels, and ROI for training programs.

## Features

### 📊 Data Collection
- Employee performance metrics tracking
- Training program data collection
- Engagement level monitoring
- ROI calculation and tracking

### 📈 Analysis Engine
- Performance trend analysis
- Training effectiveness evaluation
- Engagement correlation analysis
- ROI calculation and forecasting

### 📋 Reporting Dashboard
- Interactive visualizations
- Performance metrics dashboard
- ROI reports
- Engagement analytics

## Quick Start

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up Environment**
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```

3. **Initialize Database**
   ```bash
   python scripts/init_db.py
   ```

4. **Run the Application**
   ```bash
   # Start the API server
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   
   # Start the dashboard (in another terminal)
   python app/dashboard.py
   ```

5. **Access the Application**
   - API Documentation: http://localhost:8000/docs
   - Dashboard: http://localhost:8050

## Project Structure

```
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application
│   ├── dashboard.py            # Dash dashboard
│   ├── models/                 # Database models
│   ├── schemas/                # Pydantic schemas
│   ├── api/                    # API routes
│   ├── services/               # Business logic
│   ├── utils/                  # Utility functions
│   └── analytics/              # Analysis modules
├── scripts/
│   └── init_db.py             # Database initialization
├── tests/                      # Test files
├── requirements.txt
└── README.md
```

## API Endpoints

### Training Programs
- `GET /api/training-programs` - List all training programs
- `POST /api/training-programs` - Create new training program
- `GET /api/training-programs/{id}` - Get specific training program
- `PUT /api/training-programs/{id}` - Update training program
- `DELETE /api/training-programs/{id}` - Delete training program

### Employee Performance
- `GET /api/employees` - List all employees
- `POST /api/employees` - Add new employee
- `GET /api/employees/{id}/performance` - Get employee performance
- `POST /api/employees/{id}/performance` - Record performance data

### Analytics
- `GET /api/analytics/roi` - Get ROI analysis
- `GET /api/analytics/engagement` - Get engagement analysis
- `GET /api/analytics/performance` - Get performance analysis
- `GET /api/analytics/reports` - Generate comprehensive reports

## Metrics Tracked

### Performance Metrics
- Pre-training vs post-training performance
- Skill improvement rates
- Productivity gains
- Quality metrics

### Engagement Metrics
- Training completion rates
- Participation levels
- Feedback scores
- Time spent in training

### ROI Metrics
- Training costs vs performance gains
- Time to competency
- Retention impact
- Business impact measurement


## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

MIT License - see LICENSE file for details

