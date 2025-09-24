"""
AI-Powered Response Generation Engine
Handles rule-based, ML-driven, generative AI, and FAQ responses
"""

import re
import json
from typing import Dict, List, Optional, Tuple
from datetime import datetime

class ResponseEngine:
    def __init__(self):
        self.faq_database = self._load_faq_database()
        self.rule_patterns = self._load_rule_patterns()
        self.response_templates = self._load_response_templates()
        
    def _load_faq_database(self) -> Dict:
        """Pre-trained FAQ responses for common queries"""
        return {
            "what is your name": "I'm a Dynamic AI Chatbot, an intelligent conversational assistant designed to help you with various tasks and questions.",
            "how are you": "I'm functioning perfectly and ready to assist you! How can I help you today?",
            "what can you do": "I can help with questions, provide information, assist with creative tasks, offer technical support, and engage in meaningful conversations across various topics.",
            "who created you": "I was created by Priyansh Yadav, a talented developer specializing in AI and machine learning. You can find more about the creator at https://github.com/Yuvraj-Raghav",
            "what time is it": f"The current time is {datetime.now().strftime('%H:%M:%S')}.",
            "what is ai": "AI (Artificial Intelligence) refers to computer systems that can perform tasks typically requiring human intelligence, such as learning, reasoning, and problem-solving.",
            "how does chatbot work": "I use natural language processing, machine learning, and generative AI to understand your input, analyze context, and generate appropriate responses based on my training and knowledge.",
            "goodbye": "Goodbye! It was great chatting with you. Feel free to return anytime you need assistance!",
            "thank you": "You're very welcome! I'm always here to help whenever you need assistance."
        }
    
    def _load_rule_patterns(self) -> Dict:
        """Rule-based response patterns"""
        return {
            "greeting": {
                "patterns": [r"hello", r"hi", r"hey", r"good morning", r"good afternoon"],
                "responses": [
                    "Hello! How can I assist you today?",
                    "Hi there! What can I help you with?",
                    "Hey! I'm here to help. What do you need?",
                    "Greetings! How may I be of service?"
                ]
            },
            "weather": {
                "patterns": [r"weather", r"temperature", r"forecast", r"rain", r"sunny"],
                "responses": [
                    "I don't have access to real-time weather data, but I'd recommend checking a weather app or website for current conditions in your area.",
                    "For accurate weather information, please check your local weather service or a reliable weather application."
                ]
            },
            "math": {
                "patterns": [r"calculate", r"math", r"equation", r"solve", r"\d+\s*[\+\-\*\/]\s*\d+"],
                "responses": [
                    "I can help with mathematical calculations! Please provide the specific equation or problem you'd like me to solve.",
                    "I'm ready to assist with math problems. What calculation would you like me to perform?"
                ]
            },
            "time": {
                "patterns": [r"time", r"clock", r"hour", r"minute"],
                "responses": [
                    f"The current time is {datetime.now().strftime('%H:%M:%S')} on {datetime.now().strftime('%Y-%m-%d')}."
                ]
            }
        }
    
    def _load_response_templates(self) -> Dict:
        """ML-driven response templates based on intent and context"""
        return {
            "question": {
                "high_confidence": "Based on my knowledge, {response}. Is there anything specific about this topic you'd like me to elaborate on?",
                "medium_confidence": "Here's what I can tell you: {response}. Would you like me to provide more details?",
                "low_confidence": "I'll do my best to answer: {response}. Please let me know if you need clarification or have follow-up questions."
            },
            "request": {
                "positive_sentiment": "I'd be happy to help you with that! {response}",
                "neutral_sentiment": "Certainly, I can assist with that. {response}",
                "negative_sentiment": "I understand this might be frustrating. Let me help you: {response}"
            },
            "complaint": {
                "high_priority": "I'm sorry to hear about this issue. Let me help you resolve it immediately: {response}",
                "medium_priority": "I understand your concern. Here's how we can address this: {response}",
                "low_priority": "Thank you for bringing this to my attention. {response}"
            },
            "creative": {
                "story": "Here's a creative story for you: {response}",
                "poem": "I've crafted this poem: {response}",
                "idea": "Here's a creative idea: {response}"
            }
        }
    
    def check_faq_match(self, user_input: str) -> Optional[str]:
        """Check if input matches FAQ database"""
        user_input_lower = user_input.lower().strip()
        
        # Direct match
        if user_input_lower in self.faq_database:
            return self.faq_database[user_input_lower]
        
        # Fuzzy matching for FAQ
        for faq_question, faq_answer in self.faq_database.items():
            if self._calculate_similarity(user_input_lower, faq_question) > 0.8:
                return faq_answer
        
        return None
    
    def check_rule_based_response(self, user_input: str, intent: str) -> Optional[str]:
        """Generate rule-based responses using pattern matching"""
        user_input_lower = user_input.lower()
        
        # Check intent-specific patterns first
        if intent in self.rule_patterns:
            patterns = self.rule_patterns[intent]["patterns"]
            for pattern in patterns:
                if re.search(pattern, user_input_lower):
                    responses = self.rule_patterns[intent]["responses"]
                    return responses[hash(user_input) % len(responses)]
        
        # Check all patterns if no intent match
        for category, data in self.rule_patterns.items():
            patterns = data["patterns"]
            for pattern in patterns:
                if re.search(pattern, user_input_lower):
                    responses = data["responses"]
                    return responses[hash(user_input) % len(responses)]
        
        return None
    
    def apply_ml_template(self, response: str, intent: str, sentiment: str, confidence: float = 0.8) -> str:
        """Apply ML-driven response templates based on context"""
        if intent not in self.response_templates:
            return response
        
        templates = self.response_templates[intent]
        
        # Select template based on confidence and sentiment
        if intent == "question":
            if confidence > 0.8:
                template = templates["high_confidence"]
            elif confidence > 0.5:
                template = templates["medium_confidence"]
            else:
                template = templates["low_confidence"]
        elif intent in ["request", "complaint"]:
            template = templates.get(f"{sentiment}_sentiment", templates.get("neutral_sentiment", "{response}"))
        else:
            template = list(templates.values())[0] if templates else "{response}"
        
        return template.format(response=response)
    
    def generate_response(self, user_input: str, intent: str, sentiment: str, entities: Dict, 
                         generative_response: str, persona: str) -> Tuple[str, str]:
        """
        Hybrid response generation strategy
        Returns: (response, response_type)
        """
        
        # 1. Check FAQ first (fastest)
        faq_response = self.check_faq_match(user_input)
        if faq_response:
            return faq_response, "FAQ"
        
        # 2. Check rule-based responses
        rule_response = self.check_rule_based_response(user_input, intent)
        if rule_response:
            return rule_response, "Rule-Based"
        
        # 3. Apply ML template to generative response
        if generative_response:
            confidence = self._calculate_response_confidence(user_input, intent, entities)
            ml_response = self.apply_ml_template(generative_response, intent, sentiment, confidence)
            return ml_response, "ML-Enhanced"
        
        # 4. Fallback to basic generative response
        return generative_response or "I'm here to help! Could you please rephrase your question?", "Generative"
    
    def _calculate_similarity(self, text1: str, text2: str) -> float:
        """Simple similarity calculation"""
        words1 = set(text1.split())
        words2 = set(text2.split())
        intersection = words1.intersection(words2)
        union = words1.union(words2)
        return len(intersection) / len(union) if union else 0
    
    def _calculate_response_confidence(self, user_input: str, intent: str, entities: Dict) -> float:
        """Calculate confidence score for ML template selection"""
        confidence = 0.5  # Base confidence
        
        # Boost confidence based on entities
        if entities:
            confidence += 0.2
        
        # Boost confidence based on intent clarity
        if intent in ["question", "request", "information"]:
            confidence += 0.2
        
        # Boost confidence based on input length and structure
        if len(user_input.split()) > 3:
            confidence += 0.1
        
        return min(confidence, 1.0)
    
    def get_response_analytics(self) -> Dict:
        """Get analytics about response generation"""
        return {
            "faq_count": len(self.faq_database),
            "rule_patterns": len(self.rule_patterns),
            "ml_templates": sum(len(templates) for templates in self.response_templates.values()),
            "supported_intents": list(self.response_templates.keys())
        }