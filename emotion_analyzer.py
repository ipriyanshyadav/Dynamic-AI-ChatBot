"""
Advanced Sentiment Analysis & Emotion Detection Engine
Detects emotions, analyzes sentiment patterns, and provides emotional intelligence
"""

import re
from typing import Dict, List, Tuple
from collections import defaultdict, Counter
import streamlit as st

class EmotionAnalyzer:
    def __init__(self):
        self.emotion_keywords = {
            "joy": ["happy", "excited", "thrilled", "delighted", "cheerful", "elated", "joyful", "pleased", "glad", "content"],
            "sadness": ["sad", "depressed", "down", "blue", "melancholy", "sorrowful", "grief", "disappointed", "dejected"],
            "anger": ["angry", "furious", "mad", "irritated", "annoyed", "frustrated", "rage", "outraged", "livid"],
            "fear": ["scared", "afraid", "terrified", "anxious", "worried", "nervous", "panic", "frightened", "concerned"],
            "surprise": ["surprised", "shocked", "amazed", "astonished", "stunned", "bewildered", "startled"],
            "disgust": ["disgusted", "revolted", "repulsed", "sick", "nauseated", "appalled", "horrified"],
            "trust": ["trust", "confident", "secure", "reliable", "faith", "believe", "certain", "sure"],
            "anticipation": ["excited", "eager", "hopeful", "optimistic", "looking forward", "anticipating", "expecting"]
        }
        
        self.sentiment_intensifiers = {
            "very": 1.5, "extremely": 2.0, "really": 1.3, "quite": 1.2, "somewhat": 0.8,
            "slightly": 0.7, "incredibly": 2.0, "absolutely": 1.8, "totally": 1.6
        }
        
        self.emotional_patterns = {
            "exclamation": r'[!]{1,3}',
            "question_concern": r'\?{1,3}',
            "caps_emphasis": r'[A-Z]{3,}',
            "repeated_letters": r'(.)\1{2,}',
            "ellipsis": r'\.{3,}'
        }
        
        self.initialize_emotion_history()
    
    def initialize_emotion_history(self):
        """Initialize emotion tracking in session state"""
        if "emotion_history" not in st.session_state:
            st.session_state.emotion_history = []
        if "dominant_emotion" not in st.session_state:
            st.session_state.dominant_emotion = "neutral"
        if "emotion_intensity" not in st.session_state:
            st.session_state.emotion_intensity = 0.5
    
    def detect_emotions(self, text: str) -> Dict[str, float]:
        """Detect multiple emotions with confidence scores"""
        text_lower = text.lower()
        emotion_scores = defaultdict(float)
        
        # Base emotion detection
        for emotion, keywords in self.emotion_keywords.items():
            for keyword in keywords:
                if keyword in text_lower:
                    emotion_scores[emotion] += 1.0
        
        # Apply intensifiers
        for intensifier, multiplier in self.sentiment_intensifiers.items():
            if intensifier in text_lower:
                for emotion in emotion_scores:
                    emotion_scores[emotion] *= multiplier
        
        # Pattern-based emotion enhancement
        emotion_scores = self._apply_pattern_analysis(text, emotion_scores)
        
        # Normalize scores
        if emotion_scores:
            max_score = max(emotion_scores.values())
            emotion_scores = {k: v/max_score for k, v in emotion_scores.items()}
        
        return dict(emotion_scores)
    
    def _apply_pattern_analysis(self, text: str, emotion_scores: Dict) -> Dict:
        """Apply pattern-based emotion analysis"""
        
        # Exclamation marks suggest excitement or strong emotion
        if re.search(self.emotional_patterns["exclamation"], text):
            emotion_scores["joy"] += 0.3
            emotion_scores["anger"] += 0.2
        
        # Multiple question marks suggest concern or confusion
        if re.search(self.emotional_patterns["question_concern"], text):
            emotion_scores["fear"] += 0.2
            emotion_scores["surprise"] += 0.2
        
        # ALL CAPS suggests strong emotion
        if re.search(self.emotional_patterns["caps_emphasis"], text):
            emotion_scores["anger"] += 0.4
            emotion_scores["joy"] += 0.2
        
        # Repeated letters suggest emphasis
        if re.search(self.emotional_patterns["repeated_letters"], text):
            emotion_scores["joy"] += 0.2
            emotion_scores["surprise"] += 0.2
        
        # Ellipsis suggests hesitation or sadness
        if re.search(self.emotional_patterns["ellipsis"], text):
            emotion_scores["sadness"] += 0.2
            emotion_scores["fear"] += 0.1
        
        return emotion_scores
    
    def analyze_sentiment_advanced(self, text: str) -> Dict:
        """Advanced sentiment analysis with emotion context"""
        emotions = self.detect_emotions(text)
        
        # Calculate sentiment based on emotions
        positive_emotions = ["joy", "trust", "anticipation"]
        negative_emotions = ["sadness", "anger", "fear", "disgust"]
        neutral_emotions = ["surprise"]
        
        positive_score = sum(emotions.get(e, 0) for e in positive_emotions)
        negative_score = sum(emotions.get(e, 0) for e in negative_emotions)
        neutral_score = sum(emotions.get(e, 0) for e in neutral_emotions)
        
        # Determine primary sentiment
        if positive_score > negative_score and positive_score > neutral_score:
            sentiment = "positive"
            intensity = min(positive_score, 1.0)
        elif negative_score > positive_score and negative_score > neutral_score:
            sentiment = "negative"
            intensity = min(negative_score, 1.0)
        else:
            sentiment = "neutral"
            intensity = 0.5
        
        # Get dominant emotion
        dominant_emotion = max(emotions.items(), key=lambda x: x[1])[0] if emotions else "neutral"
        
        return {
            "sentiment": sentiment,
            "intensity": intensity,
            "emotions": emotions,
            "dominant_emotion": dominant_emotion,
            "emotional_complexity": len([e for e in emotions.values() if e > 0.3])
        }
    
    def update_emotion_history(self, emotion_data: Dict):
        """Track emotion patterns over conversation"""
        st.session_state.emotion_history.append({
            "sentiment": emotion_data["sentiment"],
            "dominant_emotion": emotion_data["dominant_emotion"],
            "intensity": emotion_data["intensity"],
            "timestamp": len(st.session_state.emotion_history)
        })
        
        # Update session emotion state
        st.session_state.dominant_emotion = emotion_data["dominant_emotion"]
        st.session_state.emotion_intensity = emotion_data["intensity"]
        
        # Keep only recent history (last 10 interactions)
        if len(st.session_state.emotion_history) > 10:
            st.session_state.emotion_history = st.session_state.emotion_history[-10:]
    
    def get_emotion_trend(self) -> Dict:
        """Analyze emotional trends in conversation"""
        if not st.session_state.emotion_history:
            return {"trend": "stable", "pattern": "neutral"}
        
        recent_sentiments = [h["sentiment"] for h in st.session_state.emotion_history[-5:]]
        recent_emotions = [h["dominant_emotion"] for h in st.session_state.emotion_history[-5:]]
        
        # Analyze sentiment trend
        positive_count = recent_sentiments.count("positive")
        negative_count = recent_sentiments.count("negative")
        
        if positive_count > negative_count:
            trend = "improving"
        elif negative_count > positive_count:
            trend = "declining"
        else:
            trend = "stable"
        
        # Most common emotion
        emotion_counter = Counter(recent_emotions)
        dominant_pattern = emotion_counter.most_common(1)[0][0] if emotion_counter else "neutral"
        
        return {
            "trend": trend,
            "pattern": dominant_pattern,
            "stability": len(set(recent_emotions)) <= 2
        }
    
    def generate_emotional_response_guidance(self, emotion_data: Dict, intent: str) -> Dict:
        """Generate guidance for emotionally appropriate responses"""
        
        sentiment = emotion_data["sentiment"]
        dominant_emotion = emotion_data["dominant_emotion"]
        intensity = emotion_data["intensity"]
        
        guidance = {
            "tone": "neutral",
            "empathy_level": "medium",
            "response_style": "standard",
            "emotional_acknowledgment": False
        }
        
        # Adjust based on sentiment and emotion
        if sentiment == "negative":
            if dominant_emotion in ["sadness", "fear"]:
                guidance.update({
                    "tone": "gentle",
                    "empathy_level": "high",
                    "response_style": "supportive",
                    "emotional_acknowledgment": True
                })
            elif dominant_emotion == "anger":
                guidance.update({
                    "tone": "calm",
                    "empathy_level": "high",
                    "response_style": "de-escalating",
                    "emotional_acknowledgment": True
                })
        
        elif sentiment == "positive":
            if dominant_emotion == "joy":
                guidance.update({
                    "tone": "enthusiastic",
                    "empathy_level": "medium",
                    "response_style": "encouraging",
                    "emotional_acknowledgment": False
                })
        
        # Adjust for high intensity emotions
        if intensity > 0.7:
            guidance["empathy_level"] = "high"
            guidance["emotional_acknowledgment"] = True
        
        return guidance
    
    def get_emotion_analytics(self) -> Dict:
        """Get comprehensive emotion analytics"""
        if not st.session_state.emotion_history:
            return {"total_interactions": 0}
        
        history = st.session_state.emotion_history
        
        # Sentiment distribution
        sentiments = [h["sentiment"] for h in history]
        sentiment_dist = Counter(sentiments)
        
        # Emotion distribution
        emotions = [h["dominant_emotion"] for h in history]
        emotion_dist = Counter(emotions)
        
        # Average intensity
        avg_intensity = sum(h["intensity"] for h in history) / len(history)
        
        # Emotional volatility (how much emotions change)
        volatility = len(set(emotions)) / len(emotions) if emotions else 0
        
        return {
            "total_interactions": len(history),
            "sentiment_distribution": dict(sentiment_dist),
            "emotion_distribution": dict(emotion_dist),
            "average_intensity": round(avg_intensity, 2),
            "emotional_volatility": round(volatility, 2),
            "current_emotion": st.session_state.dominant_emotion,
            "trend": self.get_emotion_trend()
        }