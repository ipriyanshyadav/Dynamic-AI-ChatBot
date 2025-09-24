# 🤖 Dynamic AI Chatbot

A sophisticated conversational AI system that leverages Natural Language Processing (NLP), Machine Learning (ML), and Deep Learning to deliver intelligent, contextual interactions. Features multiple AI personas, context awareness, and seamless integration capabilities for web applications, customer support systems, and virtual assistants.

## ✨ Key Features

### 🧠 **Advanced AI Capabilities**
- **Natural Language Processing**: Enhanced contextual understanding and intent recognition
- **Machine Learning Integration**: Adaptive responses based on conversation patterns
- **Deep Learning Components**: Advanced conversation handling with Google Gemini 2.5 Flash
- **Context Awareness**: Intelligent conversation memory and context analysis

### 🎭 **Multi-Persona System**
- **Assistant**: Helpful, professional AI assistant
- **Expert**: Knowledgeable consultant with technical depth
- **Creative**: Imaginative AI with artistic flair
- **Support**: Empathetic customer support specialist

### 🔧 **Intelligent Features**
- **Intent Recognition**: Automatic classification of user queries
- **Dynamic Voice Synthesis**: Persona-specific voice responses using Edge-TTS
- **Session Management**: Persistent conversation context and memory
- **Real-time Analytics**: Session statistics and interaction tracking

### 🎨 **Modern Interface**
- **Responsive Design**: Gradient-based modern UI with glassmorphism effects
- **Persona Switching**: Dynamic AI personality changes with visual feedback
- **Audio Integration**: High-quality voice responses for each persona
- **Context Display**: Visual indicators for conversation context and intent

## 🛠️ Technologies Used

- **Python 3.8+** - Core programming language
- **Streamlit** - Modern web interface framework
- **LangChain** - LLM orchestration and conversation memory
- **Google Gemini 2.5 Flash** - Advanced AI language model
- **Edge-TTS** - Multi-voice text-to-speech synthesis
- **NumPy & Pandas** - Data processing and analytics

## 📋 Prerequisites

- Python 3.8 or higher
- Google Gemini API key
- Internet connection for API calls and TTS
- Modern web browser with audio support

## 🚀 Quick Start

### 1. **Installation**
```bash
git clone <repository-url>
cd Ai-Chat-Bot-master
pip install -r requirements.txt
```

### 2. **Environment Setup**
Create a `.env` file:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### 3. **Get API Key**
- Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
- Generate your Gemini API key
- Add to `.env` file

### 4. **Launch Application**
```bash
streamlit run main.py
```

### 5. **Access Interface**
- Open `http://localhost:8501` in your browser
- Select an AI persona from the sidebar
- Start chatting with intelligent responses

## 🎭 AI Personas

### 🤝 **Assistant**
- **Purpose**: General-purpose helpful AI
- **Tone**: Friendly and professional
- **Voice**: Jenny Neural (Female)
- **Best For**: Daily tasks, general questions

### 👨‍💼 **Expert**
- **Purpose**: Technical consultation and analysis
- **Tone**: Analytical and detailed
- **Voice**: Guy Neural (Male)
- **Best For**: Technical queries, professional advice

### 🎨 **Creative**
- **Purpose**: Creative and artistic assistance
- **Tone**: Imaginative and inspiring
- **Voice**: Aria Neural (Female)
- **Best For**: Storytelling, creative projects

### 🛠️ **Support**
- **Purpose**: Customer service and problem-solving
- **Tone**: Empathetic and solution-focused
- **Voice**: Sara Neural (Female)
- **Best For**: Troubleshooting, customer queries

## 🧠 Intelligence Features

### **Context Analysis**
The system automatically analyzes user input to determine:
- **Questions**: Information seeking queries
- **Requests**: Action-oriented commands
- **Problems**: Issue resolution needs
- **Creative**: Artistic and imaginative tasks

### **Memory Management**
- Maintains conversation context across sessions
- Tracks user preferences and interaction patterns
- Provides personalized responses based on history

### **Intent Recognition**
- Automatic classification of user intentions
- Context-aware response generation
- Adaptive conversation flow

## 🔧 Configuration

### **Model Settings**
- **Model**: `gemini-2.5-flash`
- **Temperature**: `0.7` (balanced creativity)
- **Context Window**: Full conversation history

### **Voice Configuration**
Each persona uses optimized voice settings:
- **Assistant**: Jenny Neural (Friendly)
- **Expert**: Guy Neural (Professional)
- **Creative**: Aria Neural (Expressive)
- **Support**: Sara Neural (Caring)

## 🎨 Customization

### **Adding New Personas**
```python
PERSONAS["NewPersona"] = {
    "prompt": "Your custom system prompt",
    "voice": "en-US-VoiceName",
    "color": "#HexColor"
}
```

### **Modifying Context Analysis**
Update the `analyze_context()` function to add new intent categories and keywords.

### **UI Customization**
Modify the CSS in the `st.markdown()` sections to change colors, layouts, and styling.

## 📊 Integration Options

### **Web Applications**
- Embed as iframe or component
- REST API integration ready
- Responsive design for mobile/desktop

### **Customer Support**
- Multi-persona support for different departments
- Context-aware problem resolution
- Session analytics and reporting

### **Virtual Assistants**
- Voice-enabled interactions
- Context memory across sessions
- Intelligent task routing

### **Common Issues**

1. **API Key Errors**
   - Verify Gemini API key in `.env`
   - Check API key permissions and quotas

2. **Audio Playback Issues**
   - Enable browser audio permissions
   - Check Edge-TTS installation
   - Verify internet connection

3. **Persona Switching Problems**
   - Clear browser cache
   - Restart Streamlit application
   - Check session state persistence

4. **Performance Issues**
   - Monitor API rate limits
   - Clear conversation history periodically
   - Check system memory usage

## 📈 Analytics & Monitoring

The system tracks:
- **Message Count**: Total interactions per session
- **Persona Usage**: Most frequently used AI personalities
- **Context Distribution**: Types of user queries
- **Session Duration**: Engagement metrics

## 🔒 Security & Privacy

- **API Key Protection**: Environment variable storage
- **Session Isolation**: User data separation
- **No Data Persistence**: Conversations cleared on restart
- **Secure Communication**: HTTPS ready for production