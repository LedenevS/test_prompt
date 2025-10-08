"""
CV AI Analyzer - Main Streamlit Application

This application allows users to analyze CV/Resume documents using various AI providers
including OpenAI, Google AI (Gemini), and DeepSeek.
"""

import streamlit as st
from pathlib import Path
from dotenv import load_dotenv
import os
from typing import Optional, Dict, Any

from utils.config_loader import ConfigLoader
from utils.pdf_processor import PDFProcessor
from utils.response_formatter import ResponseFormatter
from utils.token_counter import TokenCounter
from providers.openai_provider import OpenAIProvider
from providers.google_provider import GoogleAIProvider
from providers.deepseek_provider import DeepSeekProvider
from providers.base_provider import AIResponse

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="CV AI Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


class CVAnalyzerApp:
    """Main application class for CV AI Analyzer."""

    def __init__(self):
        """Initialize the application with configuration and session state."""
        self.config_loader = ConfigLoader()
        self.pdf_processor = PDFProcessor()
        self._initialize_session_state()

    def _initialize_session_state(self) -> None:
        """Initialize Streamlit session state variables."""
        if 'analysis_result' not in st.session_state:
            st.session_state.analysis_result = None
        if 'cv_text' not in st.session_state:
            st.session_state.cv_text = None
        if 'uploaded_file_name' not in st.session_state:
            st.session_state.uploaded_file_name = None

    def _get_api_key(self, provider_key: str) -> Optional[str]:
        """
        Get API key for the specified provider from environment variables.

        Args:
            provider_key: Provider identifier ('openai', 'google', 'deepseek')

        Returns:
            API key string or None if not found
        """
        env_key_map = {
            'openai': 'OPENAI_API_KEY',
            'google': 'GOOGLE_API_KEY',
            'deepseek': 'DEEPSEEK_API_KEY'
        }
        
        env_key = env_key_map.get(provider_key)
        if env_key:
            return os.getenv(env_key)
        return None

    def _create_provider(self, provider_key: str) -> Optional[Any]:
        """
        Create an AI provider instance.

        Args:
            provider_key: Provider identifier ('openai', 'google', 'deepseek')

        Returns:
            Provider instance or None if creation fails
        """
        api_key = self._get_api_key(provider_key)
        
        if not api_key or api_key == f"your_{provider_key}_api_key_here":
            st.error(f"❌ API key for {provider_key} is not configured. Please check your .env file.")
            return None

        try:
            provider_map = {
                'openai': OpenAIProvider,
                'google': GoogleAIProvider,
                'deepseek': DeepSeekProvider
            }
            
            provider_class = provider_map.get(provider_key)
            if provider_class:
                return provider_class(api_key)
            else:
                st.error(f"Unknown provider: {provider_key}")
                return None
        
        except ValueError as e:
            st.error(f"❌ {str(e)}")
            return None
        except Exception as e:
            st.error(f"❌ Error initializing {provider_key}: {str(e)}")
            return None

    def _render_sidebar(self) -> Dict[str, Any]:
        """
        Render the sidebar with provider and model selection.

        Returns:
            Dictionary with selected provider key and model id
        """
        with st.sidebar:
            st.title("⚙️ Settings")
            
            # Get enabled providers
            providers = self.config_loader.get_enabled_providers()
            
            if not providers:
                st.error("No providers enabled in config.yaml")
                return {'provider_key': None, 'model_id': None}
            
            # Provider selection
            st.subheader("AI Provider")
            provider_options = {
                key: data['name'] for key, data in providers.items()
            }
            
            selected_provider_name = st.selectbox(
                "Select Provider",
                options=list(provider_options.values()),
                key="provider_select"
            )
            
            # Find provider key by name
            selected_provider_key = None
            for key, name in provider_options.items():
                if name == selected_provider_name:
                    selected_provider_key = key
                    break
            
            # Model selection
            st.subheader("Model")
            if selected_provider_key:
                models = self.config_loader.get_provider_models(selected_provider_key)
                
                if models:
                    model_options = {
                        model['id']: f"{model['name']} - {model['description']}"
                        for model in models
                    }
                    
                    selected_model_display = st.selectbox(
                        "Select Model",
                        options=list(model_options.values()),
                        key="model_select"
                    )
                    
                    # Find model id by display name
                    selected_model_id = None
                    for model_id, display in model_options.items():
                        if display == selected_model_display:
                            selected_model_id = model_id
                            break
                else:
                    st.warning("No models available for this provider")
                    selected_model_id = None
            else:
                selected_model_id = None
            
            # Display API key status
            st.subheader("API Key Status")
            if selected_provider_key:
                api_key = self._get_api_key(selected_provider_key)
                if api_key and api_key != f"your_{selected_provider_key}_api_key_here":
                    st.success("✅ API Key configured")
                else:
                    st.error("❌ API Key not configured")
                    st.info("Please set up your API key in the .env file")
            
            return {
                'provider_key': selected_provider_key,
                'model_id': selected_model_id
            }

    def _render_main_content(self, selection: Dict[str, Any]) -> None:
        """
        Render the main content area with prompt input and file upload.

        Args:
            selection: Dictionary with selected provider and model
        """
        app_config = self.config_loader.get_app_config()
        
        st.title(app_config.get('title', 'CV AI Analyzer'))
        st.markdown("Analyze CV/Resume documents using advanced AI models")
        
        # Create two columns for better layout
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.subheader("📝 Your Prompt")
            prompt = st.text_area(
                "Enter your question or analysis request",
                height=200,
                placeholder="Example: Summarize the candidate's experience and skills...",
                help="Describe what you want to know about the CV"
            )
        
        with col2:
            st.subheader("📄 Upload CV")
            uploaded_file = st.file_uploader(
                "Choose a PDF file",
                type=['pdf'],
                help=f"Maximum file size: {app_config.get('max_file_size_mb', 10)} MB"
            )
            
            if uploaded_file:
                file_details = f"""
                **File Details:**
                - Name: {uploaded_file.name}
                - Size: {uploaded_file.size / 1024:.2f} KB
                """
                st.info(file_details)
                
                # Process PDF when uploaded
                if (st.session_state.uploaded_file_name != uploaded_file.name or 
                    st.session_state.cv_text is None):
                    with st.spinner("Processing PDF..."):
                        try:
                            file_content = uploaded_file.read()
                            
                            if not self.pdf_processor.validate_pdf(file_content):
                                st.error("❌ Invalid PDF file")
                                st.session_state.cv_text = None
                            else:
                                cv_text = self.pdf_processor.extract_text_from_pdf(file_content)
                                st.session_state.cv_text = cv_text
                                st.session_state.uploaded_file_name = uploaded_file.name
                                
                                page_count = self.pdf_processor.get_page_count(file_content)
                                st.success(f"✅ PDF processed successfully ({page_count} pages)")
                        
                        except Exception as e:
                            st.error(f"❌ Error processing PDF: {str(e)}")
                            st.session_state.cv_text = None
        
        # Analyze button
        st.markdown("---")
        col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
        
        with col_btn2:
            analyze_button = st.button(
                "🚀 Analyze CV",
                type="primary",
                use_container_width=True
            )
        
        # Perform analysis
        if analyze_button:
            if not prompt:
                st.warning("⚠️ Please enter a prompt")
            elif not uploaded_file or not st.session_state.cv_text:
                st.warning("⚠️ Please upload a CV PDF file")
            elif not selection['provider_key'] or not selection['model_id']:
                st.warning("⚠️ Please select a provider and model")
            else:
                self._perform_analysis(
                    prompt=prompt,
                    cv_text=st.session_state.cv_text,
                    provider_key=selection['provider_key'],
                    model_id=selection['model_id']
                )
        
        # Display results
        if st.session_state.analysis_result:
            st.markdown("---")
            st.subheader("📊 Analysis Result")
            st.markdown(st.session_state.analysis_result)

    def _perform_analysis(
        self,
        prompt: str,
        cv_text: str,
        provider_key: str,
        model_id: str
    ) -> None:
        """
        Perform CV analysis using the selected AI provider.

        Args:
            prompt: User's analysis prompt
            cv_text: Extracted CV text
            provider_key: Selected provider key
            model_id: Selected model id
        """
        with st.spinner(f"Analyzing with {provider_key}..."):
            try:
                # Create provider instance
                provider = self._create_provider(provider_key)
                
                if provider is None:
                    return
                
                # Generate response
                ai_response: AIResponse = provider.generate_response(
                    prompt=prompt,
                    cv_text=cv_text,
                    model_id=model_id
                )
                
                # Calculate cost
                total_cost = TokenCounter.calculate_cost_from_config(
                    input_tokens=ai_response.input_tokens,
                    output_tokens=ai_response.output_tokens,
                    config_loader=self.config_loader,
                    provider_key=provider_key,
                    model_id=model_id
                )
                
                # Format response with token usage and cost
                formatted_result = ResponseFormatter.create_full_display(
                    content=ai_response.content,
                    input_tokens=ai_response.input_tokens,
                    output_tokens=ai_response.output_tokens,
                    total_cost=total_cost
                )
                
                st.session_state.analysis_result = formatted_result
                st.success("✅ Analysis completed!")
                st.rerun()
            
            except Exception as e:
                st.error(f"❌ Analysis failed: {str(e)}")
                st.session_state.analysis_result = None

    def run(self) -> None:
        """Run the Streamlit application."""
        selection = self._render_sidebar()
        self._render_main_content(selection)


def main():
    """Main entry point for the application."""
    app = CVAnalyzerApp()
    app.run()


if __name__ == "__main__":
    main()
