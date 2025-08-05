import dash
from dash import dcc, html, Input, Output, callback
import dash_bootstrap_components as dbc
import plotly.graph_objs as go
import plotly.express as px
import pandas as pd
import requests
from datetime import datetime, timedelta
import json

# Initialize Dash app
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
app.title = "Training Effectiveness Dashboard"

# Sample data for demonstration
def get_sample_data():
    """Generate sample data for the dashboard"""
    return {
        "roi_analysis": {
            "total_investment": 150000,
            "total_return": 275000,
            "roi_percentage": 183.3,
            "payback_period_months": 6.5,
            "participants_count": 125,
            "training_programs_analyzed": 15
        },
        "performance_analysis": {
            "average_pre_training_score": 72.5,
            "average_post_training_score": 87.3,
            "average_improvement": 14.8,
            "skill_improvement_rate": 89.2,
            "productivity_gain_percentage": 18.5,
            "certification_rate": 85.7
        },
        "engagement_analysis": {
            "average_participation_rate": 88.5,
            "average_satisfaction_score": 4.3,
            "average_completion_rate": 92.1,
            "time_spent_training_hours": 45.2,
            "would_recommend_percentage": 87.3,
            "found_valuable_percentage": 91.2
        }
    }

# Layout
app.layout = dbc.Container([
    dbc.Row([
        dbc.Col([
            html.H1("Training Effectiveness Dashboard", className="text-center mb-4"),
            html.Hr()
        ])
    ]),
    
    # Key Metrics Row
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("ROI", className="card-title"),
                    html.H2(f"{get_sample_data()['roi_analysis']['roi_percentage']:.1f}%", className="text-success"),
                    html.P("Return on Investment", className="card-text")
                ])
            ])
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("Performance Improvement", className="card-title"),
                    html.H2(f"{get_sample_data()['performance_analysis']['average_improvement']:.1f}%", className="text-primary"),
                    html.P("Average Score Improvement", className="card-text")
                ])
            ])
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("Engagement Rate", className="card-title"),
                    html.H2(f"{get_sample_data()['engagement_analysis']['average_participation_rate']:.1f}%", className="text-info"),
                    html.P("Average Participation", className="card-text")
                ])
            ])
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("Participants", className="card-title"),
                    html.H2(f"{get_sample_data()['roi_analysis']['participants_count']}", className="text-warning"),
                    html.P("Total Trained", className="card-text")
                ])
            ])
        ], width=3)
    ], className="mb-4"),
    
    # Charts Row
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardHeader("ROI Analysis"),
                dbc.CardBody([
                    dcc.Graph(
                        id='roi-chart',
                        figure=go.Figure(data=[
                            go.Bar(
                                x=['Investment', 'Return'],
                                y=[get_sample_data()['roi_analysis']['total_investment'], 
                                   get_sample_data()['roi_analysis']['total_return']],
                                marker_color=['#ff6b6b', '#51cf66']
                            )
                        ], layout=go.Layout(
                            title="Investment vs Return",
                            yaxis_title="Amount ($)",
                            showlegend=False
                        ))
                    )
                ])
            ])
        ], width=6),
        dbc.Col([
            dbc.Card([
                dbc.CardHeader("Performance Trends"),
                dbc.CardBody([
                    dcc.Graph(
                        id='performance-chart',
                        figure=go.Figure(data=[
                            go.Bar(
                                x=['Pre-Training', 'Post-Training'],
                                y=[get_sample_data()['performance_analysis']['average_pre_training_score'],
                                   get_sample_data()['performance_analysis']['average_post_training_score']],
                                marker_color=['#ffd43b', '#74c0fc']
                            )
                        ], layout=go.Layout(
                            title="Average Performance Scores",
                            yaxis_title="Score (%)",
                            showlegend=False
                        ))
                    )
                ])
            ])
        ], width=6)
    ], className="mb-4"),
    
    # Engagement and Satisfaction Row
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardHeader("Engagement Metrics"),
                dbc.CardBody([
                    dcc.Graph(
                        id='engagement-chart',
                        figure=go.Figure(data=[
                            go.Indicator(
                                mode="gauge+number+delta",
                                value=get_sample_data()['engagement_analysis']['average_satisfaction_score'],
                                domain={'x': [0, 1], 'y': [0, 1]},
                                title={'text': "Satisfaction Score"},
                                delta={'reference': 4.0},
                                gauge={
                                    'axis': {'range': [None, 5]},
                                    'bar': {'color': "darkblue"},
                                    'steps': [
                                        {'range': [0, 3], 'color': "lightgray"},
                                        {'range': [3, 4], 'color': "yellow"},
                                        {'range': [4, 5], 'color': "green"}
                                    ],
                                    'threshold': {
                                        'line': {'color': "red", 'width': 4},
                                        'thickness': 0.75,
                                        'value': 4.5
                                    }
                                }
                            )
                        ])
                    )
                ])
            ])
        ], width=6),
        dbc.Col([
            dbc.Card([
                dbc.CardHeader("Training Program Effectiveness"),
                dbc.CardBody([
                    dcc.Graph(
                        id='program-effectiveness-chart',
                        figure=go.Figure(data=[
                            go.Pie(
                                labels=['Online', 'In-Person', 'Hybrid', 'Workshop', 'Certification'],
                                values=[82.5, 88.3, 85.7, 90.1, 92.4],
                                hole=0.4
                            )
                        ], layout=go.Layout(
                            title="Effectiveness by Training Type",
                            showlegend=True
                        ))
                    )
                ])
            ])
        ], width=6)
    ], className="mb-4"),
    
    # Detailed Metrics Row
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardHeader("Key Performance Indicators"),
                dbc.CardBody([
                    html.Div([
                        html.P(f"• Certification Rate: {get_sample_data()['performance_analysis']['certification_rate']:.1f}%"),
                        html.P(f"• Productivity Gain: {get_sample_data()['performance_analysis']['productivity_gain_percentage']:.1f}%"),
                        html.P(f"• Completion Rate: {get_sample_data()['engagement_analysis']['average_completion_rate']:.1f}%"),
                        html.P(f"• Would Recommend: {get_sample_data()['engagement_analysis']['would_recommend_percentage']:.1f}%"),
                        html.P(f"• Payback Period: {get_sample_data()['roi_analysis']['payback_period_months']:.1f} months"),
                        html.P(f"• Time to Competency: 45.5 days")
                    ])
                ])
            ])
        ], width=6),
        dbc.Col([
            dbc.Card([
                dbc.CardHeader("Recent Activity"),
                dbc.CardBody([
                    html.Div([
                        html.P("• 15 new performance assessments this week"),
                        html.P("• 8 training programs completed"),
                        html.P("• 23 new participants enrolled"),
                        html.P("• 12 certifications awarded"),
                        html.P("• 5 new ROI metrics recorded"),
                        html.P("• Average satisfaction score: 4.3/5.0")
                    ])
                ])
            ])
        ], width=6)
    ]),
    
    # Footer
    dbc.Row([
        dbc.Col([
            html.Hr(),
            html.P("Training Effectiveness Analysis Tool - Dashboard", className="text-center text-muted")
        ])
    ])
], fluid=True)

# Callbacks for real-time updates (if API is available)
@app.callback(
    Output('roi-chart', 'figure'),
    Input('interval-component', 'n_intervals')
)
def update_roi_chart(n):
    """Update ROI chart with real data from API"""
    try:
        # In a real implementation, this would fetch from the API
        # response = requests.get('http://localhost:8000/api/analytics/roi-analysis')
        # data = response.json()
        return go.Figure(data=[
            go.Bar(
                x=['Investment', 'Return'],
                y=[get_sample_data()['roi_analysis']['total_investment'], 
                   get_sample_data()['roi_analysis']['total_return']],
                marker_color=['#ff6b6b', '#51cf66']
            )
        ], layout=go.Layout(
            title="Investment vs Return",
            yaxis_title="Amount ($)",
            showlegend=False
        ))
    except:
        # Return sample data if API is not available
        return go.Figure(data=[
            go.Bar(
                x=['Investment', 'Return'],
                y=[get_sample_data()['roi_analysis']['total_investment'], 
                   get_sample_data()['roi_analysis']['total_return']],
                marker_color=['#ff6b6b', '#51cf66']
            )
        ], layout=go.Layout(
            title="Investment vs Return",
            yaxis_title="Amount ($)",
            showlegend=False
        ))

if __name__ == '__main__':
    app.run_server(
        host='0.0.0.0',
        port=8050,
        debug=True
    )