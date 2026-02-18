import streamlit as st
from ai_agent import parse_command

# Configure Streamlit page settings
st.set_page_config(
    page_title="Todo AI Chatbot",
    page_icon="📝",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        max-width: 700px;
        padding: 2rem;
    }
    .stTextInput > div > div > input {
        font-size: 16px;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 0.8rem;
        margin-bottom: 1rem;
        display: flex;
        flex-direction: column;
    }
    .user-message {
        background-color: #e3f2fd;
        margin-left: 2rem;
    }
    .bot-message {
        background-color: #f5f5f5;
        margin-right: 2rem;
    }
    </style>
    """, unsafe_allow_html=True)

def render_ui():
    """Render the Streamlit UI for the Todo AI chatbot."""
    st.title('📝 Todo AI Chatbot')
    st.write("Use natural language commands to manage your todos")
    
    # Initialize session state for chat history
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    
    # Display chat history
    for message in st.session_state.messages:
        if message['role'] == 'user':
            st.markdown(f"**You:** {message['content']}")
        else:
            st.markdown(f"**AI:** {message['content']}")
    
    # Input form
    st.markdown("---")
    col1, col2 = st.columns([4, 1])
    
    with col1:
        command = st.text_input('Enter your command:', key='command_input', placeholder='e.g., add Buy milk')
    
    with col2:
        send_button = st.button('Send', use_container_width=True)
    
    if send_button and command:
        # Add user message
        st.session_state.messages.append({
            'role': 'user',
            'content': command
        })
        
        # Get AI response
        try:
            response = parse_command(command)
            response_text = response if response is not None else '(done)'
        except Exception as e:
            response_text = f'Error: {str(e)}'
        
        # Add bot message
        st.session_state.messages.append({
            'role': 'assistant',
            'content': response_text
        })
        
        st.rerun()
    
    # Help section
    with st.expander("📚 Command Examples"):
        st.markdown("""
        - **add <task>** - Add a new todo (e.g., `add Buy milk`)
        - **show / list** - Display all todos
        - **done <number>** - Mark a todo as complete (e.g., `done 1`)
        - **delete <number>** - Remove a todo (e.g., `delete 2`)
        - **help** - Show all available commands
        """)


def _running_with_streamlit() -> bool:
    """Return True when the script is running inside Streamlit's script run context."""
    try:
        from streamlit.runtime.scriptrunner.script_run_context import get_script_run_ctx  # type: ignore
        return get_script_run_ctx() is not None
    except Exception:
        return False


# Only execute the UI when Streamlit is actually running the script
# Render the Streamlit UI unconditionally to ensure the app shows in the browser.
render_ui()