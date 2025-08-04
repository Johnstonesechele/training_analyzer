import dash
from dash import dcc, html, Input, Output, callback
import dash_bootstrap_components as dbc
import plotly.graph_objs as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import requests
import json

def create_dashboard():
    """Create the main dashboard application"""
    
    app = dash.Dash(
        __name__,
        external_stylesheets=[dbc.themes.BOOTSTRAP],
        url_base_pathname='/dashboard/'
    )
    
    # Dashboard layout
    app.layout = dbc.Container([
        # Header
        dbc.Row([
            dbc.Col([
                html.H1("Training Effectiveness Dashboard", 
                        className="text-center mb-4 text-primary"),
                html.Hr()
            ])
        ]),
        
        # Key Metrics Cards
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H4("Total Employees", className="card-title"),
                        html.H2(id="total-employees", className="text-primary")
                    ])
                ])
            ], width=3),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H4("Active Programs", className="card-title"),
                        html.H2(id="active-programs", className="text-success")
                    ])
                ])
            ], width=3),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H4("Avg Performance", className="card-title"),
                        html.H2(id="avg-performance", className="text-info")
                    ])
                ])
            ], width=3),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H4("Avg Engagement", className="card-title"),
                        html.H2(id="avg-engagement", className="text-warning")
                    ])
                ])
            ], width=3)
        ], className="mb-4"),
        
        # Filters
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H5("Filters", className="card-title"),
                        dbc.Row([
                            dbc.Col([
                                html.Label("Department"),
                                dcc.Dropdown(
                                    id="department-filter",
                                    options=[
                                        {"label": "All Departments", "value": "all"},
                                        {"label": "Engineering", "value": "Engineering"},
                                        {"label": "Sales", "value": "Sales"},
                                        {"label": "Marketing", "value": "Marketing"},
                                        {"label": "HR", "value": "HR"}
                                    ],
                                    value="all"
                                )
                            ], width=6),
                            dbc.Col([
                                html.Label("Date Range"),
                                dcc.DatePickerRange(
                                    id="date-range",
                                    start_date=(datetime.now() - timedelta(days=90)).date(),
                                    end_date=datetime.now().date()
                                )
                            ], width=6)
                        ])
                    ])
                ])
            ])
        ], className="mb-4"),
        
        # Charts Row 1
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H5("Performance Trends", className="card-title"),
                        dcc.Graph(id="performance-trend-chart")
                    ])
                ])
            ], width=6),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H5("Engagement Trends", className="card-title"),
                        dcc.Graph(id="engagement-trend-chart")
                    ])
                ])
            ], width=6)
        ], className="mb-4"),
        
        # Charts Row 2
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H5("ROI Analysis", className="card-title"),
                        dcc.Graph(id="roi-chart")
                    ])
                ])
            ], width=6),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H5("Training Completion Rates", className="card-title"),
                        dcc.Graph(id="completion-rate-chart")
                    ])
                ])
            ], width=6)
        ], className="mb-4"),
        
        # Detailed Metrics Table
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H5("Employee Performance Details", className="card-title"),
                        html.Div(id="performance-table")
                    ])
                ])
            ])
        ]),
        
        # Refresh interval
        dcc.Interval(
            id='interval-component',
            interval=30*1000,  # 30 seconds
            n_intervals=0
        )
        
    ], fluid=True)
    
    # Callbacks
    @app.callback(
        [Output("total-employees", "children"),
         Output("active-programs", "children"),
         Output("avg-performance", "children"),
         Output("avg-engagement", "children")],
        [Input("interval-component", "n_intervals")]
    )
    def update_metrics(n):
        """Update dashboard metrics"""
        try:
            response = requests.get("http://localhost:8000/api/dashboard/metrics")
            if response.status_code == 200:
                data = response.json()
                return [
                    f"{data['total_employees']}",
                    f"{data['active_training_programs']}",
                    f"{data['average_performance_score']:.1f}%",
                    f"{data['average_engagement_score']:.1f}/10"
                ]
        except:
            pass
        return ["0", "0", "0%", "0/10"]
    
    @app.callback(
        Output("performance-trend-chart", "figure"),
        [Input("department-filter", "value"),
         Input("date-range", "start_date"),
         Input("date-range", "end_date")]
    )
    def update_performance_trend(department, start_date, end_date):
        """Update performance trend chart"""
        try:
            params = {}
            if department != "all":
                params["department"] = department
            
            response = requests.get("http://localhost:8000/api/metrics/performance/trends", params=params)
            if response.status_code == 200:
                data = response.json()
                
                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    x=data['labels'],
                    y=data['data'],
                    mode='lines+markers',
                    name='Performance Score',
                    line=dict(color='#007bff', width=3),
                    marker=dict(size=8)
                ))
                
                fig.update_layout(
                    title="Performance Trends Over Time",
                    xaxis_title="Month",
                    yaxis_title="Average Performance Score",
                    height=400,
                    showlegend=False
                )
                
                return fig
        except:
            pass
        
        # Return empty chart if no data
        return go.Figure()
    
    @app.callback(
        Output("engagement-trend-chart", "figure"),
        [Input("department-filter", "value"),
         Input("date-range", "start_date"),
         Input("date-range", "end_date")]
    )
    def update_engagement_trend(department, start_date, end_date):
        """Update engagement trend chart"""
        try:
            params = {}
            if department != "all":
                params["department"] = department
            
            response = requests.get("http://localhost:8000/api/metrics/engagement/trends", params=params)
            if response.status_code == 200:
                data = response.json()
                
                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    x=data['labels'],
                    y=data['data'],
                    mode='lines+markers',
                    name='Engagement Score',
                    line=dict(color='#ffc107', width=3),
                    marker=dict(size=8)
                ))
                
                fig.update_layout(
                    title="Engagement Trends Over Time",
                    xaxis_title="Month",
                    yaxis_title="Average Engagement Score",
                    height=400,
                    showlegend=False
                )
                
                return fig
        except:
            pass
        
        return go.Figure()
    
    @app.callback(
        Output("roi-chart", "figure"),
        [Input("interval-component", "n_intervals")]
    )
    def update_roi_chart(n):
        """Update ROI chart"""
        try:
            response = requests.get("http://localhost:8000/api/metrics/roi")
            if response.status_code == 200:
                data = response.json()
                
                if data:
                    programs = [item['program_name'] for item in data]
                    roi_values = [item['roi_percentage'] for item in data]
                    
                    fig = go.Figure(data=[
                        go.Bar(
                            x=programs,
                            y=roi_values,
                            marker_color=['#28a745' if x > 0 else '#dc3545' for x in roi_values]
                        )
                    ])
                    
                    fig.update_layout(
                        title="ROI by Training Program",
                        xaxis_title="Training Program",
                        yaxis_title="ROI Percentage",
                        height=400,
                        showlegend=False
                    )
                    
                    return fig
        except:
            pass
        
        return go.Figure()
    
    @app.callback(
        Output("completion-rate-chart", "figure"),
        [Input("interval-component", "n_intervals")]
    )
    def update_completion_chart(n):
        """Update completion rate chart"""
        # Sample data - in real app, this would come from API
        programs = ["Leadership Training", "Technical Skills", "Soft Skills", "Compliance"]
        completion_rates = [85, 92, 78, 95]
        
        fig = go.Figure(data=[
            go.Bar(
                x=programs,
                y=completion_rates,
                marker_color='#17a2b8'
            )
        ])
        
        fig.update_layout(
            title="Training Completion Rates",
            xaxis_title="Training Program",
            yaxis_title="Completion Rate (%)",
            height=400,
            showlegend=False
        )
        
        return fig
    
    @app.callback(
        Output("performance-table", "children"),
        [Input("department-filter", "value"),
         Input("interval-component", "n_intervals")]
    )
    def update_performance_table(department, n):
        """Update performance table"""
        try:
            params = {}
            if department != "all":
                params["department"] = department
            
            response = requests.get("http://localhost:8000/api/metrics/performance", params=params)
            if response.status_code == 200:
                data = response.json()
                
                if data:
                    table_data = []
                    for item in data[:10]:  # Show top 10
                        table_data.append(
                            html.Tr([
                                html.Td(item['employee_name']),
                                html.Td(item['department']),
                                html.Td(f"{item['average_performance']:.1f}%"),
                                html.Td(f"{item['improvement_rate']:.1f}%")
                            ])
                        )
                    
                    return dbc.Table([
                        html.Thead([
                            html.Tr([
                                html.Th("Employee"),
                                html.Th("Department"),
                                html.Th("Performance"),
                                html.Th("Improvement")
                            ])
                        ]),
                        html.Tbody(table_data)
                    ], striped=True, bordered=True, hover=True)
        except:
            pass
        
        return html.P("No data available")
    
    return app.server

if __name__ == "__main__":
    app = create_dashboard()
    app.run_server(debug=True, port=8050)