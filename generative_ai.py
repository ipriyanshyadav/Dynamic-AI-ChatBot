"""
Enhanced Generative AI Module
Advanced GPT-based response generation with context awareness
"""

from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_google_genai import ChatGoogleGenerativeAI
from typing import List, Dict, Optional
import json

class GenerativeAI:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            google_api_key=api_key,
            temperature=0.7,
        )
        self.creative_llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            google_api_key=api_key,
            temperature=0.9,  # Higher creativity
        )
        self.analytical_llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            google_api_key=api_key,
            temperature=0.3,  # Lower creativity, more focused
        )
    
    def create_enhanced_prompt(self, persona_prompt: str, intent: str, sentiment: str, entities: Dict) -> ChatPromptTemplate:
        """Create context-aware prompt template"""
        
        context_instructions = f"""
        Context Analysis:
        - User Intent: {intent}
        - Sentiment: {sentiment}
        - Detected Entities: {json.dumps(entities) if entities else 'None'}
        
        Response Guidelines:
        - Adapt your tone to match the user's sentiment
        - Reference detected entities when relevant
        - Provide intent-appropriate responses
        - Maintain your persona characteristics
        """
        
        enhanced_prompt = f"{persona_prompt}\n\n{context_instructions}"
        
        return ChatPromptTemplate.from_messages([
            ("system", enhanced_prompt),
            (MessagesPlaceholder(variable_name="history")),
            ("user", "{input}")
        ])
    
    def generate_response(self, user_input: str, persona_prompt: str, conversation_history: List, 
                         intent: str, sentiment: str, entities: Dict) -> str:
        """Generate contextual AI response"""
        
        # Select appropriate LLM based on intent
        selected_llm = self._select_llm_by_intent(intent)
        
        # Create enhanced prompt
        prompt_template = self.create_enhanced_prompt(persona_prompt, intent, sentiment, entities)
        
        # Create chain
        chain = prompt_template | selected_llm | StrOutputParser()
        
        # Convert conversation history
        langchain_history = []
        for msg in conversation_history:
            if msg["role"] == "user":
                langchain_history.append(HumanMessage(content=msg["content"]))
            else:
                langchain_history.append(AIMessage(content=msg["content"]))
        
        # Generate response
        try:
            response = chain.invoke({
                "input": user_input,
                "history": langchain_history
            })
            return response
        except Exception as e:
            return f"I apologize, but I encountered an issue generating a response. Please try rephrasing your question."
    
    def generate_creative_response(self, user_input: str, persona_prompt: str, creative_type: str = "story") -> str:
        """Generate creative content with high creativity settings"""
        
        creative_prompts = {
            "story": f"{persona_prompt}\n\nCreate an engaging story based on the user's request. Be imaginative and creative.",
            "poem": f"{persona_prompt}\n\nWrite a beautiful poem based on the user's request. Use creative language and imagery.",
            "idea": f"{persona_prompt}\n\nGenerate innovative and creative ideas based on the user's request.",
            "design": f"{persona_prompt}\n\nProvide creative design suggestions and concepts based on the user's request."
        }
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", creative_prompts.get(creative_type, creative_prompts["story"])),
            ("user", "{input}")
        ])
        
        chain = prompt | self.creative_llm | StrOutputParser()
        
        try:
            return chain.invoke({"input": user_input})
        except Exception as e:
            return "I'd love to help with your creative request! Could you provide a bit more detail about what you're looking for?"
    
    def generate_analytical_response(self, user_input: str, persona_prompt: str, entities: Dict) -> str:
        """Generate analytical, fact-based responses"""
        
        analytical_prompt = f"""
        {persona_prompt}
        
        Provide detailed, analytical responses with:
        - Factual accuracy
        - Logical structure
        - Evidence-based reasoning
        - Technical depth when appropriate
        
        Detected entities to consider: {json.dumps(entities) if entities else 'None'}
        """
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", analytical_prompt),
            ("user", "{input}")
        ])
        
        chain = prompt | self.analytical_llm | StrOutputParser()
        
        try:
            return chain.invoke({"input": user_input})
        except Exception as e:
            return "I'll provide you with a detailed analysis. Could you please clarify what specific information you're looking for?"
    
    def _select_llm_by_intent(self, intent: str):
        """Select appropriate LLM based on user intent"""
        creative_intents = ["creative", "story", "poem", "imagine"]
        analytical_intents = ["question", "information", "expert", "technical"]
        
        if intent in creative_intents:
            return self.creative_llm
        elif intent in analytical_intents:
            return self.analytical_llm
        else:
            return self.llm
    
    def enhance_response_with_context(self, base_response: str, context: Dict) -> str:
        """Enhance response with additional context"""
        
        enhancement_prompt = f"""
        Enhance this response with the provided context:
        
        Base Response: {base_response}
        Context: {json.dumps(context)}
        
        Make the response more personalized and contextually relevant while maintaining its core message.
        """
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are an AI assistant that enhances responses with contextual information."),
            ("user", enhancement_prompt)
        ])
        
        chain = prompt | self.llm | StrOutputParser()
        
        try:
            return chain.invoke({})
        except Exception as e:
            return base_response  # Return original if enhancement fails
    
    def generate_follow_up_questions(self, conversation_context: Dict) -> List[str]:
        """Generate relevant follow-up questions"""
        
        prompt = f"""
        Based on this conversation context, generate 2-3 relevant follow-up questions:
        
        Context: {json.dumps(conversation_context)}
        
        Generate questions that would naturally continue the conversation and provide value to the user.
        Return as a simple list, one question per line.
        """
        
        template = ChatPromptTemplate.from_messages([
            ("system", "Generate helpful follow-up questions based on conversation context."),
            ("user", prompt)
        ])
        
        chain = template | self.llm | StrOutputParser()
        
        try:
            response = chain.invoke({})
            return [q.strip() for q in response.split('\n') if q.strip()]
        except Exception as e:
            return ["Is there anything else I can help you with?"]