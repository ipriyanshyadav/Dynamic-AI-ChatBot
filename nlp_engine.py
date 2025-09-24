"""
NLP Engine for Dynamic AI Chatbot
Handles Intent Recognition, Named Entity Recognition, and Sentiment Analysis
"""

import re
from collections import defaultdict

class NLPEngine:
    def __init__(self):
        self.intent_patterns = {
            "greeting": ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"],
            "question": ["what", "how", "why", "when", "where", "who", "?"],
            "request": ["please", "can you", "could you", "would you", "help me"],
            "complaint": ["problem", "issue", "error", "bug", "wrong", "not working", "broken"],
            "compliment": ["great", "awesome", "excellent", "amazing", "wonderful", "fantastic"],
            "booking": ["book", "reserve", "schedule", "appointment", "meeting"],
            "information": ["tell me", "explain", "describe", "information about", "details"],
            "creative": ["story", "poem", "creative", "imagine", "design", "write"],
            "goodbye": ["bye", "goodbye", "see you", "farewell", "talk later"]
        }
        
        self.entity_patterns = {
            "PERSON": r'\b[A-Z][a-z]+ [A-Z][a-z]+\b',
            "LOCATION": r'\b(?:in|at|from|to) ([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\b',
            "DATE": r'\b(?:today|tomorrow|yesterday|\d{1,2}/\d{1,2}/\d{4}|\d{1,2}-\d{1,2}-\d{4})\b',
            "TIME": r'\b\d{1,2}:\d{2}(?:\s*(?:AM|PM))?\b',
            "EMAIL": r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            "PHONE": r'\b\d{3}-\d{3}-\d{4}|\(\d{3}\)\s*\d{3}-\d{4}\b',
            "ORGANIZATION": r'\b[A-Z][a-z]+ (?:Inc|Corp|LLC|Ltd|Company|Organization)\b'
        }

    def extract_entities(self, text):
        """Named Entity Recognition using regex patterns"""
        entities = {}
        for entity_type, pattern in self.entity_patterns.items():
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                entities[entity_type] = matches
        return entities

    def recognize_intent(self, text):
        """Multi-layered intent classification"""
        text_lower = text.lower()
        detected_intents = []
        
        for intent, keywords in self.intent_patterns.items():
            if any(keyword in text_lower for keyword in keywords):
                detected_intents.append(intent)
        
        return detected_intents[0] if detected_intents else "general"

    def analyze_sentiment(self, text):
        """Enhanced sentiment analysis with emotion integration"""
        from emotion_analyzer import EmotionAnalyzer
        
        # Use emotion analyzer for advanced sentiment analysis
        emotion_analyzer = EmotionAnalyzer()
        emotion_data = emotion_analyzer.analyze_sentiment_advanced(text)
        
        return emotion_data["sentiment"]

    def extract_topics(self, text):
        """Extract conversation topics"""
        topics = re.findall(r'\b(?:about|regarding|concerning)\s+(\w+)\b', text.lower())
        return topics

    def process_text(self, text):
        """Complete NLP processing pipeline with emotion analysis"""
        from emotion_analyzer import EmotionAnalyzer
        
        emotion_analyzer = EmotionAnalyzer()
        emotion_data = emotion_analyzer.analyze_sentiment_advanced(text)
        
        return {
            "intent": self.recognize_intent(text),
            "entities": self.extract_entities(text),
            "sentiment": emotion_data["sentiment"],
            "topics": self.extract_topics(text),
            "emotions": emotion_data["emotions"],
            "dominant_emotion": emotion_data["dominant_emotion"],
            "emotion_intensity": emotion_data["intensity"],
            "emotional_complexity": emotion_data["emotional_complexity"]
        }