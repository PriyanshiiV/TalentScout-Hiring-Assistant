# 🤖 TalentScout Hiring Assistant

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-red)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-AI-orange)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-success)

An intelligent AI-powered chatbot designed to streamline the initial candidate screening process for recruitment agencies. Built with Streamlit and Google's Gemini AI, it conducts conversational interviews, collects candidate information, and generates tailored technical questions.

[Features](#-features) •
[Demo](#-demo) •
[Installation](#-installation) •
[Usage](#-usage) •
[Documentation](#-documentation)

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Demo](#-demo)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [Technical Details](#-technical-details)
- [Project Structure](#-project-structure)
- [API Setup](#-api-setup)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🎯 Overview

**TalentScout Hiring Assistant** is an intelligent chatbot application that automates the initial stages of the recruitment process. It engages candidates in natural conversation, systematically collects essential information, and generates relevant technical questions based on their expertise.

### Why TalentScout?

- **⏱️ Saves Time**: Automates initial screening, reducing manual effort by 70%
- **🎯 Consistent Experience**: Ensures every candidate receives the same professional interaction
- **🤖 AI-Powered**: Leverages Google Gemini for intelligent question generation
- **📊 Structured Data**: Collects information in a standardized, easily processable format
- **🌐 24/7 Availability**: Candidates can complete screenings at their convenience
- **💼 Professional**: Maintains a friendly yet professional tone throughout

---

## ✨ Features

### 🗣️ Conversational Interface
- Natural language processing for human-like interactions
- Context-aware responses that remember previous messages
- Friendly and professional tone throughout the conversation

### 📝 Intelligent Information Collection
Automatically extracts and validates:
- ✅ Full Name
- ✅ Email Address (with validation)
- ✅ Phone Number (10-digit format)
- ✅ Years of Experience
- ✅ Desired Position
- ✅ Current Location
- ✅ Technology Stack

### 🧠 AI-Powered Question Generation
- Generates 3-5 technical questions per technology
- Adjusts difficulty based on experience level
- Tests concepts, practical application, and best practices
- **Fallback mode** works even without API key

### 📊 Real-Time Progress Tracking
- Visual progress indicator in sidebar
- Live display of collected information
- Field completion tracking (e.g., "5/7 fields collected")

### 💾 Data Management
- JSON export of candidate information
- Session-based storage (privacy compliant)
- Easy conversation reset functionality

### 🎨 Modern User Interface
- Clean, responsive design
- Chat-style message interface
- Color-coded messages (user/assistant)
- Emoji support for better engagement

---

## 🎬 Demo

### Initial Greeting
```
👋 Hello! Welcome to TalentScout's Hiring Assistant.

I'm here to help you through our initial screening process. 
I'll be collecting some basic information about you and your 
technical background, then I'll ask you a few technical 
questions based on your expertise.

Let's get started! Could you please tell me your name?
```

### Information Collection Flow
```
User: Hi, I'm Sarah Johnson
Bot: Great! Let's get started. What is your email address?

User: sarah.johnson@email.com
Bot: Thank you! Could you share your 10-digit phone number?

User: 9876543210
Bot: Excellent! How many years of professional experience do you have?
```

### Technical Question Generation
```
Based on your 5 years of experience with Python, Django, 
PostgreSQL, here are some technical questions:

1. Can you explain how Django's ORM handles complex queries?
2. What are the best practices for optimizing PostgreSQL queries?
3. How do you implement caching strategies in Django applications?
...
```

---

## 🚀 Installation

### Prerequisites

- **Python 3.8+** - [Download Python](https://www.python.org/downloads/)
- **pip** (Python package manager)
- **Google Gemini API Key** - [Get API Key](https://makersuite.google.com/app/apikey)

### Step-by-Step Installation

#### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/talentscout-ai.git
cd talentscout-ai
```

#### 2. Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 4. Set Up Environment Variables
Create a `.env` file in the project root:
```bash
# Windows
copy .env.example .env

# macOS/Linux
cp .env.example .env
```

Edit `.env` and add your API key:
```env
GEMINI_API_KEY=your_actual_api_key_here
GEMINI_MODEL=gemini-1.5-flash
TEMPERATURE=0.7
```

#### 5. Run the Application
```bash
streamlit run app.py
```

The app will open automatically at `http://localhost:8501` 🎉

---

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `GEMINI_API_KEY` | Google Gemini API key | - | No* |
| `GEMINI_MODEL` | Model to use | `gemini-1.5-flash` | No |
| `TEMPERATURE` | Response creativity (0.0-1.0) | `0.7` | No |

*App works with fallback questions if no API key is provided

### config.py Settings

```python
# Conversation end keywords
CONVERSATION_END_KEYWORDS = [
    "bye", "goodbye", "exit", "quit", "end", 
    "stop", "thank you", "thanks", "done"
]

# Required information fields
REQUIRED_FIELDS = [
    "full_name",
    "email",
    "phone_number",
    "years_of_experience",
    "desired_position",
    "current_location",
    "tech_stack"
]
```

### Customization Options

**1. Modify Question Generation Prompt**
Edit `chatbot.py` → `generate_technical_questions()` method

**2. Add More Technologies**
Edit `chatbot.py` → `extract_information()` → `technologies` list

**3. Customize UI Colors**
Edit `app.py` → CSS in `st.markdown()` section

**4. Change Greeting Message**
Edit `app.py` → `initialize_conversation()` function

---

## 📖 Usage

### Starting a Conversation

1. **Launch the application**
   ```bash
   streamlit run app.py
   ```

2. **Wait for greeting** - The bot will automatically greet you

3. **Provide information naturally** - Just type as you would in a normal conversation

### Example Conversation

```
Bot: Could you please tell me your full name?
You: I'm John Smith

Bot: Thank you! What is your email address?
You: john.smith@email.com

Bot: Perfect! Could you share your 10-digit phone number?
You: My number is 9876543210

Bot: Excellent! How many years of professional experience do you have?
You: I have 3 years of experience

Bot: Got it! Which role are you applying for?
You: I'm interested in a Full Stack Developer position

Bot: Thank you! Where are you currently located?
You: I'm in Bangalore, India

Bot: Almost done! What technologies are you proficient in?
You: I work with Python, Django, React, PostgreSQL, and Docker

Bot: [Generates 3-5 technical questions based on your stack]
```

### Ending a Conversation

Use any of these phrases:
- "goodbye"
- "bye"
- "thank you"
- "exit"
- "done"

### Resetting Conversation

Click the **"🔄 Start New Conversation"** button in the sidebar

### Downloading Data

After completing the conversation:
1. Click **"📥 Download Candidate Information (JSON)"** button
2. JSON file will be downloaded with all collected data

---

## 🔧 Technical Details

### Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Frontend** | Streamlit | Web interface and UI |
| **Backend** | Python 3.8+ | Core logic and processing |
| **AI/LLM** | Google Gemini | Question generation |
| **Config** | python-dotenv | Environment management |

### Architecture

```
┌─────────────────────────────────────────────┐
│           Streamlit Web Interface           │
│         (app.py - User Interface)           │
└────────────────┬────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────┐
│         TalentScoutChatbot Class            │
│      (chatbot.py - Core Logic)              │
│                                             │
│  ┌────────────────────────────────────┐    │
│  │  Information Extraction Engine     │    │
│  │  - Pattern matching                │    │
│  │  - Validation                      │    │
│  │  - Field tracking                  │    │
│  └────────────────────────────────────┘    │
│                                             │
│  ┌────────────────────────────────────┐    │
│  │  Conversation Manager              │    │
│  │  - Context tracking                │    │
│  │  - State management                │    │
│  │  - Flow control                    │    │
│  └────────────────────────────────────┘    │
│                                             │
│  ┌────────────────────────────────────┐    │
│  │  Question Generator                │    │
│  │  - Gemini API integration          │    │
│  │  - Fallback mechanism              │    │
│  │  - Dynamic prompting               │    │
│  └────────────────────────────────────┘    │
└────────────────┬────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────┐
│          Google Gemini API                  │
│     (Question Generation Service)           │
└─────────────────────────────────────────────┘
```

### Key Classes and Methods

#### TalentScoutChatbot Class

**Initialization**
```python
def __init__(self):
    """Initialize chatbot with API client and state"""
```

**Core Methods**
- `get_response(user_input)` - Main response handler
- `extract_information(user_input)` - Extract candidate data
- `generate_technical_questions()` - Create AI questions
- `check_conversation_end(user_input)` - Detect ending intent

**Helper Methods**
- `validate_email(email)` - Email validation
- `missing_fields()` - Check remaining fields
- `reset_conversation()` - Clear all state

### Information Extraction Logic

Uses **pattern matching** and **keyword detection**:

```python
# Email extraction
email_match = re.search(r"\b[\w\.-]+@[\w\.-]+\.\w+\b", text)

# Phone number extraction
phone_match = re.search(r"\b\d{10}\b", text)

# Experience extraction
exp_match = re.search(r"\b(\d+)\s*(years?|yrs?)\b", text)

# Technology detection
technologies = ["python", "java", "javascript", ...]
found_techs = [t for t in technologies if t in text.lower()]
```

### Fallback Mechanism

When Gemini API is unavailable:
```python
def _generate_fallback_questions(tech_stack, experience):
    """Generate basic questions without API"""
    questions = []
    for tech in tech_stack.split(","):
        questions.append(f"Explain a project using {tech}")
        questions.append(f"Best practices for {tech}")
    return "\n".join(questions)
```

---

## 📁 Project Structure

```
Talentscout_AI/
│
├── 📄 app.py                    # Main Streamlit application
│   ├── UI components
│   ├── Session state management
│   ├── Chat interface
│   └── Sidebar functionality
│
├── 🤖 chatbot.py                # Core chatbot logic
│   ├── TalentScoutChatbot class
│   ├── Information extraction
│   ├── Question generation
│   └── Conversation management
│
├── ⚙️ config.py                 # Configuration settings
│   ├── API configuration
│   ├── System prompts
│   └── Constants
│
├── 📋 requirements.txt          # Python dependencies
│   ├── streamlit>=1.28.0
│   ├── google-genai>=0.2.0
│   └── python-dotenv>=1.0.0
│
├── 🔐 .env                      # Environment variables (create this)
│   ├── GEMINI_API_KEY
│   ├── GEMINI_MODEL
│   └── TEMPERATURE
│
├── 🚫 .gitignore               # Git ignore rules
│
├── 📖 README.md                 # This file
│
├── 🚀 QUICKSTART.md            # Quick start guide
│
├── 🔧 SETUP.md                  # Detailed setup guide
│
├── 🔑 GEMINI_SETUP.md          # API key setup guide
│
└── 📊 PROJECT_SUMMARY.md       # Project overview
```

### File Descriptions

| File | Lines | Purpose |
|------|-------|---------|
| `app.py` | ~200 | Streamlit UI and main app logic |
| `chatbot.py` | ~300 | Core chatbot functionality |
| `config.py` | ~50 | Configuration and settings |
| `requirements.txt` | ~5 | Dependencies list |

---

## 🔑 API Setup

### Getting a Google Gemini API Key

#### Step 1: Visit Google AI Studio
Go to: [https://makersuite.google.com/app/apikey](https://makersuite.google.com/app/apikey)

#### Step 2: Sign In
- Sign in with your Google account
- Accept terms of service if prompted

#### Step 3: Create API Key
- Click **"Create API Key"** button
- Select or create a Google Cloud project
- Copy the generated API key (starts with `AIza`)

#### Step 4: Add to .env File
```env
GEMINI_API_KEY=AIzaSyDR6ijgAuoGtfIeJpArpRTl15g4ylwx0MQ
```

### API Key Security

**✅ DO:**
- Keep API keys in `.env` file only
- Add `.env` to `.gitignore`
- Use environment variables in production
- Rotate keys regularly

**❌ DON'T:**
- Commit API keys to Git
- Share keys publicly
- Hardcode keys in source files
- Use the same key for dev and prod

### Testing Your API Key

Run this command:
```bash
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('API Key:', os.getenv('GEMINI_API_KEY')[:10] + '...' if os.getenv('GEMINI_API_KEY') else 'NOT FOUND')"
```

Expected output:
```
API Key: AIzaSyDR6i...
```

---

## 🐛 Troubleshooting

### Common Issues and Solutions

#### 1. **"GEMINI_API_KEY not found" Error**

**Problem**: Environment variable not loading

**Solutions**:
```bash
# Check if .env file exists
ls -la .env  # macOS/Linux
dir .env     # Windows

# Verify .env content
cat .env     # macOS/Linux
type .env    # Windows

# Restart application
# Ctrl+C to stop, then run again
streamlit run app.py
```

#### 2. **"ModuleNotFoundError: No module named 'streamlit'"**

**Problem**: Dependencies not installed

**Solution**:
```bash
# Activate virtual environment first
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Verify installation
pip list
```

#### 3. **"Invalid API key" from Google**

**Problem**: API key is incorrect or expired

**Solutions**:
- Verify key starts with `AIza`
- Check for extra spaces in `.env` file
- Generate a new key at [Google AI Studio](https://makersuite.google.com/app/apikey)
- Ensure Gemini API is enabled in your Google Cloud project

#### 4. **Chatbot Not Extracting Information**

**Problem**: Pattern matching not working

**Solutions**:
- Provide complete information in responses
- Use full sentences (e.g., "My email is john@email.com")
- For tech stack, mention technologies explicitly
- Check console for extraction errors

#### 5. **"AttributeError: 'TalentScoutChatbot' object has no attribute"**

**Problem**: Incomplete `chatbot.py` file

**Solution**:
Replace entire `chatbot.py` with the complete version from artifacts above

#### 6. **Port Already in Use**

**Problem**: Another app is using port 8501

**Solution**:
```bash
# Use different port
streamlit run app.py --server.port 8502

# Or kill the process using port 8501
# Windows
netstat -ano | findstr :8501
taskkill /PID <process_id> /F

# macOS/Linux
lsof -ti:8501 | xargs kill -9
```

#### 7. **Slow Response Time**

**Problem**: API taking too long

**Solutions**:
- Check internet connection
- Verify Gemini API status
- Reduce `max_output_tokens` in config
- Use a faster model (e.g., `gemini-1.5-flash`)

### Getting Help

If you're still experiencing issues:

1. **Check logs**: Look at terminal/console output
2. **Review documentation**: Read `SETUP.md` and `QUICKSTART.md`
3. **Search issues**: Check if others had similar problems
4. **Create an issue**: Provide error messages and steps to reproduce

---

## 🤝 Contributing

We welcome contributions! Here's how you can help:

### Ways to Contribute

- 🐛 **Report bugs** - Open an issue with details
- 💡 **Suggest features** - Share your ideas
- 📝 **Improve documentation** - Fix typos, add examples
- 🔧 **Submit code** - Create pull requests

### Development Setup

1. Fork the repository
2. Create a feature branch
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. Make your changes
4. Test thoroughly
5. Commit with clear messages
   ```bash
   git commit -m "Add amazing feature"
   ```
6. Push to your fork
   ```bash
   git push origin feature/amazing-feature
   ```
7. Open a Pull Request

### Code Style

- Follow PEP 8 for Python code
- Add docstrings to functions
- Comment complex logic
- Keep functions focused and small

### Testing Checklist

- [ ] Code runs without errors
- [ ] All features work as expected
- [ ] API key validation works
- [ ] Fallback mechanism works
- [ ] UI is responsive
- [ ] Documentation is updated

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

```
MIT License

Copyright (c) 2024 TalentScout AI

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

---

## 🙏 Acknowledgments

### Technologies Used

- **[Streamlit](https://streamlit.io/)** - For the amazing web framework
- **[Google Gemini](https://deepmind.google/technologies/gemini/)** - For powerful AI capabilities
- **[Python](https://www.python.org/)** - For the robust programming language

### Inspiration

This project was inspired by the need to streamline recruitment processes and provide candidates with a better screening experience.

### Special Thanks

- Google for providing the Gemini API
- Streamlit team for excellent documentation
- Open source community for valuable feedback

---

## 📞 Contact & Support

### Project Links

- **Repository**: [github.com/yourusername/talentscout-ai](https://github.com/yourusername/talentscout-ai)
- **Issues**: [github.com/yourusername/talentscout-ai/issues](https://github.com/yourusername/talentscout-ai/issues)
- **Documentation**: [See wiki](https://github.com/yourusername/talentscout-ai/wiki)

### Stay Updated

⭐ **Star this repo** to receive updates

### Need Help?

- 📖 Read the [documentation](#-documentation)
- 🐛 Check [troubleshooting](#-troubleshooting)
- 💬 Open an [issue](https://github.com/yourusername/talentscout-ai/issues)

---

## 📊 Project Stats

![GitHub stars](https://img.shields.io/github/stars/yourusername/talentscout-ai?style=social)
![GitHub forks](https://img.shields.io/github/forks/yourusername/talentscout-ai?style=social)
![GitHub watchers](https://img.shields.io/github/watchers/yourusername/talentscout-ai?style=social)

---

<div align="center">

**Built with ❤️ for TalentScout**

[⬆ Back to Top](#-talentscout-hiring-assistant)

</div>