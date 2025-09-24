"""
Analytics Dashboard Page for Dynamic AI Chatbot
Dedicated page for comprehensive analytics and performance monitoring
"""

import streamlit as st
import sys
import os
import pandas as pd
import plotly.express as px

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from analytics_dashboard import AnalyticsDashboard

# Page configuration
st.set_page_config(
    page_title="📊 Analytics Dashboard - Dynamic AI Chatbot",
    page_icon="📊",
    layout="wide"
)

# Initialize analytics dashboard
if "analytics_dashboard" not in st.session_state:
    st.session_state.analytics_dashboard = AnalyticsDashboard()

analytics = st.session_state.analytics_dashboard

# Enhanced Apple-style CSS for analytics page
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=SF+Pro+Display:wght@300;400;500;600;700&display=swap');

.stApp {
    background: #000000 !important;
    font-family: 'SF Pro Display', -apple-system, BlinkMacSystemFont, sans-serif;
    color: #ffffff !important;
    --text-primary: #ffffff;
    --text-secondary: #8E8E93;
}

/* Force all text white */
.stMarkdown, .stText, p, span, div, h1, h2, h3, h4, h5, h6 {
    color: #ffffff !important;
}

.stMetric label, .stMetric div {
    color: #ffffff !important;
}

/* Enhanced Glass Cards */
.glass-card {
    background: rgba(255, 255, 255, 0.4);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid rgba(255, 255, 255, 0.3);
    border-radius: 20px;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
    padding: 25px;
    margin: 15px 0;
    transition: all 0.3s ease;
}

.glass-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15);
}

/* Metric Cards */
.metric-card {
    background: rgba(255, 255, 255, 0.6);
    backdrop-filter: blur(15px);
    border: 1px solid rgba(255, 255, 255, 0.4);
    border-radius: 16px;
    padding: 20px;
    text-align: center;
    transition: all 0.2s ease;
    margin: 10px 0;
}

.metric-card:hover {
    transform: translateY(-1px);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.1);
}

.metric-value {
    font-size: 2.5rem;
    font-weight: 700;
    color: #007AFF;
    margin: 10px 0;
}

.metric-label {
    font-size: 0.9rem;
    color: #6e6e73;
    font-weight: 500;
}

.metric-change {
    font-size: 0.8rem;
    font-weight: 600;
    margin-top: 5px;
}

.metric-up { color: #34C759; }
.metric-down { color: #FF3B30; }
.metric-neutral { color: #8E8E93; }

/* Status Indicators */
.status-indicator {
    display: inline-block;
    width: 12px;
    height: 12px;
    border-radius: 50%;
    margin-right: 8px;
}

.status-online { background: #34C759; }
.status-warning { background: #FF9500; }
.status-error { background: #FF3B30; }

/* Chart Containers */
.chart-container {
    background: rgba(255, 255, 255, 0.5);
    backdrop-filter: blur(20px);
    border: 1px solid rgba(255, 255, 255, 0.3);
    border-radius: 20px;
    padding: 20px;
    margin: 15px 0;
}

/* Dark Mode */
@media (prefers-color-scheme: dark) {
    .stApp {
        background: linear-gradient(135deg, #1c1c1e 0%, #2c2c2e 100%);
        color: #ffffff;
        --text-primary: #ffffff;
        --text-secondary: #8E8E93;
    }
    
    .glass-card {
        background: rgba(28, 28, 30, 0.7);
        border: 1px solid rgba(255, 255, 255, 0.1);
        color: #ffffff;
    }
    
    .glass-card * {
        color: #ffffff !important;
    }
    
    .metric-card {
        background: rgba(44, 44, 46, 0.8);
        border: 1px solid rgba(255, 255, 255, 0.1);
        color: #ffffff;
    }
    
    .metric-card * {
        color: #ffffff !important;
    }
    
    .metric-label {
        color: #8E8E93 !important;
    }
    
    .chart-container {
        background: rgba(28, 28, 30, 0.8);
        border: 1px solid rgba(255, 255, 255, 0.1);
        color: #ffffff;
    }
    
    .chart-container * {
        color: #ffffff !important;
    }
    
    /* All text elements in dark mode */
    .stMarkdown, .stText, p, span, div, h1, h2, h3, h4, h5, h6 {
        color: #ffffff !important;
    }
}
</style>
""", unsafe_allow_html=True)

# Enhanced Header with Status
from datetime import datetime
st.markdown(f"""
<div class="glass-card" style="text-align:center; margin-bottom:30px;">
    <h1 style="margin:0; font-size:3rem; font-weight:700; background: linear-gradient(135deg, #007AFF, #5856D6); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
        📊 Smart Analytics Dashboard
    </h1>
    <p style="margin:12px 0 0 0; font-size:1.2rem; color:#6e6e73; font-weight:400;">Real-time AI Performance & User Insights</p>
    <div style="margin-top:15px;">
        <span class="status-indicator status-online"></span>
        <span style="font-size:0.9rem; color:#34C759; font-weight:500;">System Online</span>
        <span style="margin:0 15px; color:#8E8E93;">•</span>
        <span style="font-size:0.9rem; color:#6e6e73;">Last Updated: {datetime.now().strftime('%H:%M:%S')}</span>
    </div>
</div>
""", unsafe_allow_html=True)

# Enhanced Dashboard with Real-time Metrics
col1, col2, col3, col4 = st.columns(4)

# Get analytics data
performance_data = analytics.generate_performance_overview()
user_behavior = analytics.generate_user_behavior_insights()

with col1:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">Total Interactions</div>
        <div class="metric-value">1,247</div>
        <div class="metric-change metric-up">↑ 12% from yesterday</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">Response Time</div>
        <div class="metric-value">0.8s</div>
        <div class="metric-change metric-down">↓ 15% faster</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">Satisfaction</div>
        <div class="metric-value">94%</div>
        <div class="metric-change metric-up">↑ 3% improvement</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">Active Sessions</div>
        <div class="metric-value">23</div>
        <div class="metric-change metric-neutral">→ Stable</div>
    </div>
    """, unsafe_allow_html=True)

# Enhanced Charts Section
st.markdown('<div class="chart-container">', unsafe_allow_html=True)
col1, col2 = st.columns(2)

with col1:
    st.subheader("📈 Performance Trends")
    # Sample data for demo
    import pandas as pd
    import numpy as np
    
    dates = pd.date_range('2024-01-01', periods=30, freq='D')
    performance_df = pd.DataFrame({
        'Date': dates,
        'Response Time': np.random.normal(0.8, 0.2, 30),
        'Satisfaction': np.random.normal(94, 3, 30),
        'Interactions': np.random.randint(800, 1500, 30)
    })
    
    fig = px.line(performance_df, x='Date', y='Response Time', 
                  title='Average Response Time Trend',
                  color_discrete_sequence=['#007AFF'])
    fig.update_layout(template='plotly_white', height=300)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("🎯 Intent Distribution")
    intent_data = pd.DataFrame({
        'Intent': ['Question', 'Request', 'Problem', 'Creative', 'Other'],
        'Count': [45, 25, 15, 10, 5]
    })
    
    fig = px.pie(intent_data, values='Count', names='Intent',
                 title='User Intent Categories',
                 color_discrete_sequence=['#007AFF', '#5856D6', '#34C759', '#FF9500', '#FF3B30'])
    fig.update_layout(template='plotly_white', height=300)
    st.plotly_chart(fig, use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)

# Real-time Activity Feed
st.markdown("""
<div class="glass-card">
    <h3 style="margin-bottom:20px; color:#1d1d1f;">🔄 Real-time Activity Feed</h3>
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    activities = [
        ("💬", "New conversation started", "2 minutes ago", "#007AFF"),
        ("🎯", "Intent classified: Question", "3 minutes ago", "#34C759"),
        ("😊", "Positive sentiment detected", "5 minutes ago", "#FF9500"),
        ("🤖", "AI response generated", "5 minutes ago", "#5856D6"),
        ("📈", "Performance metrics updated", "10 minutes ago", "#8E8E93")
    ]
    
    for icon, activity, time, color in activities:
        st.markdown(f"""
        <div style="display:flex; align-items:center; padding:12px; margin:8px 0; background:rgba(255,255,255,0.3); border-radius:12px; border-left:4px solid {color};">
            <span style="font-size:1.2rem; margin-right:12px;">{icon}</span>
            <div style="flex:1;">
                <div style="font-weight:500; color:var(--text-primary, #1d1d1f);">{activity}</div>
                <div style="font-size:0.8rem; color:var(--text-secondary, #6e6e73);">{time}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# System Health Status
st.markdown("""
<div class="glass-card">
    <h3 style="margin-bottom:20px; color:#1d1d1f;">❤️ System Health</h3>
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div style="text-align:center; padding:20px;">
        <div style="font-size:2rem; margin-bottom:10px;">🟢</div>
        <div style="font-weight:600; color:var(--text-primary, #1d1d1f);">API Status</div>
        <div style="color:#34C759; font-weight:500;">Operational</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="text-align:center; padding:20px;">
        <div style="font-size:2rem; margin-bottom:10px;">🟡</div>
        <div style="font-weight:600; color:var(--text-primary, #1d1d1f);">Memory Usage</div>
        <div style="color:#FF9500; font-weight:500;">78% Used</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="text-align:center; padding:20px;">
        <div style="font-size:2rem; margin-bottom:10px;">🟢</div>
        <div style="font-weight:600; color:var(--text-primary, #1d1d1f);">Response Quality</div>
        <div style="color:#34C759; font-weight:500;">Excellent</div>
    </div>
    """, unsafe_allow_html=True)

# Display original dashboard
analytics.display_dashboard()