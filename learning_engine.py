"""
Self-Learning & Adaptive AI Engine
Implements reinforcement learning, interaction-based improvement, and error handling
"""

import json
import numpy as np
from datetime import datetime
from collections import defaultdict, deque
from typing import Dict, List, Tuple, Optional
import streamlit as st

class LearningEngine:
    def __init__(self):
        self.initialize_learning_state()
        self.learning_rate = 0.1
        self.discount_factor = 0.9
        self.exploration_rate = 0.1
        
        # Error patterns and fallbacks
        self.error_patterns = {
            "api_error": ["error", "failed", "timeout", "connection"],
            "understanding_error": ["don't understand", "unclear", "confusing"],
            "response_error": ["wrong", "incorrect", "not helpful", "bad answer"]
        }
        
        self.fallback_responses = {
            "api_error": "I'm experiencing technical difficulties. Let me try a different approach.",
            "understanding_error": "I'm not sure I understood that correctly. Could you rephrase your question?",
            "response_error": "I apologize if my previous response wasn't helpful. Let me try to provide better assistance.",
            "general": "I'm here to help! Could you provide more details about what you're looking for?"
        }
    
    def initialize_learning_state(self):
        """Initialize learning-related session state"""
        if "learning_data" not in st.session_state:
            st.session_state.learning_data = {
                "interaction_history": [],
                "response_scores": defaultdict(list),
                "pattern_success": defaultdict(float),
                "error_count": defaultdict(int),
                "improvement_metrics": [],
                "feedback_history": []
            }
        
        if "adaptive_weights" not in st.session_state:
            st.session_state.adaptive_weights = {
                "intent_accuracy": 1.0,
                "sentiment_match": 1.0,
                "response_relevance": 1.0,
                "user_satisfaction": 1.0
            }
    
    def record_interaction(self, user_input: str, nlp_results: Dict, response: str, 
                          response_type: str, persona: str) -> str:
        """Record interaction for learning analysis"""
        interaction_id = f"int_{len(st.session_state.learning_data['interaction_history'])}"
        
        interaction = {
            "id": interaction_id,
            "timestamp": datetime.now().isoformat(),
            "user_input": user_input,
            "intent": nlp_results["intent"],
            "sentiment": nlp_results["sentiment"],
            "entities": nlp_results.get("entities", {}),
            "response": response,
            "response_type": response_type,
            "persona": persona,
            "success_score": None,  # To be updated with feedback
            "error_detected": False
        }
        
        st.session_state.learning_data["interaction_history"].append(interaction)
        
        # Keep only recent interactions (last 100)
        if len(st.session_state.learning_data["interaction_history"]) > 100:
            st.session_state.learning_data["interaction_history"] = \
                st.session_state.learning_data["interaction_history"][-100:]
        
        return interaction_id
    
    def detect_errors(self, user_input: str, response: str) -> Optional[str]:
        """Detect potential errors in interaction"""
        user_lower = user_input.lower()
        
        # Check for error indicators in user input
        for error_type, patterns in self.error_patterns.items():
            if any(pattern in user_lower for pattern in patterns):
                st.session_state.learning_data["error_count"][error_type] += 1
                return error_type
        
        # Check response quality indicators
        if len(response) < 10:
            return "response_error"
        
        if "error" in response.lower() or "sorry" in response.lower():
            return "api_error"
        
        return None
    
    def apply_fallback_mechanism(self, error_type: str, original_response: str, 
                                context: Dict) -> str:
        """Apply appropriate fallback response"""
        fallback = self.fallback_responses.get(error_type, self.fallback_responses["general"])
        
        # Enhance fallback with context
        if context.get("intent") == "question":
            fallback += " What specific information are you looking for?"
        elif context.get("sentiment") == "negative":
            fallback = "I understand your frustration. " + fallback
        
        return fallback
    
    def calculate_response_score(self, interaction: Dict, feedback: Optional[str] = None) -> float:
        """Calculate response quality score using multiple factors"""
        score = 0.5  # Base score
        
        # Intent matching bonus
        if interaction["intent"] in ["question", "request", "information"]:
            score += 0.2
        
        # Response type effectiveness
        response_type_scores = {
            "FAQ": 0.9, "Rule-Based": 0.8, "ML-Enhanced": 0.7, "Generative": 0.6
        }
        score += response_type_scores.get(interaction["response_type"], 0.5) * 0.2
        
        # Response length appropriateness
        response_length = len(interaction["response"])
        if 50 <= response_length <= 300:
            score += 0.1
        
        # User feedback integration
        if feedback:
            feedback_scores = {
                "helpful": 0.3, "good": 0.2, "ok": 0.1,
                "bad": -0.2, "unhelpful": -0.3, "wrong": -0.4
            }
            for key, value in feedback_scores.items():
                if key in feedback.lower():
                    score += value
                    break
        
        return max(0.0, min(1.0, score))
    
    def update_adaptive_weights(self, interaction_scores: List[float]):
        """Update adaptive weights based on recent performance"""
        if len(interaction_scores) < 5:
            return
        
        avg_score = np.mean(interaction_scores[-10:])  # Last 10 interactions
        
        # Adjust weights based on performance
        if avg_score > 0.7:
            # Good performance - slight exploration
            for key in st.session_state.adaptive_weights:
                st.session_state.adaptive_weights[key] *= 1.02
        elif avg_score < 0.4:
            # Poor performance - adjust strategy
            st.session_state.adaptive_weights["response_relevance"] *= 1.1
            st.session_state.adaptive_weights["user_satisfaction"] *= 1.15
        
        # Normalize weights
        total_weight = sum(st.session_state.adaptive_weights.values())
        for key in st.session_state.adaptive_weights:
            st.session_state.adaptive_weights[key] /= total_weight
    
    def learn_from_patterns(self):
        """Analyze interaction patterns and update learning"""
        history = st.session_state.learning_data["interaction_history"]
        if len(history) < 5:
            return
        
        # Analyze successful patterns
        successful_interactions = [i for i in history[-20:] if i.get("success_score", 0) > 0.6]
        
        for interaction in successful_interactions:
            pattern_key = f"{interaction['intent']}_{interaction['response_type']}"
            current_score = st.session_state.learning_data["pattern_success"][pattern_key]
            new_score = interaction.get("success_score", 0.5)
            
            # Update pattern success with learning rate
            st.session_state.learning_data["pattern_success"][pattern_key] = \
                current_score + self.learning_rate * (new_score - current_score)
    
    def get_optimal_response_strategy(self, intent: str, sentiment: str, 
                                    context: Dict) -> Dict:
        """Determine optimal response strategy based on learning"""
        strategies = {
            "FAQ": 0.3, "Rule-Based": 0.3, "ML-Enhanced": 0.2, "Generative": 0.2
        }
        
        # Adjust based on learned patterns
        for pattern, success_rate in st.session_state.learning_data["pattern_success"].items():
            if intent in pattern:
                response_type = pattern.split("_")[-1]
                if response_type in strategies:
                    strategies[response_type] += success_rate * 0.3
        
        # Adjust based on sentiment
        if sentiment == "negative":
            strategies["ML-Enhanced"] += 0.2  # More empathetic responses
        elif sentiment == "positive":
            strategies["Generative"] += 0.1  # More creative responses
        
        # Select strategy (with some exploration)
        if np.random.random() < self.exploration_rate:
            selected_strategy = np.random.choice(list(strategies.keys()))
        else:
            selected_strategy = max(strategies.items(), key=lambda x: x[1])[0]
        
        return {
            "preferred_strategy": selected_strategy,
            "confidence": strategies[selected_strategy],
            "strategies": strategies
        }
    
    def process_user_feedback(self, interaction_id: str, feedback_type: str):
        """Process explicit user feedback for learning"""
        # Find interaction
        interaction = None
        for i in st.session_state.learning_data["interaction_history"]:
            if i["id"] == interaction_id:
                interaction = i
                break
        
        if not interaction:
            return
        
        # Calculate score based on feedback
        feedback_scores = {
            "thumbs_up": 0.8, "thumbs_down": 0.2,
            "helpful": 0.9, "not_helpful": 0.1,
            "accurate": 0.9, "inaccurate": 0.1
        }
        
        score = feedback_scores.get(feedback_type, 0.5)
        interaction["success_score"] = score
        
        # Record feedback
        st.session_state.learning_data["feedback_history"].append({
            "interaction_id": interaction_id,
            "feedback_type": feedback_type,
            "timestamp": datetime.now().isoformat()
        })
        
        # Update learning
        self.learn_from_patterns()
        
        # Update response scores for this pattern
        pattern_key = f"{interaction['intent']}_{interaction['response_type']}"
        st.session_state.learning_data["response_scores"][pattern_key].append(score)
    
    def get_learning_analytics(self) -> Dict:
        """Get comprehensive learning analytics"""
        history = st.session_state.learning_data["interaction_history"]
        
        if not history:
            return {"total_interactions": 0}
        
        # Calculate metrics
        total_interactions = len(history)
        scored_interactions = [i for i in history if i.get("success_score") is not None]
        
        avg_score = np.mean([i["success_score"] for i in scored_interactions]) if scored_interactions else 0.5
        
        # Error analysis
        total_errors = sum(st.session_state.learning_data["error_count"].values())
        error_rate = total_errors / total_interactions if total_interactions > 0 else 0
        
        # Pattern success analysis
        top_patterns = sorted(
            st.session_state.learning_data["pattern_success"].items(),
            key=lambda x: x[1], reverse=True
        )[:5]
        
        # Learning progress
        recent_scores = [i.get("success_score", 0.5) for i in history[-10:]]
        improvement_trend = "improving" if len(recent_scores) > 5 and \
                           np.mean(recent_scores[-5:]) > np.mean(recent_scores[:5]) else "stable"
        
        return {
            "total_interactions": total_interactions,
            "average_score": round(avg_score, 3),
            "error_rate": round(error_rate, 3),
            "improvement_trend": improvement_trend,
            "top_patterns": top_patterns,
            "adaptive_weights": st.session_state.adaptive_weights,
            "feedback_count": len(st.session_state.learning_data["feedback_history"]),
            "exploration_rate": self.exploration_rate
        }
    
    def export_learning_data(self) -> str:
        """Export learning data for analysis"""
        return json.dumps(st.session_state.learning_data, indent=2, default=str)