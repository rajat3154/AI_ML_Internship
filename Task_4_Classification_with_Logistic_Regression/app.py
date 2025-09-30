import streamlit as st
import time
from datetime import datetime

# Configure the page
st.set_page_config(
    page_title="Chat App",
    page_icon="💬",
    layout="wide"
)

# Initialize session state for messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# App title
st.title("💬 Streamlit Chat App")

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        st.caption(f"*{message['timestamp']}*")

# Chat input
if prompt := st.chat_input("What's on your mind?"):
    # Add user message to chat history
    timestamp = datetime.now().strftime("%H:%M:%S")
    st.session_state.messages.append({
        "role": "user",
        "content": prompt,
        "timestamp": timestamp
    })
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
        st.caption(f"*{timestamp}*")
    
    # Generate assistant response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        # Simulate typing effect
        assistant_response = f"Thanks for your message: '{prompt}'. This is a simple echo response!"
        
        for chunk in assistant_response.split():
            full_response += chunk + " "
            time.sleep(0.05)
            message_placeholder.markdown(full_response + "▌")
        
        message_placeholder.markdown(full_response)
        response_timestamp = datetime.now().strftime("%H:%M:%S")
        st.caption(f"*{response_timestamp}*")
    
    # Add assistant response to chat history
    st.session_state.messages.append({
        "role": "assistant",
        "content": full_response.strip(),
        "timestamp": response_timestamp
    })

# Sidebar with chat controls
with st.sidebar:
    st.header("Chat Controls")
    
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()
    
    st.markdown("---")
    st.markdown(f"**Messages:** {len(st.session_state.messages)}")
    
    if st.session_state.messages:
        st.markdown(f"**First message:** {st.session_state.messages[0]['timestamp']}")
        st.markdown(f"**Last message:** {st.session_state.messages[-1]['timestamp']}")