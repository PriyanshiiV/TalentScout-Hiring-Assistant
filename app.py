"""
TalentScout Hiring Assistant - Streamlit Application
Main entry point for the chatbot interface.
"""
import streamlit as st
from chatbot import TalentScoutChatbot
from config import REQUIRED_FIELDS
import json


# Page configuration
st.set_page_config(
    page_title="TalentScout Hiring Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stChatMessage {
        padding: 1rem;
    }
    .info-box {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if "chatbot" not in st.session_state:
    try:
        st.session_state.chatbot = TalentScoutChatbot()
        st.session_state.messages = []
        st.session_state.conversation_started = False
        
        # Show success message if API key is valid, or warning if invalid (only once)
        if st.session_state.chatbot.api_key_valid:
            if "api_success_shown" not in st.session_state:
                st.success("✅ **API Key Loaded Successfully!** Chatbot is ready to use.")
                st.session_state.api_success_shown = True
        else:
            if "api_warning_shown" not in st.session_state:
                st.warning("⚠️ **API Key Issue**: Please set a valid Google Gemini API key in your `.env` file. The chatbot will continue with basic responses. Get your key from https://makersuite.google.com/app/apikey")
                st.session_state.api_warning_shown = True
    except Exception as e:
        st.error(f"Configuration Error: {e}")
        st.info("The chatbot will continue with basic fallback responses.")
        # Create chatbot anyway so conversation can continue
        st.session_state.chatbot = TalentScoutChatbot()
        st.session_state.messages = []
        st.session_state.conversation_started = False

if "messages" not in st.session_state:
    st.session_state.messages = []

if "conversation_started" not in st.session_state:
    st.session_state.conversation_started = False


def display_header():
    """Display the application header."""
    st.markdown('<p class="main-header">🤖 TalentScout Hiring Assistant</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Your intelligent recruitment screening partner</p>', unsafe_allow_html=True)


def initialize_conversation():
    """Initialize the conversation with a greeting."""
    if not st.session_state.conversation_started:
        greeting = """Hello! 👋 Welcome to TalentScout's Hiring Assistant.

I'm here to help you through our initial screening process. I'll be collecting some basic information about you and your technical background, and then I'll ask you a few technical questions based on your expertise.

Let's get started! Could you please tell me your name?"""
        
        st.session_state.messages.append({
            "role": "assistant",
            "content": greeting
        })
        st.session_state.conversation_started = True


def display_candidate_info_sidebar():
    """Display collected candidate information in the sidebar."""
    st.sidebar.header("📋 Candidate Information")
    
    chatbot = st.session_state.chatbot
    info_collected = False
    
    for field in REQUIRED_FIELDS:
        value = chatbot.candidate_info.get(field)
        if value:
            info_collected = True
            field_display = field.replace("_", " ").title()
            st.sidebar.text(f"{field_display}: {value}")
    
    if not info_collected:
        st.sidebar.info("Information will appear here as the conversation progresses.")
    
    # Progress indicator
    collected_count = sum(1 for field in REQUIRED_FIELDS if chatbot.candidate_info.get(field))
    progress = collected_count / len(REQUIRED_FIELDS)
    st.sidebar.progress(progress)
    st.sidebar.caption(f"Progress: {collected_count}/{len(REQUIRED_FIELDS)} fields collected")
    
    # Reset button
    if st.sidebar.button("🔄 Start New Conversation", use_container_width=True):
        chatbot.reset_conversation()
        st.session_state.messages = []
        st.session_state.conversation_started = False
        st.rerun()


def main():
    """Main application function."""
    display_header()
    
    # Sidebar
    with st.sidebar:
        display_candidate_info_sidebar()
        
        st.markdown("---")
        st.markdown("### ℹ️ About")
        st.markdown("""
        This chatbot helps TalentScout:
        - Collect candidate information
        - Assess technical proficiency
        - Streamline the hiring process
        
        **Note:** This is a demo application. 
        All data is handled securely and in compliance with privacy standards.
        """)
        
        st.markdown("---")
        st.markdown("### 💡 Tips")
        st.markdown("""
        - Be natural and conversational
        - Provide complete information when asked
        - Type 'goodbye' or 'exit' to end the conversation
        """)
    
    # Initialize conversation
    initialize_conversation()
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Type your message here..."):
        # Add user message to chat
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get chatbot response
        chatbot = st.session_state.chatbot
        response, conversation_ended = chatbot.get_response(prompt)
        
        # Add assistant response to chat
        st.session_state.messages.append({"role": "assistant", "content": response})
        with st.chat_message("assistant"):
            st.markdown(response)
        
        # If conversation ended, show summary
        if conversation_ended:
            st.balloons()
            st.success("✅ Conversation completed! Thank you for your time.")
            
            # Option to download candidate info
            candidate_summary = chatbot.get_candidate_summary()
            json_summary = json.dumps(candidate_summary, indent=2)
            st.download_button(
                label="📥 Download Candidate Information (JSON)",
                data=json_summary,
                file_name="candidate_info.json",
                mime="application/json"
            )
        
        # Rerun to update sidebar
        st.rerun()


if __name__ == "__main__":
    main()

