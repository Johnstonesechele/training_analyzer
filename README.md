# Training Effectiveness Analysis Tool

A comprehensive tool for analyzing training effectiveness through data collection, performance metrics, engagement tracking, and ROI calculation.

## Features

- **Employee Performance Tracking**: Monitor individual and team performance metrics
- **Engagement Analysis**: Track employee engagement levels and participation rates
- **ROI Calculation**: Measure return on investment for training programs
- **Interactive Dashboard**: Real-time visualization of training effectiveness
- **Data Collection**: Automated data gathering from multiple sources
- **Reporting**: Generate comprehensive reports and insights

## Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your database and API configurations
```

3. Initialize the database:
```bash
python scripts/init_db.py
```

4. Start the application:
```bash
python main.py
```

5. Access the dashboard at `http://localhost:8000`

## Project Structure

```
├── app/
│   ├── api/                 # REST API endpoints
│   ├── core/               # Core functionality and config
│   ├── models/             # Database models
│   ├── services/           # Business logic
│   ├── utils/              # Utility functions
│   └── dashboard/          # Dashboard components
├── data/                   # Sample data and migrations
├── scripts/                # Database and setup scripts
├── tests/                  # Test files
└── main.py                 # Application entry point
```

## API Endpoints

- `GET /api/metrics/performance` - Employee performance data
- `GET /api/metrics/engagement` - Engagement metrics
- `GET /api/metrics/roi` - ROI calculations
- `POST /api/data/collect` - Collect new training data
- `GET /api/reports/generate` - Generate reports

## Dashboard Features

- Real-time performance tracking
- Interactive charts and graphs
- ROI visualization
- Engagement heatmaps
- Training program comparison
- Export capabilities

## License

MIT License - see LICENSE file for details.