# Training Analytics Tool

This tool analyzes the effectiveness of employee training programs by collecting data, computing key metrics, and producing a shareable HTML report.

## Features

* Performance improvement analysis (pre- vs post-training)
* Engagement tracking (attendance and completion rates)
* ROI calculation for training investments

## Expected Data Files

Place CSV files in a single folder and run the CLI pointing to that folder. The tool expects the following files:

| File | Required Columns |
|------|------------------|
| `performance.csv` | `employee_id`, `pre_score`, `post_score` |
| `engagement.csv` | `employee_id`, `sessions_attended`, `total_sessions`, `completion_rate` (optional) |
| `costs.csv` | `training_program_cost`, `benefit_estimate` |

## Quick Start

```bash
pip install -r requirements.txt

python -m training_analytics.cli path/to/data_folder -o my_report.html
```

The generated HTML report summarises performance, engagement, and ROI metrics.