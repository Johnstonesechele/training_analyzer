from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import json
import io
import base64

from app.analytics.roi_calculator import ROICalculator
from app.analytics.engagement_analyzer import EngagementAnalyzer
from app.models.database_models import (
    TrainingProgram, TrainingEnrollment, Assessment, Employee, 
    PerformanceMetric, AssessmentType
)

class ReportGenerator:
    """Generate comprehensive training effectiveness reports"""
    
    def __init__(self, db: Session):
        self.db = db
        self.roi_calculator = ROICalculator(db)
        self.engagement_analyzer = EngagementAnalyzer(db)
    
    def generate_training_effectiveness_report(
        self, 
        training_program_id: int,
        include_visualizations: bool = True
    ) -> Dict:
        """Generate comprehensive training effectiveness report"""
        program = self.db.query(TrainingProgram).filter(
            TrainingProgram.id == training_program_id
        ).first()
        
        if not program:
            raise ValueError(f"Training program {training_program_id} not found")
        
        # Calculate ROI metrics
        roi_metrics = self.roi_calculator.calculate_training_roi(training_program_id)
        
        # Calculate engagement metrics
        engagement_metrics = self.engagement_analyzer.calculate_engagement_metrics(training_program_id)
        
        # Get performance improvement data
        performance_data = self._get_performance_improvement_data(training_program_id)
        
        # Get participant demographics
        demographics = self._get_participant_demographics(training_program_id)
        
        report = {
            "report_id": f"effectiveness_{training_program_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "generated_at": datetime.now().isoformat(),
            "training_program": {
                "id": program.id,
                "name": program.name,
                "category": program.category,
                "duration_hours": program.duration_hours,
                "cost_per_participant": program.cost_per_participant
            },
            "roi_metrics": roi_metrics,
            "engagement_metrics": engagement_metrics,
            "performance_improvement": performance_data,
            "participant_demographics": demographics,
            "summary": self._generate_executive_summary(roi_metrics, engagement_metrics, performance_data),
            "recommendations": self._generate_recommendations(roi_metrics, engagement_metrics, performance_data)
        }
        
        if include_visualizations:
            report["visualizations"] = self._generate_visualizations(
                training_program_id, roi_metrics, engagement_metrics, performance_data
            )
        
        return report
    
    def generate_dashboard_summary(self) -> Dict:
        """Generate high-level dashboard summary"""
        # Get overall statistics
        total_employees = self.db.query(Employee).filter(Employee.status == "active").count()
        active_programs = self.db.query(TrainingProgram).filter(
            TrainingProgram.status == "active"
        ).count()
        
        # Get completions this month
        month_start = datetime.now().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        completions_this_month = self.db.query(TrainingEnrollment).filter(
            TrainingEnrollment.completion_date >= month_start,
            TrainingEnrollment.completion_status == "completed"
        ).count()
        
        # Calculate average satisfaction
        recent_enrollments = self.db.query(TrainingEnrollment).filter(
            TrainingEnrollment.satisfaction_score.isnot(None),
            TrainingEnrollment.completion_date >= datetime.now() - timedelta(days=90)
        ).all()
        
        avg_satisfaction = (
            sum(e.satisfaction_score for e in recent_enrollments) / len(recent_enrollments)
            if recent_enrollments else 0.0
        )
        
        # Calculate total training investment (last 12 months)
        year_start = datetime.now() - timedelta(days=365)
        recent_programs = self.db.query(TrainingProgram).filter(
            TrainingProgram.created_at >= year_start
        ).all()
        
        total_investment = 0
        for program in recent_programs:
            enrollments_count = self.db.query(TrainingEnrollment).filter(
                TrainingEnrollment.training_program_id == program.id
            ).count()
            total_investment += program.cost_per_participant * enrollments_count
        
        # Get top performing programs
        top_programs = self._get_top_performing_programs(5)
        
        # Get engagement trends
        engagement_trends = self._get_overall_engagement_trends()
        
        return {
            "total_employees": total_employees,
            "active_training_programs": active_programs,
            "total_completions_this_month": completions_this_month,
            "average_satisfaction_score": round(avg_satisfaction, 2),
            "total_training_investment": total_investment,
            "estimated_roi": self._calculate_overall_roi(),
            "top_performing_programs": top_programs,
            "engagement_trends": engagement_trends,
            "generated_at": datetime.now().isoformat()
        }
    
    def generate_performance_comparison_report(
        self, 
        employee_ids: List[int],
        training_program_id: Optional[int] = None
    ) -> Dict:
        """Generate performance comparison report for multiple employees"""
        employees = self.db.query(Employee).filter(Employee.id.in_(employee_ids)).all()
        
        comparison_data = []
        
        for employee in employees:
            # Get training history
            enrollments = self.db.query(TrainingEnrollment).filter(
                TrainingEnrollment.employee_id == employee.id
            )
            
            if training_program_id:
                enrollments = enrollments.filter(
                    TrainingEnrollment.training_program_id == training_program_id
                )
            
            enrollments = enrollments.all()
            
            # Get performance metrics
            performance_metrics = self.db.query(PerformanceMetric).filter(
                PerformanceMetric.employee_id == employee.id
            ).order_by(PerformanceMetric.measurement_date.desc()).limit(10).all()
            
            # Calculate improvement
            pre_training_performance = self._get_pre_training_performance(employee.id, training_program_id)
            post_training_performance = self._get_post_training_performance(employee.id, training_program_id)
            
            improvement_percentage = 0
            if pre_training_performance and post_training_performance:
                improvement_percentage = (
                    (post_training_performance - pre_training_performance) / pre_training_performance * 100
                )
            
            comparison_data.append({
                "employee_id": employee.id,
                "employee_name": f"{employee.first_name} {employee.last_name}",
                "department": employee.department,
                "position": employee.position,
                "training_programs_completed": len([e for e in enrollments if e.completion_status == "completed"]),
                "pre_training_performance": pre_training_performance,
                "post_training_performance": post_training_performance,
                "improvement_percentage": improvement_percentage,
                "recent_performance_metrics": [
                    {
                        "metric_name": pm.metric_name,
                        "metric_value": pm.metric_value,
                        "measurement_date": pm.measurement_date.isoformat()
                    } for pm in performance_metrics
                ]
            })
        
        return {
            "report_type": "performance_comparison",
            "generated_at": datetime.now().isoformat(),
            "training_program_id": training_program_id,
            "employee_count": len(employees),
            "comparison_data": comparison_data,
            "summary_statistics": self._calculate_comparison_summary(comparison_data)
        }
    
    def _get_performance_improvement_data(self, training_program_id: int) -> Dict:
        """Get performance improvement data for a training program"""
        # Get pre and post training assessments
        pre_assessments = self.db.query(Assessment).filter(
            Assessment.training_program_id == training_program_id,
            Assessment.assessment_type == AssessmentType.PRE_TRAINING
        ).all()
        
        post_assessments = self.db.query(Assessment).filter(
            Assessment.training_program_id == training_program_id,
            Assessment.assessment_type == AssessmentType.POST_TRAINING
        ).all()
        
        # Match assessments by employee
        improvements = []
        pre_scores = {a.employee_id: a.score for a in pre_assessments}
        
        for post_assessment in post_assessments:
            employee_id = post_assessment.employee_id
            if employee_id in pre_scores:
                pre_score = pre_scores[employee_id]
                post_score = post_assessment.score
                improvement = post_score - pre_score
                improvement_percentage = (improvement / pre_score * 100) if pre_score > 0 else 0
                
                employee = self.db.query(Employee).filter(Employee.id == employee_id).first()
                
                improvements.append({
                    "employee_id": employee_id,
                    "employee_name": f"{employee.first_name} {employee.last_name}" if employee else "Unknown",
                    "pre_score": pre_score,
                    "post_score": post_score,
                    "improvement": improvement,
                    "improvement_percentage": improvement_percentage
                })
        
        avg_pre_score = sum(pre_scores.values()) / len(pre_scores) if pre_scores else 0
        avg_post_score = sum(a.score for a in post_assessments) / len(post_assessments) if post_assessments else 0
        avg_improvement = avg_post_score - avg_pre_score
        avg_improvement_percentage = (avg_improvement / avg_pre_score * 100) if avg_pre_score > 0 else 0
        
        return {
            "individual_improvements": improvements,
            "average_pre_score": avg_pre_score,
            "average_post_score": avg_post_score,
            "average_improvement": avg_improvement,
            "average_improvement_percentage": avg_improvement_percentage,
            "participants_with_data": len(improvements)
        }
    
    def _get_participant_demographics(self, training_program_id: int) -> Dict:
        """Get demographic breakdown of training participants"""
        enrollments = self.db.query(TrainingEnrollment).filter(
            TrainingEnrollment.training_program_id == training_program_id
        ).all()
        
        employee_ids = [e.employee_id for e in enrollments]
        employees = self.db.query(Employee).filter(Employee.id.in_(employee_ids)).all()
        
        # Department breakdown
        departments = {}
        positions = {}
        
        for employee in employees:
            departments[employee.department] = departments.get(employee.department, 0) + 1
            positions[employee.position] = positions.get(employee.position, 0) + 1
        
        return {
            "total_participants": len(employees),
            "department_breakdown": departments,
            "position_breakdown": positions,
            "completion_by_department": self._get_completion_by_department(training_program_id)
        }
    
    def _get_completion_by_department(self, training_program_id: int) -> Dict:
        """Get completion rates by department"""
        enrollments = self.db.query(TrainingEnrollment).filter(
            TrainingEnrollment.training_program_id == training_program_id
        ).all()
        
        department_stats = {}
        
        for enrollment in enrollments:
            employee = self.db.query(Employee).filter(Employee.id == enrollment.employee_id).first()
            if employee:
                dept = employee.department
                if dept not in department_stats:
                    department_stats[dept] = {"total": 0, "completed": 0}
                
                department_stats[dept]["total"] += 1
                if enrollment.completion_status == "completed":
                    department_stats[dept]["completed"] += 1
        
        # Calculate completion rates
        for dept in department_stats:
            total = department_stats[dept]["total"]
            completed = department_stats[dept]["completed"]
            department_stats[dept]["completion_rate"] = (completed / total * 100) if total > 0 else 0
        
        return department_stats
    
    def _generate_executive_summary(
        self, 
        roi_metrics: Dict, 
        engagement_metrics: Dict, 
        performance_data: Dict
    ) -> Dict:
        """Generate executive summary of training effectiveness"""
        return {
            "overall_effectiveness": self._calculate_overall_effectiveness(
                roi_metrics, engagement_metrics, performance_data
            ),
            "key_achievements": self._identify_key_achievements(
                roi_metrics, engagement_metrics, performance_data
            ),
            "areas_for_improvement": self._identify_improvement_areas(
                roi_metrics, engagement_metrics, performance_data
            ),
            "cost_benefit_analysis": {
                "total_investment": roi_metrics.get("total_cost", 0),
                "estimated_return": roi_metrics.get("revenue_impact", 0),
                "roi_percentage": roi_metrics.get("roi_percentage", 0),
                "payback_period_months": roi_metrics.get("payback_period_months", 0)
            }
        }
    
    def _generate_recommendations(
        self, 
        roi_metrics: Dict, 
        engagement_metrics: Dict, 
        performance_data: Dict
    ) -> List[Dict]:
        """Generate actionable recommendations based on analysis"""
        recommendations = []
        
        # ROI-based recommendations
        if roi_metrics.get("roi_percentage", 0) < 50:
            recommendations.append({
                "category": "ROI Improvement",
                "priority": "High",
                "recommendation": "Consider revising training content or delivery method to improve ROI",
                "rationale": f"Current ROI of {roi_metrics.get('roi_percentage', 0):.1f}% is below industry average"
            })
        
        # Engagement-based recommendations
        if engagement_metrics.get("completion_rate", 0) < 80:
            recommendations.append({
                "category": "Engagement",
                "priority": "Medium",
                "recommendation": "Implement engagement strategies to improve completion rates",
                "rationale": f"Completion rate of {engagement_metrics.get('completion_rate', 0):.1f}% indicates engagement issues"
            })
        
        # Performance-based recommendations
        if performance_data.get("average_improvement_percentage", 0) < 10:
            recommendations.append({
                "category": "Performance",
                "priority": "High",
                "recommendation": "Review and enhance training content to improve learning outcomes",
                "rationale": f"Average improvement of {performance_data.get('average_improvement_percentage', 0):.1f}% is below expectations"
            })
        
        return recommendations
    
    def _generate_visualizations(
        self, 
        training_program_id: int,
        roi_metrics: Dict, 
        engagement_metrics: Dict, 
        performance_data: Dict
    ) -> Dict:
        """Generate visualization data for the report"""
        visualizations = {}
        
        # ROI trend chart
        roi_trends = self.roi_calculator.get_roi_trends(training_program_id, 12)
        visualizations["roi_trend"] = self._create_roi_trend_chart(roi_trends)
        
        # Engagement metrics chart
        visualizations["engagement_overview"] = self._create_engagement_chart(engagement_metrics)
        
        # Performance improvement chart
        visualizations["performance_improvement"] = self._create_performance_chart(performance_data)
        
        # Satisfaction distribution
        visualizations["satisfaction_distribution"] = self._create_satisfaction_chart(
            engagement_metrics.get("satisfaction_distribution", {})
        )
        
        return visualizations
    
    def _create_roi_trend_chart(self, roi_trends: List[Dict]) -> str:
        """Create ROI trend chart"""
        if not roi_trends:
            return ""
        
        months = [trend["month"] for trend in roi_trends]
        roi_values = [trend["roi_percentage"] or 0 for trend in roi_trends]
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=months,
            y=roi_values,
            mode='lines+markers',
            name='ROI %',
            line=dict(color='green', width=3)
        ))
        
        fig.update_layout(
            title='ROI Trend Over Time',
            xaxis_title='Month',
            yaxis_title='ROI Percentage',
            template='plotly_white'
        )
        
        return fig.to_json()
    
    def _create_engagement_chart(self, engagement_metrics: Dict) -> str:
        """Create engagement overview chart"""
        metrics = {
            'Enrolled': engagement_metrics.get('total_enrolled', 0),
            'Started': engagement_metrics.get('total_started', 0),
            'Completed': engagement_metrics.get('total_completed', 0),
            'Dropped': engagement_metrics.get('total_dropped', 0)
        }
        
        fig = go.Figure(data=[
            go.Bar(x=list(metrics.keys()), y=list(metrics.values()))
        ])
        
        fig.update_layout(
            title='Training Engagement Overview',
            xaxis_title='Status',
            yaxis_title='Number of Participants',
            template='plotly_white'
        )
        
        return fig.to_json()
    
    def _create_performance_chart(self, performance_data: Dict) -> str:
        """Create performance improvement chart"""
        improvements = performance_data.get('individual_improvements', [])
        
        if not improvements:
            return ""
        
        names = [imp['employee_name'] for imp in improvements]
        pre_scores = [imp['pre_score'] for imp in improvements]
        post_scores = [imp['post_score'] for imp in improvements]
        
        fig = go.Figure()
        fig.add_trace(go.Bar(x=names, y=pre_scores, name='Pre-Training', opacity=0.7))
        fig.add_trace(go.Bar(x=names, y=post_scores, name='Post-Training', opacity=0.7))
        
        fig.update_layout(
            title='Individual Performance Improvement',
            xaxis_title='Participants',
            yaxis_title='Assessment Score',
            template='plotly_white',
            barmode='group'
        )
        
        return fig.to_json()
    
    def _create_satisfaction_chart(self, satisfaction_distribution: Dict) -> str:
        """Create satisfaction distribution chart"""
        scores = list(satisfaction_distribution.keys())
        percentages = list(satisfaction_distribution.values())
        
        fig = go.Figure(data=[
            go.Pie(labels=scores, values=percentages, hole=0.3)
        ])
        
        fig.update_layout(
            title='Satisfaction Score Distribution',
            template='plotly_white'
        )
        
        return fig.to_json()
    
    def _calculate_overall_effectiveness(
        self, 
        roi_metrics: Dict, 
        engagement_metrics: Dict, 
        performance_data: Dict
    ) -> str:
        """Calculate overall training effectiveness rating"""
        score = 0
        
        # ROI contribution (40%)
        roi_percentage = roi_metrics.get("roi_percentage", 0) or 0
        if roi_percentage > 100:
            score += 40
        elif roi_percentage > 50:
            score += 30
        elif roi_percentage > 0:
            score += 20
        
        # Engagement contribution (35%)
        completion_rate = engagement_metrics.get("completion_rate", 0)
        if completion_rate > 90:
            score += 35
        elif completion_rate > 80:
            score += 28
        elif completion_rate > 70:
            score += 21
        elif completion_rate > 60:
            score += 14
        
        # Performance improvement contribution (25%)
        improvement = performance_data.get("average_improvement_percentage", 0)
        if improvement > 20:
            score += 25
        elif improvement > 15:
            score += 20
        elif improvement > 10:
            score += 15
        elif improvement > 5:
            score += 10
        
        if score >= 85:
            return "Excellent"
        elif score >= 70:
            return "Good"
        elif score >= 55:
            return "Fair"
        else:
            return "Needs Improvement"
    
    def _identify_key_achievements(
        self, 
        roi_metrics: Dict, 
        engagement_metrics: Dict, 
        performance_data: Dict
    ) -> List[str]:
        """Identify key achievements from the training program"""
        achievements = []
        
        if roi_metrics.get("roi_percentage", 0) and roi_metrics["roi_percentage"] > 50:
            achievements.append(f"Strong ROI of {roi_metrics['roi_percentage']:.1f}%")
        
        if engagement_metrics.get("completion_rate", 0) > 85:
            achievements.append(f"High completion rate of {engagement_metrics['completion_rate']:.1f}%")
        
        if performance_data.get("average_improvement_percentage", 0) > 15:
            achievements.append(f"Significant performance improvement of {performance_data['average_improvement_percentage']:.1f}%")
        
        if engagement_metrics.get("average_satisfaction_score", 0) and engagement_metrics["average_satisfaction_score"] > 4.0:
            achievements.append(f"High satisfaction score of {engagement_metrics['average_satisfaction_score']:.1f}/5.0")
        
        return achievements
    
    def _identify_improvement_areas(
        self, 
        roi_metrics: Dict, 
        engagement_metrics: Dict, 
        performance_data: Dict
    ) -> List[str]:
        """Identify areas needing improvement"""
        improvements = []
        
        if engagement_metrics.get("dropout_rate", 0) > 15:
            improvements.append(f"High dropout rate of {engagement_metrics['dropout_rate']:.1f}%")
        
        if performance_data.get("average_improvement_percentage", 0) < 10:
            improvements.append("Low performance improvement scores")
        
        if engagement_metrics.get("average_satisfaction_score", 0) and engagement_metrics["average_satisfaction_score"] < 3.5:
            improvements.append("Below-average satisfaction scores")
        
        if roi_metrics.get("roi_percentage") is None or roi_metrics["roi_percentage"] < 25:
            improvements.append("Low or negative return on investment")
        
        return improvements
    
    def _get_top_performing_programs(self, limit: int = 5) -> List[Dict]:
        """Get top performing training programs"""
        programs = self.db.query(TrainingProgram).all()
        program_performance = []
        
        for program in programs:
            try:
                roi_data = self.roi_calculator.calculate_training_roi(program.id)
                engagement_data = self.engagement_analyzer.calculate_engagement_metrics(program.id)
                
                # Calculate performance score
                score = 0
                if roi_data.get("roi_percentage"):
                    score += roi_data["roi_percentage"] * 0.4
                score += engagement_data.get("completion_rate", 0) * 0.6
                
                program_performance.append({
                    "id": program.id,
                    "name": program.name,
                    "category": program.category,
                    "performance_score": score,
                    "roi_percentage": roi_data.get("roi_percentage"),
                    "completion_rate": engagement_data.get("completion_rate", 0)
                })
            except Exception:
                continue  # Skip programs with insufficient data
        
        return sorted(program_performance, key=lambda x: x["performance_score"], reverse=True)[:limit]
    
    def _get_overall_engagement_trends(self) -> List[Dict]:
        """Get overall engagement trends across all programs"""
        trends = []
        
        for week in range(12):  # Last 12 weeks
            end_date = datetime.now() - timedelta(days=week * 7)
            start_date = end_date - timedelta(days=7)
            
            weekly_enrollments = self.db.query(TrainingEnrollment).filter(
                TrainingEnrollment.enrollment_date >= start_date,
                TrainingEnrollment.enrollment_date < end_date
            ).all()
            
            if weekly_enrollments:
                completion_rate = len([e for e in weekly_enrollments if e.completion_status == "completed"]) / len(weekly_enrollments) * 100
                engagement_scores = [e.engagement_score for e in weekly_enrollments if e.engagement_score is not None]
                avg_engagement = sum(engagement_scores) / len(engagement_scores) if engagement_scores else None
                
                trends.append({
                    "week_ending": end_date.strftime("%Y-%m-%d"),
                    "enrollments": len(weekly_enrollments),
                    "completion_rate": completion_rate,
                    "average_engagement": avg_engagement
                })
        
        return trends[::-1]  # Reverse to get chronological order
    
    def _calculate_overall_roi(self) -> float:
        """Calculate overall ROI across all training programs"""
        programs = self.db.query(TrainingProgram).all()
        total_cost = 0
        total_revenue = 0
        
        for program in programs:
            try:
                roi_data = self.roi_calculator.calculate_training_roi(program.id)
                total_cost += roi_data.get("total_cost", 0)
                if roi_data.get("revenue_impact"):
                    total_revenue += roi_data["revenue_impact"]
            except Exception:
                continue
        
        if total_cost > 0:
            return ((total_revenue - total_cost) / total_cost) * 100
        return 0.0
    
    def _get_pre_training_performance(self, employee_id: int, training_program_id: Optional[int]) -> Optional[float]:
        """Get employee's pre-training performance score"""
        if training_program_id:
            assessment = self.db.query(Assessment).filter(
                Assessment.employee_id == employee_id,
                Assessment.training_program_id == training_program_id,
                Assessment.assessment_type == AssessmentType.PRE_TRAINING
            ).first()
            return assessment.score if assessment else None
        
        # Get latest performance metric before any training
        metric = self.db.query(PerformanceMetric).filter(
            PerformanceMetric.employee_id == employee_id
        ).order_by(PerformanceMetric.measurement_date.asc()).first()
        
        return metric.metric_value if metric else None
    
    def _get_post_training_performance(self, employee_id: int, training_program_id: Optional[int]) -> Optional[float]:
        """Get employee's post-training performance score"""
        if training_program_id:
            assessment = self.db.query(Assessment).filter(
                Assessment.employee_id == employee_id,
                Assessment.training_program_id == training_program_id,
                Assessment.assessment_type == AssessmentType.POST_TRAINING
            ).first()
            return assessment.score if assessment else None
        
        # Get latest performance metric
        metric = self.db.query(PerformanceMetric).filter(
            PerformanceMetric.employee_id == employee_id
        ).order_by(PerformanceMetric.measurement_date.desc()).first()
        
        return metric.metric_value if metric else None
    
    def _calculate_comparison_summary(self, comparison_data: List[Dict]) -> Dict:
        """Calculate summary statistics for performance comparison"""
        if not comparison_data:
            return {}
        
        improvements = [d["improvement_percentage"] for d in comparison_data if d["improvement_percentage"] is not None]
        
        return {
            "total_employees": len(comparison_data),
            "employees_with_improvement": len([d for d in comparison_data if d["improvement_percentage"] > 0]),
            "average_improvement": sum(improvements) / len(improvements) if improvements else 0,
            "best_performer": max(comparison_data, key=lambda x: x["improvement_percentage"] or 0),
            "total_training_programs_completed": sum(d["training_programs_completed"] for d in comparison_data)
        }