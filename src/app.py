"""
Main Streamlit application for Hello World.
Provides a simple UI for users to input messages and receive greetings.
"""

import logging
import streamlit as st
from core.message_handler import MessageHandler
from config.settings import settings

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def initialize_app():
    """Initialize the Streamlit application."""
    st.set_page_config(
        page_title=settings.app_title,
        page_icon="👋",
        layout="centered",
        initial_sidebar_state="collapsed",
    )
    logger.info("Application initialized")


def main():
    """Main application entry point."""
    initialize_app()

    # Initialize message handler
    if "message_handler" not in st.session_state:
        st.session_state.message_handler = MessageHandler()
        logger.info("MessageHandler created in session state")

    # Application header
    st.title(settings.app_title)
    st.markdown("---")

    # Description
    st.markdown(
        """
        Welcome! Enter a message below and receive a personalized greeting.
        
        **How it works:**
        1. Type your message in the text box
        2. Click the "Send" button
        3. See your personalized "Hello World" greeting!
        """
    )

    # Input form
    with st.form("message_form", clear_on_submit=False):
        user_input = st.text_input(
            "Your Message:",
            placeholder="Enter your message here...",
            help="Type any message you'd like to include with 'Hello World'",
            max_chars=MessageHandler.MAX_MESSAGE_LENGTH,
        )

        submitted = st.form_submit_button("Send", type="primary", use_container_width=True)

        if submitted:
            try:
                # Validate input
                if not st.session_state.message_handler.validate_input(user_input):
                    st.error("❌ Invalid input. Please enter a valid message.")
                    logger.warning(f"Invalid input received: {user_input}")
                else:
                    # Process message
                    result = st.session_state.message_handler.process_message(user_input)
                    
                    # Display result
                    st.success("✅ Message processed successfully!")
                    st.markdown("### Your Greeting:")
                    st.info(f"**{result}**")
                    logger.info(f"Successfully processed message: {user_input}")

            except ValueError as e:
                st.error(f"❌ Error: {str(e)}")
                logger.error(f"ValueError processing message: {e}")
            except Exception as e:
                st.error("❌ An unexpected error occurred. Please try again.")
                logger.exception(f"Unexpected error: {e}")

    # Sidebar with information
    with st.sidebar:
        st.header("ℹ️ Information")
        st.markdown(
            f"""
            **Application:** {settings.app_title}
            
            **Version:** 1.0.0
            
            **Environment:** {settings.environment}
            
            **Max Message Length:** {MessageHandler.MAX_MESSAGE_LENGTH} characters
            """
        )

        st.markdown("---")
        st.markdown(
            """
            ### About
            This is a simple Hello World application built with:
            - Python 3.12
            - Streamlit
            - 12-Factor App principles
            
            ### Features
            - ✅ User input validation
            - ✅ Error handling
            - ✅ Logging
            - ✅ Environment-based configuration
            """
        )

    # Footer
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: gray;'>"
        "Built with ❤️ using Streamlit | "
        f"Running on {settings.app_host}:{settings.app_port}"
        "</div>",
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()

# Made with Bob
