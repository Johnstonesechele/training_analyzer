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

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.