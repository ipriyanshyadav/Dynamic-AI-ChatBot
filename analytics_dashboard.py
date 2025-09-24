"""
Smart Analytics Dashboard for Dynamic AI Chatbot
Comprehensive performance tracking, user behavior analysis, and visual analytics
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
from collections import Counter, defaultdict
import json

class AnalyticsDashboard:
    def __init__(self):
        self.initialize_analytics_state()
    
    def initialize_analytics_state(self):
        """Initialize analytics tracking in session state"""
        if "analytics_data" not in st.session_state:
            st.session_state.analytics_data = {
                "session_start": datetime.now(),
                "total_sessions": 1,
                "performance_metrics": [],
                "user_behavior": [],
                "response_times": [],
                "conversation_flows": [],
                "daily_stats": defaultdict(lambda: {"messages": 0, "users": 0, "satisfaction": []})
            }
    
    def track_performance_metric(self, metric_type: str, value: float, metadata: dict = None):
        """Track performance metrics for analytics"""
        metric = {
            "timestamp": datetime.now().isoformat(),
            "type": metric_type,
            "value": value,
            "metadata": metadata or {}
        }
        st.session_state.analytics_data["performance_metrics"].append(metric)
        
        # Keep only recent metrics (last 1000)
        if len(st.session_state.analytics_data["performance_metrics"]) > 1000:
            st.session_state.analytics_data["performance_metrics"] = \
                st.session_state.analytics_data["performance_metrics"][-1000:]
    
    def track_user_behavior(self, behavior_type: str, details: dict):
        """Track user behavior patterns"""
        behavior = {
            "timestamp": datetime.now().isoformat(),
            "type": behavior_type,
            "details": details
        }
        st.session_state.analytics_data["user_behavior"].append(behavior)
    
    def track_response_time(self, response_time: float, response_type: str):
        """Track response generation times"""
        st.session_state.analytics_data["response_times"].append({
            "timestamp": datetime.now().isoformat(),
            "response_time": response_time,
            "response_type": response_type
        })
    
    def generate_performance_overview(self) -> dict:
        """Generate comprehensive performance overview"""
        metrics = st.session_state.analytics_data["performance_metrics"]
        
        if not metrics:
            return {"status": "No data available"}
        
        # Calculate KPIs
        recent_metrics = [m for m in metrics if 
                         datetime.fromisoformat(m["timestamp"]) > datetime.now() - timedelta(hours=24)]
        
        satisfaction_scores = [m["value"] for m in recent_metrics if m["type"] == "satisfaction"]
        response_times = [rt["response_time"] for rt in st.session_state.analytics_data["response_times"]]
        
        return {
            "total_interactions": len(metrics),
            "avg_satisfaction": np.mean(satisfaction_scores) if satisfaction_scores else 0.5,
            "avg_response_time": np.mean(response_times) if response_times else 0.0,
            "success_rate": len([m for m in recent_metrics if m["value"] > 0.6]) / len(recent_metrics) if recent_metrics else 0.5,
            "active_session_duration": (datetime.now() - st.session_state.analytics_data["session_start"]).total_seconds() / 60,
            "error_rate": len([m for m in recent_metrics if m["type"] == "error"]) / len(recent_metrics) if recent_metrics else 0.0
        }
    
    def create_satisfaction_trend_chart(self):
        """Create satisfaction trend visualization"""
        metrics = st.session_state.analytics_data["performance_metrics"]
        satisfaction_data = [m for m in metrics if m["type"] == "satisfaction"]
        
        if not satisfaction_data:
            return None
        
        df = pd.DataFrame(satisfaction_data)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df = df.sort_values('timestamp')
        
        # Calculate rolling average
        df['rolling_avg'] = df['value'].rolling(window=5, min_periods=1).mean()
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=df['timestamp'], y=df['value'],
            mode='markers', name='Individual Scores',
            marker=dict(color='lightblue', size=6)
        ))
        fig.add_trace(go.Scatter(
            x=df['timestamp'], y=df['rolling_avg'],
            mode='lines', name='Trend (5-point avg)',
            line=dict(color='orange', width=3)
        ))
        
        fig.update_layout(
            title="User Satisfaction Trend",
            xaxis_title="Time",
            yaxis_title="Satisfaction Score",
            yaxis=dict(range=[0, 1]),
            template="plotly_dark",
            height=400
        )
        
        return fig
    
    def create_response_type_distribution(self):
        """Create response type effectiveness chart"""
        metrics = st.session_state.analytics_data["performance_metrics"]
        response_data = [m for m in metrics if m["type"] == "response_effectiveness"]
        
        if not response_data:
            return None
        
        # Group by response type
        type_scores = defaultdict(list)
        for metric in response_data:
            response_type = metric["metadata"].get("response_type", "Unknown")
            type_scores[response_type].append(metric["value"])
        
        # Calculate averages
        avg_scores = {rtype: np.mean(scores) for rtype, scores in type_scores.items()}
        counts = {rtype: len(scores) for rtype, scores in type_scores.items()}
        
        fig = make_subplots(
            rows=1, cols=2,
            subplot_titles=("Response Type Effectiveness", "Usage Distribution"),
            specs=[[{"type": "bar"}, {"type": "pie"}]]
        )
        
        # Effectiveness bar chart
        fig.add_trace(
            go.Bar(x=list(avg_scores.keys()), y=list(avg_scores.values()),
                   name="Avg Effectiveness", marker_color="skyblue"),
            row=1, col=1
        )
        
        # Usage pie chart
        fig.add_trace(
            go.Pie(labels=list(counts.keys()), values=list(counts.values()),
                   name="Usage Count"),
            row=1, col=2
        )
        
        fig.update_layout(
            template="plotly_dark",
            height=400,
            showlegend=False
        )
        
        return fig
    
    def create_emotion_heatmap(self):
        """Create emotion distribution heatmap"""
        behavior_data = st.session_state.analytics_data["user_behavior"]
        emotion_data = [b for b in behavior_data if b["type"] == "emotion_detected"]
        
        if not emotion_data:
            return None
        
        # Create emotion-time matrix
        emotions = ["joy", "sadness", "anger", "fear", "surprise", "disgust", "trust", "anticipation"]
        hours = list(range(24))
        
        emotion_matrix = np.zeros((len(emotions), len(hours)))
        
        for data in emotion_data:
            emotion = data["details"].get("emotion", "neutral")
            timestamp = datetime.fromisoformat(data["timestamp"])
            hour = timestamp.hour
            
            if emotion in emotions:
                emotion_idx = emotions.index(emotion)
                emotion_matrix[emotion_idx][hour] += 1
        
        fig = go.Figure(data=go.Heatmap(
            z=emotion_matrix,
            x=[f"{h:02d}:00" for h in hours],
            y=emotions,
            colorscale="Viridis",
            hoverongaps=False
        ))
        
        fig.update_layout(
            title="Emotion Distribution by Hour",
            xaxis_title="Hour of Day",
            yaxis_title="Emotions",
            template="plotly_dark",
            height=400
        )
        
        return fig
    
    def create_conversation_flow_analysis(self):
        """Analyze conversation flow patterns"""
        flows = st.session_state.analytics_data["conversation_flows"]
        
        if not flows:
            return None
        
        # Analyze intent transitions
        intent_transitions = defaultdict(int)
        for flow in flows:
            intents = flow.get("intent_sequence", [])
            for i in range(len(intents) - 1):
                transition = f"{intents[i]} → {intents[i+1]}"
                intent_transitions[transition] += 1
        
        # Create sankey diagram for top transitions
        top_transitions = dict(sorted(intent_transitions.items(), key=lambda x: x[1], reverse=True)[:10])
        
        if not top_transitions:
            return None
        
        # Prepare data for sankey
        sources, targets, values = [], [], []
        unique_intents = set()
        
        for transition, count in top_transitions.items():
            source, target = transition.split(" → ")
            unique_intents.add(source)
            unique_intents.add(target)
        
        intent_list = list(unique_intents)
        
        for transition, count in top_transitions.items():
            source, target = transition.split(" → ")
            sources.append(intent_list.index(source))
            targets.append(intent_list.index(target))
            values.append(count)
        
        fig = go.Figure(data=[go.Sankey(
            node=dict(
                pad=15,
                thickness=20,
                line=dict(color="black", width=0.5),
                label=intent_list,
                color="blue"
            ),
            link=dict(
                source=sources,
                target=targets,
                value=values
            )
        )])
        
        fig.update_layout(
            title_text="Conversation Flow Analysis",
            font_size=10,
            template="plotly_dark",
            height=400
        )
        
        return fig
    
    def generate_user_behavior_insights(self) -> dict:
        """Generate insights about user behavior patterns"""
        behavior_data = st.session_state.analytics_data["user_behavior"]
        
        if not behavior_data:
            return {"status": "No behavior data available"}
        
        # Analyze patterns
        behavior_types = Counter([b["type"] for b in behavior_data])
        
        # Time-based analysis
        timestamps = [datetime.fromisoformat(b["timestamp"]) for b in behavior_data]
        if timestamps:
            peak_hour = Counter([t.hour for t in timestamps]).most_common(1)[0][0]
            session_duration = (max(timestamps) - min(timestamps)).total_seconds() / 60
        else:
            peak_hour = 0
            session_duration = 0
        
        # Engagement analysis
        engagement_indicators = [b for b in behavior_data if b["type"] in ["feedback_given", "persona_switched"]]
        
        return {
            "total_behaviors": len(behavior_data),
            "behavior_types": dict(behavior_types),
            "peak_activity_hour": peak_hour,
            "session_duration_minutes": session_duration,
            "engagement_score": len(engagement_indicators) / len(behavior_data) if behavior_data else 0,
            "most_common_behavior": behavior_types.most_common(1)[0][0] if behavior_types else "None"
        }
    
    def export_analytics_report(self) -> str:
        """Export comprehensive analytics report"""
        performance = self.generate_performance_overview()
        behavior = self.generate_user_behavior_insights()
        
        report = {
            "report_generated": datetime.now().isoformat(),
            "performance_overview": performance,
            "user_behavior_insights": behavior,
            "raw_data": {
                "performance_metrics": st.session_state.analytics_data["performance_metrics"][-100:],
                "user_behavior": st.session_state.analytics_data["user_behavior"][-100:],
                "response_times": st.session_state.analytics_data["response_times"][-100:]
            }
        }
        
        return json.dumps(report, indent=2, default=str)
    
    def display_dashboard(self):
        """Display the complete analytics dashboard"""
        st.header("📊 Smart Analytics Dashboard")
        
        # Performance Overview
        performance = self.generate_performance_overview()
        
        if performance.get("status") != "No data available":
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric(
                    "Satisfaction Score",
                    f"{performance['avg_satisfaction']:.2f}",
                    delta=f"{performance['success_rate']:.1%} success rate"
                )
            
            with col2:
                st.metric(
                    "Avg Response Time",
                    f"{performance['avg_response_time']:.2f}s",
                    delta=f"{performance['error_rate']:.1%} error rate"
                )
            
            with col3:
                st.metric(
                    "Total Interactions",
                    performance['total_interactions'],
                    delta=f"{performance['active_session_duration']:.1f}min session"
                )
            
            with col4:
                behavior_insights = self.generate_user_behavior_insights()
                engagement = behavior_insights.get('engagement_score', 0)
                st.metric(
                    "Engagement Score",
                    f"{engagement:.2f}",
                    delta=f"Peak: {behavior_insights.get('peak_activity_hour', 0)}:00"
                )
        
        # Charts Section
        st.subheader("📈 Performance Visualizations")
        
        col1, col2 = st.columns(2)
        
        with col1:
            satisfaction_chart = self.create_satisfaction_trend_chart()
            if satisfaction_chart:
                st.plotly_chart(satisfaction_chart, use_container_width=True)
            else:
                st.info("Satisfaction trend data will appear after interactions")
        
        with col2:
            response_chart = self.create_response_type_distribution()
            if response_chart:
                st.plotly_chart(response_chart, use_container_width=True)
            else:
                st.info("Response effectiveness data will appear after interactions")
        
        # Emotion and Flow Analysis
        col3, col4 = st.columns(2)
        
        with col3:
            emotion_chart = self.create_emotion_heatmap()
            if emotion_chart:
                st.plotly_chart(emotion_chart, use_container_width=True)
            else:
                st.info("Emotion heatmap will appear after emotional interactions")
        
        with col4:
            flow_chart = self.create_conversation_flow_analysis()
            if flow_chart:
                st.plotly_chart(flow_chart, use_container_width=True)
            else:
                st.info("Conversation flow analysis will appear after multiple interactions")
        
        # Export Section
        st.subheader("📋 Export & Reports")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("📊 Generate Analytics Report"):
                report = self.export_analytics_report()
                st.download_button(
                    label="📥 Download Report (JSON)",
                    data=report,
                    file_name=f"analytics_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                    mime="application/json"
                )
        
        with col2:
            if st.button("🔄 Reset Analytics Data"):
                st.session_state.analytics_data = {
                    "session_start": datetime.now(),
                    "total_sessions": 1,
                    "performance_metrics": [],
                    "user_behavior": [],
                    "response_times": [],
                    "conversation_flows": [],
                    "daily_stats": defaultdict(lambda: {"messages": 0, "users": 0, "satisfaction": []})
                }
                st.success("Analytics data reset successfully!")
                st.rerun()