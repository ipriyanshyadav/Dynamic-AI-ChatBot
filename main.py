from dotenv import load_dotenv
import os
import streamlit as st
import asyncio
import edge_tts
import time
from datetime import datetime

from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_google_genai import ChatGoogleGenerativeAI

# Import custom modules
from nlp_engine import NLPEngine
from context_manager import ContextManager
from personas import PERSONAS, get_persona_prompt, get_persona_voice, get_persona_color
from response_engine import ResponseEngine
from generative_ai import GenerativeAI
from emotion_analyzer import EmotionAnalyzer
from learning_engine import LearningEngine
from analytics_dashboard import AnalyticsDashboard

# Load API key
load_dotenv()
gemini_key = os.getenv("GEMINI_API_KEY")

# Initialize components
nlp = NLPEngine()
context_mgr = ContextManager()
response_engine = ResponseEngine()
generative_ai = GenerativeAI(gemini_key)
emotion_analyzer = EmotionAnalyzer()
learning_engine = LearningEngine()
analytics = AnalyticsDashboard()

# Initialize session state
if "persona" not in st.session_state:
    st.session_state.persona = "Assistant"

# Enhanced TTS function with emotion-based voice modulation
async def tts(text, persona="Assistant", emotion="neutral"):
    try:
        voice = get_persona_voice(persona)
        
        # Adjust voice rate based on emotion
        rate_adjustments = {
            "joy": "+10%", "excitement": "+15%", "anger": "+5%",
            "sadness": "-10%", "fear": "-5%", "calm": "-5%"
        }
        rate = rate_adjustments.get(emotion, "+0%")
        
        filename = f"ai_voice_{persona.lower()}_{emotion}.mp3"
        communicate = edge_tts.Communicate(text, voice=voice, rate=rate)
        await communicate.save(filename)
        return filename
    except Exception as e:
        # Fallback to basic filename if TTS fails
        return f"fallback_audio_{persona.lower()}.mp3"

# Apple Liquid Glass CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=SF+Pro+Display:wght@300;400;500;600;700&display=swap');

.stApp {
    background: #000000 !important;
    font-family: 'SF Pro Display', -apple-system, BlinkMacSystemFont, sans-serif;
    color: #ffffff !important;
}

/* Force all text to white */
.stMarkdown, .stText, p, span, div, h1, h2, h3, h4, h5, h6 {
    color: #ffffff !important;
}

.stMetric label, .stMetric div {
    color: #ffffff !important;
}

/* Force sidebar dark */
.css-1d391kg {
    background: rgba(28, 28, 30, 0.8) !important;
    color: #ffffff !important;
}

.css-1d391kg * {
    color: #ffffff !important;
}

/* Light mode text readability */
.stMarkdown, .stText, p, span, div, h1, h2, h3, h4, h5, h6 {
    color: #1d1d1f !important;
}

.stMetric label, .stMetric div {
    color: #1d1d1f !important;
}

/* Sidebar text in light mode - Force dark text */
.css-1d391kg .stMarkdown, .css-1d391kg .stText, .css-1d391kg p, .css-1d391kg span, .css-1d391kg div, .css-1d391kg h1, .css-1d391kg h2, .css-1d391kg h3, .css-1d391kg h4, .css-1d391kg h5, .css-1d391kg h6 {
    color: #1d1d1f !important;
}

/* Sidebar metrics in light mode */
.css-1d391kg .stMetric label, .css-1d391kg .stMetric div {
    color: #1d1d1f !important;
}

/* Sidebar captions in light mode */
.css-1d391kg .stCaption {
    color: #6e6e73 !important;
}

/* Glass card text in light mode */
.glass-card, .glass-card * {
    color: #1d1d1f !important;
}

/* Dark mode comprehensive styling */
@media (prefers-color-scheme: dark) {
    .stApp {
        background: #000000 !important;
        color: #ffffff !important;
    }
    
    /* All text elements in dark mode */
    .stMarkdown, .stText, p, span, div, h1, h2, h3, h4, h5, h6 {
        color: #ffffff !important;
    }
    
    /* Metrics in dark mode */
    .stMetric label, .stMetric div {
        color: #ffffff !important;
    }
    
    /* Sidebar in dark mode */
    .css-1d391kg {
        background: rgba(28, 28, 30, 0.8) !important;
        color: #ffffff !important;
    }
    
    .css-1d391kg .stMarkdown, .css-1d391kg .stText, .css-1d391kg p, .css-1d391kg span {
        color: #ffffff !important;
    }
    
    /* Glass cards in dark mode */
    .glass-card {
        background: rgba(28, 28, 30, 0.7) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        color: #ffffff !important;
    }
    
    .glass-card, .glass-card * {
        color: #ffffff !important;
    }
    
    /* Buttons in dark mode */
    .stButton > button {
        background: rgba(44, 44, 46, 0.8) !important;
        color: #ffffff !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
    }
    
    /* Input fields in dark mode */
    .stTextInput > div > div > input {
        background: rgba(28, 28, 30, 0.8) !important;
        color: #ffffff !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
    }
}

/* Liquid Glass Cards */
.glass-card {
    background: rgba(255, 255, 255, 0.25);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid rgba(255, 255, 255, 0.18);
    border-radius: 20px;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
    padding: 20px;
    margin: 10px 0;
    transition: all 0.3s cubic-bezier(0.25, 0.46, 0.45, 0.94);
}

.glass-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15);
}

/* Apple Messages Style Chat */
.stChatMessage {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    margin: 4px 0 !important;
    padding: 0 !important;
}

/* User Messages (Right aligned, blue) */
.stChatMessage[data-testid="user-message"] {
    display: flex !important;
    justify-content: flex-end !important;
}

.stChatMessage[data-testid="user-message"] > div {
    background: #007AFF !important;
    color: white !important;
    border-radius: 18px 18px 4px 18px !important;
    padding: 8px 14px !important;
    max-width: 70% !important;
    margin-left: auto !important;
    margin-right: 12px !important;
    box-shadow: 0 1px 2px rgba(0, 0, 0, 0.1) !important;
    font-size: 16px !important;
    line-height: 1.4 !important;
}

/* Assistant Messages (Right aligned, green) */
.stChatMessage[data-testid="assistant-message"] {
    display: flex !important;
    justify-content: flex-end !important;
}

.stChatMessage[data-testid="assistant-message"] > div {
    background: #34C759 !important;
    color: white !important;
    border-radius: 18px 18px 4px 18px !important;
    padding: 8px 14px !important;
    max-width: 70% !important;
    margin-left: auto !important;
    margin-right: 12px !important;
    box-shadow: 0 1px 2px rgba(0, 0, 0, 0.1) !important;
    font-size: 16px !important;
    line-height: 1.4 !important;
}

/* Dark mode message colors */
@media (prefers-color-scheme: dark) {
    .stChatMessage[data-testid="assistant-message"] > div {
        background: #30D158 !important;
        color: white !important;
    }
}

/* Message metadata */
.message-meta {
    font-size: 11px !important;
    color: #8E8E93 !important;
    margin: 2px 12px !important;
    text-align: right !important;
}

.message-meta.assistant {
    text-align: left !important;
}

/* Sidebar Glass Effect */
.css-1d391kg {
    background: rgba(255, 255, 255, 0.8) !important;
    backdrop-filter: blur(20px) !important;
    -webkit-backdrop-filter: blur(20px) !important;
    border-right: 1px solid rgba(255, 255, 255, 0.3) !important;
    color: #1d1d1f !important;
}

/* Buttons */
.stButton > button {
    background: rgba(255, 255, 255, 0.3) !important;
    backdrop-filter: blur(10px) !important;
    -webkit-backdrop-filter: blur(10px) !important;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
    border-radius: 12px !important;
    color: #1d1d1f !important;
    font-weight: 500 !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05) !important;
}

.stButton > button:hover {
    background: rgba(255, 255, 255, 0.4) !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1) !important;
}

/* Primary Button */
.stButton > button[kind="primary"] {
    background: rgba(0, 122, 255, 0.8) !important;
    color: white !important;
    border: 1px solid rgba(0, 122, 255, 0.3) !important;
}

.stButton > button[kind="primary"]:hover {
    background: rgba(0, 122, 255, 0.9) !important;
}

/* Input Fields */
.stTextInput > div > div > input {
    background: rgba(255, 255, 255, 0.3) !important;
    backdrop-filter: blur(10px) !important;
    -webkit-backdrop-filter: blur(10px) !important;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
    border-radius: 12px !important;
    color: #1d1d1f !important;
    font-weight: 400 !important;
}

/* Force Dark Chat Input */
.stChatInput > div {
    background: #1C1C1E !important;
    border: 1px solid #38383A !important;
    border-radius: 20px !important;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.3) !important;
    margin: 8px 12px !important;
}

.stChatInput input {
    border: none !important;
    background: transparent !important;
    font-size: 16px !important;
    padding: 8px 16px !important;
    color: #ffffff !important;
}

.stChatInput input::placeholder {
    color: #8E8E93 !important;
}

/* Dark mode input */
@media (prefers-color-scheme: dark) {
    .stChatInput > div {
        background: #1C1C1E !important;
        border-color: #38383A !important;
    }
    
    .stChatInput input {
        color: #FFFFFF !important;
    }
}

/* Metrics */
.metric-container {
    background: rgba(255, 255, 255, 0.25);
    backdrop-filter: blur(15px);
    -webkit-backdrop-filter: blur(15px);
    border: 1px solid rgba(255, 255, 255, 0.18);
    border-radius: 16px;
    padding: 16px;
    text-align: center;
    transition: all 0.2s ease;
}

.metric-container:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.1);
}

/* Emotion Indicators */
.emotion-positive { 
    border-left: 3px solid #34C759 !important;
    background: rgba(52, 199, 89, 0.1) !important;
}
.emotion-negative { 
    border-left: 3px solid #FF3B30 !important;
    background: rgba(255, 59, 48, 0.1) !important;
}
.emotion-neutral { 
    border-left: 3px solid #8E8E93 !important;
    background: rgba(142, 142, 147, 0.1) !important;
}

/* Learning Indicator */
.learning-indicator {
    background: rgba(0, 122, 255, 0.15);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    border: 1px solid rgba(0, 122, 255, 0.2);
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.75em;
    font-weight: 500;
    color: #007AFF;
    margin: 2px;
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 6px;
}

::-webkit-scrollbar-track {
    background: rgba(255, 255, 255, 0.1);
    border-radius: 3px;
}

::-webkit-scrollbar-thumb {
    background: rgba(0, 0, 0, 0.2);
    border-radius: 3px;
}

::-webkit-scrollbar-thumb:hover {
    background: rgba(0, 0, 0, 0.3);
}

/* Animation */
@keyframes fadeInUp {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.fade-in {
    animation: fadeInUp 0.5s ease-out;
}

/* Custom Navigation Tab Text */
[data-testid="stSidebarNav"] ul li:first-child a span {
    display: none;
}

[data-testid="stSidebarNav"] ul li:first-child a::after {
    content: "🤖 Dynamic AI Chatbot";
    font-weight: 500;
    color: var(--text-primary);
}

/* Style navigation items */
[data-testid="stSidebarNav"] ul li a {
    background: var(--glass-bg) !important;
    backdrop-filter: blur(10px) !important;
    border-radius: 8px !important;
    margin: 2px 0 !important;
    border: 1px solid var(--glass-border) !important;
    transition: all 0.2s ease !important;
}

[data-testid="stSidebarNav"] ul li a:hover {
    background: rgba(0, 122, 255, 0.1) !important;
    transform: translateX(2px) !important;
}
</style>
""", unsafe_allow_html=True)

# Header with Liquid Glass Effect
st.markdown("""
<div class="glass-card fade-in" style="text-align:center; margin-bottom:25px;">
    <h1 style="margin:0; font-size:2.5rem; font-weight:700; background: linear-gradient(135deg, #007AFF, #5856D6); -webkit-background-clip: text; -webkit-text-fill-color: transparent; letter-spacing:-0.02em;">
        🤖 Dynamic AI Chatbot
    </h1>
    <p style="margin:8px 0 0 0; font-size:1.1rem; font-weight:400; color:#6e6e73; letter-spacing:0.01em;">Intelligent • Contextual • Self-Learning • Analytics-Powered</p>
</div>
""", unsafe_allow_html=True)

# Sidebar - Persona Selection & Analytics
with st.sidebar:

    st.markdown("### 📊 Live Analytics")
    context_summary = context_mgr.get_context_summary()
    response_analytics = response_engine.get_response_analytics()
    emotion_analytics = emotion_analyzer.get_emotion_analytics()
    learning_analytics = learning_engine.get_learning_analytics()
    
    st.metric("Messages", context_summary["message_count"])
    st.metric("Current Persona", st.session_state.persona)
    st.metric("Sentiment", context_summary["sentiment"].title())
    
    # Learning Analytics
    if learning_analytics["total_interactions"] > 0:
        st.markdown("### 🧠 Learning Analytics")
        st.metric("Learning Score", learning_analytics["average_score"])
        st.metric("Error Rate", f"{learning_analytics['error_rate']:.1%}")
        st.metric("Improvement", learning_analytics["improvement_trend"].title())
        
        if learning_analytics["top_patterns"]:
            st.markdown("**Best Patterns:**")
            for pattern, score in learning_analytics["top_patterns"][:2]:
                st.caption(f"{pattern}: {score:.2f}")
    
    # Emotion Analytics
    if emotion_analytics["total_interactions"] > 0:
        st.markdown("### 😊 Emotion Analytics")
        st.metric("Current Emotion", emotion_analytics["current_emotion"].title())
        st.metric("Avg Intensity", emotion_analytics["average_intensity"])
        st.metric("Emotional Trend", emotion_analytics["trend"]["trend"].title())
    
    st.markdown("### 🤖 Response Engine")
    st.caption(f"FAQ Database: {response_analytics['faq_count']} entries")
    st.caption(f"Rule Patterns: {response_analytics['rule_patterns']} categories")
    st.caption(f"ML Templates: {response_analytics['ml_templates']} templates")
    
    # Analytics Dashboard Link
    st.markdown("---")
    st.markdown("### 📊 Full Analytics")
    st.info("Visit the Analytics Dashboard page for comprehensive insights and visualizations!")
    
    # Display extracted entities
    if context_summary["entities"]:
        st.markdown("### 🏷️ Detected Entities")
        for entity_type, entities in context_summary["entities"].items():
            if entities:
                st.caption(f"{entity_type}: {', '.join(set(entities))}")
    
    # Display conversation topics
    if context_summary["topics"]:
        st.markdown("### 💭 Topics")
        st.caption(f"{', '.join(set(context_summary['topics']))}")
    
    if st.button("🗑️ Clear Chat", use_container_width=True):
        context_mgr.clear_context()
        st.rerun()

# Display current persona with liquid glass styling
current_color = get_persona_color(st.session_state.persona)
current_emotion = st.session_state.get("dominant_emotion", "neutral")
emotion_emoji = {"joy": "😊", "sadness": "😢", "anger": "😠", "fear": "😰", "surprise": "😲", "disgust": "🤢", "trust": "🤝", "anticipation": "🤔", "neutral": "😐"}

learning_score = learning_analytics.get("average_score", 0.5)
learning_indicator = "🟢" if learning_score > 0.7 else "🟡" if learning_score > 0.4 else "🔴"

st.markdown(f"""
<div class="glass-card" style="text-align:center; margin-bottom:20px; background: linear-gradient(135deg, rgba(255,255,255,0.3), rgba(255,255,255,0.1)); border: 1px solid rgba(255,255,255,0.2);">
    <div style="font-size:1.1rem; font-weight:600; color:#1d1d1f; margin-bottom:8px;">
        Active Persona: <span style="color:{current_color}; font-weight:700;">{st.session_state.persona}</span>
    </div>
    <div style="display:flex; justify-content:center; gap:20px; font-size:0.95rem; color:#6e6e73;">
        <span>Mood: {emotion_emoji.get(current_emotion, '😐')} {current_emotion.title()}</span>
        <span>Learning: {learning_indicator} {learning_score:.2f}</span>
    </div>
</div>
""", unsafe_allow_html=True)

# Display chat messages in Apple Messages style
for i, message in enumerate(st.session_state.messages):
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        
        if "audio" in message and message["audio"] and message["role"] == "assistant":
            st.audio(message["audio"], format="audio/mp3")

# Chat input
if user_input := st.chat_input("💬 Express yourself..."):
    start_time = time.time()
    
    try:
        # Track user behavior
        analytics.track_user_behavior("message_sent", {
            "length": len(user_input),
            "persona": st.session_state.persona,
            "timestamp": datetime.now().isoformat()
        })
        
        # Process with enhanced NLP engine
        nlp_results = nlp.process_text(user_input)
        
        # Track emotion detection
        analytics.track_user_behavior("emotion_detected", {
            "emotion": nlp_results["dominant_emotion"],
            "sentiment": nlp_results["sentiment"],
            "intensity": nlp_results["emotion_intensity"]
        })
        
        # Update emotion history
        emotion_data = {
            "sentiment": nlp_results["sentiment"],
            "dominant_emotion": nlp_results["dominant_emotion"],
            "intensity": nlp_results["emotion_intensity"]
        }
        emotion_analyzer.update_emotion_history(emotion_data)
        
        # Get emotional response guidance
        emotion_guidance = emotion_analyzer.generate_emotional_response_guidance(
            emotion_data, nlp_results["intent"]
        )
        
        # Get optimal response strategy from learning engine
        learning_strategy = learning_engine.get_optimal_response_strategy(
            nlp_results["intent"], nlp_results["sentiment"], nlp_results
        )
        
        # Update context
        context_mgr.update_context(user_input, nlp_results)
        
        # Add user message with emotion data
        context_mgr.add_message(
            "user", 
            user_input,
            context=nlp_results["intent"],
            entities=nlp_results["entities"],
            sentiment=nlp_results["sentiment"],
            dominant_emotion=nlp_results["dominant_emotion"],
            emotion_intensity=nlp_results["emotion_intensity"],
            emotions=nlp_results["emotions"]
        )
        
        with st.chat_message("user"):
            emotion_class = f"emotion-{nlp_results['sentiment']}"
            st.markdown(user_input)
            

        
        # Generate emotionally-aware AI response
        conversation_history = context_mgr.get_conversation_history()
        
        # Generate base generative response with emotion context
        generative_response = generative_ai.generate_response(
            user_input=user_input,
            persona_prompt=get_persona_prompt(st.session_state.persona),
            conversation_history=conversation_history,
            intent=nlp_results["intent"],
            sentiment=nlp_results["sentiment"],
            entities=nlp_results["entities"]
        )
        
        # Apply hybrid response strategy with learning optimization
        final_response, response_type = response_engine.generate_response(
            user_input=user_input,
            intent=nlp_results["intent"],
            sentiment=nlp_results["sentiment"],
            entities=nlp_results["entities"],
            generative_response=generative_response,
            persona=st.session_state.persona
        )
        
        # Detect and handle errors
        error_type = learning_engine.detect_errors(user_input, final_response)
        error_handled = False
        
        if error_type:
            final_response = learning_engine.apply_fallback_mechanism(
                error_type, final_response, nlp_results
            )
            error_handled = True
            analytics.track_performance_metric("error", 1.0, {"error_type": error_type})
        
        # Apply emotional adaptation to response
        if emotion_guidance["emotional_acknowledgment"]:
            emotion_prefixes = {
                "sadness": "I can sense you're feeling down. ",
                "anger": "I understand you're frustrated. ",
                "fear": "I can see you're concerned about this. ",
                "joy": "I'm glad to hear your enthusiasm! "
            }
            prefix = emotion_prefixes.get(nlp_results["dominant_emotion"], "")
            final_response = prefix + final_response
        
        response = final_response
        
        # Calculate response time
        response_time = time.time() - start_time
        analytics.track_response_time(response_time, response_type)
        
        # Generate emotion-aware audio with error handling
        filename = asyncio.run(tts(response, st.session_state.persona, nlp_results["dominant_emotion"]))
        
        # Record interaction for learning
        interaction_id = learning_engine.record_interaction(
            user_input, nlp_results, response, response_type, st.session_state.persona
        )
        
        # Track performance metrics
        analytics.track_performance_metric("response_effectiveness", learning_strategy["confidence"], {
            "response_type": response_type,
            "intent": nlp_results["intent"],
            "sentiment": nlp_results["sentiment"]
        })
        
        # Add assistant message with comprehensive metadata
        context_mgr.add_message(
            "assistant", 
            response,
            audio=filename,
            persona=st.session_state.persona,
            response_type=response_type,
            emotion_adapted=emotion_guidance["emotional_acknowledgment"],
            learning_strategy=learning_strategy["preferred_strategy"],
            error_handled=error_handled,
            interaction_id=interaction_id
        )
        
        with st.chat_message("assistant"):
            st.markdown(response)
            if filename and os.path.exists(filename):
                st.audio(filename)
            

    
    except Exception as e:
        # Global error handling
        error_response = "I apologize, but I encountered an unexpected issue. Let me try to help you in a different way. Could you please rephrase your question?"
        
        # Track system error
        analytics.track_performance_metric("system_error", 1.0, {"error": str(e)})
        
        with st.chat_message("assistant"):
            st.markdown(error_response)
            st.caption("⚠️ Fallback response due to system error")
        
        # Record error for learning
        context_mgr.add_message(
            "assistant",
            error_response,
            persona=st.session_state.persona,
            response_type="Error_Fallback",
            error_handled=True
        )