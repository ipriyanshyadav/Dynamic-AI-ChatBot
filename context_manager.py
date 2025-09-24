"""
Context Manager for Dynamic AI Chatbot
Handles conversation memory, context tracking, and session management
"""

from datetime import datetime
from collections import defaultdict
import streamlit as st

class ContextManager:
    def __init__(self):
        self.initialize_session_state()
    
    def initialize_session_state(self):
        """Initialize all session state variables"""
        if "messages" not in st.session_state:
            st.session_state.messages = []
        if "entities" not in st.session_state:
            st.session_state.entities = defaultdict(list)
        if "conversation_context" not in st.session_state:
            st.session_state.conversation_context = {"topics": [], "sentiment": "neutral"}
        if "context_memory" not in st.session_state:
            st.session_state.context_memory = {}

    def update_context(self, user_input, nlp_results):
        """Update conversation context with new information"""
        # Store context with timestamp
        timestamp = datetime.now().isoformat()
        st.session_state.context_memory[timestamp] = {
            "input": user_input,
            "intent": nlp_results["intent"],
            "entities": nlp_results["entities"],
            "sentiment": nlp_results["sentiment"],
            "persona": st.session_state.get("persona", "Assistant")
        }
        
        # Update topics
        if nlp_results["topics"]:
            st.session_state.conversation_context["topics"].extend(nlp_results["topics"])
        
        # Update sentiment
        st.session_state.conversation_context["sentiment"] = nlp_results["sentiment"]
        
        # Store entities
        for entity_type, entity_list in nlp_results["entities"].items():
            st.session_state.entities[entity_type].extend(entity_list)
        
        # Keep only recent topics (last 5)
        st.session_state.conversation_context["topics"] = st.session_state.conversation_context["topics"][-5:]

    def add_message(self, role, content, **kwargs):
        """Add message to conversation history"""
        message = {
            "role": role,
            "content": content,
            **kwargs
        }
        st.session_state.messages.append(message)

    def get_conversation_history(self):
        """Get formatted conversation history for LLM"""
        history = []
        for msg in st.session_state.messages[:-1]:  # Exclude current message
            if msg["role"] == "user":
                history.append({"role": "user", "content": msg["content"]})
            else:
                history.append({"role": "assistant", "content": msg["content"]})
        return history

    def clear_context(self):
        """Clear all conversation context"""
        st.session_state.messages = []
        st.session_state.context_memory = {}
        st.session_state.entities = defaultdict(list)
        st.session_state.conversation_context = {"topics": [], "sentiment": "neutral"}

    def get_context_summary(self):
        """Get summary of current conversation context"""
        return {
            "message_count": len(st.session_state.messages),
            "entities": dict(st.session_state.entities),
            "topics": st.session_state.conversation_context["topics"],
            "sentiment": st.session_state.conversation_context["sentiment"]
        }