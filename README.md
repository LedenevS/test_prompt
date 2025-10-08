# CV AI Analyzer 📄🤖

A modern web application for analyzing CV/Resume documents using multiple AI providers including OpenAI, Google AI (Gemini), and DeepSeek.

## Features ✨

- 📝 **Multi-Provider Support**: Choose between OpenAI, Google AI, and DeepSeek
- 🎯 **Multiple Models**: Access to various AI models from each provider
- 📄 **PDF Processing**: Automatic text extraction from CV PDF files
- 🎨 **Modern UI**: Clean and intuitive interface built with Streamlit
- ⚙️ **Easy Configuration**: Simple YAML-based configuration for providers and models
- 🔐 **Secure**: API keys managed through environment variables

## Project Structure 📁

```
cv-ai-analyzer/
├── app.py                      # Main Streamlit application
├── config.yaml                 # AI providers and models configuration
├── pyproject.toml              # Project dependencies (uv)
├── requirements.txt            # Dependencies (pip alternative)
├── env.example                 # Example environment variables file
├── run.sh                      # Quick start script (Unix)
├── run.bat                     # Quick start script (Windows)
├── README.md                   # This file
├── providers/                  # AI provider implementations
│   ├── __init__.py
│   ├── base_provider.py       # Abstract base class
│   ├── openai_provider.py     # OpenAI integration
│   ├── google_provider.py     # Google AI integration
│   └── deepseek_provider.py   # DeepSeek integration
└── utils/                      # Utility modules
    ├── __init__.py
    ├── config_loader.py       # Configuration management
    └── pdf_processor.py       # PDF text extraction
```

## Prerequisites 📋

- Python 3.10 or higher
- uv package manager
- API keys for at least one AI provider

## Installation 🚀

### Step 1: Install uv

uv is a fast Python package installer and resolver, written in Rust.

**macOS/Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows:**
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Alternative (using pip):**
```bash
pip install uv
```

For more installation options, visit: https://docs.astral.sh/uv/getting-started/installation/

### Step 2: Clone or Download the Project

```bash
cd /path/to/your/projects
# If you have the project files, navigate to the directory
cd cv-ai-analyzer
```

### Step 3: Set Up Environment Variables

1. Copy the example environment file:
```bash
cp env.example .env
```

2. Edit `.env` file and add your API keys:
```bash
# For macOS/Linux
nano .env

# For Windows
notepad .env
```

3. Add your API keys (you need at least one):
```env
OPENAI_API_KEY=sk-your-actual-openai-key-here
GOOGLE_API_KEY=your-actual-google-key-here
DEEPSEEK_API_KEY=your-actual-deepseek-key-here
```

**Where to get API keys:**
- **OpenAI**: https://platform.openai.com/api-keys
- **Google AI**: https://makersuite.google.com/app/apikey
- **DeepSeek**: https://platform.deepseek.com/api_keys

### Step 4: Install Dependencies

```bash
# Create virtual environment and install dependencies
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip install -e .
```

## Running the Application ▶️

### Option 1: Quick Start Scripts (Easiest)

**macOS/Linux:**
```bash
./run.sh
```

**Windows:**
```bash
run.bat
```

These scripts will automatically:
- Check for `.env` file and create it if needed
- Create virtual environment
- Install all dependencies
- Start the application

### Option 2: Using uv manually

```bash
# Make sure you're in the project directory and virtual environment is activated
uv run streamlit run app.py
```

### Option 3: Using Streamlit directly

```bash
# Activate virtual environment first
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Run the application
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

## Usage Guide 📖

### 1. Select AI Provider and Model

In the sidebar (left panel):
- Choose your preferred AI provider (OpenAI, Google AI, or DeepSeek)
- Select a specific model from the dropdown
- Verify that your API key status shows ✅

### 2. Enter Your Prompt

In the main area:
- Write your analysis request in the "Your Prompt" text area
- Examples:
  - "Summarize the candidate's technical skills and experience"
  - "What are the strongest qualifications of this candidate?"
  - "List all programming languages mentioned in this CV"

### 3. Upload CV PDF

- Click "Browse files" to select a PDF file
- Supported format: PDF only
- The application will automatically extract text from the PDF

### 4. Analyze

- Click the "🚀 Analyze CV" button
- Wait for the AI to process your request
- View the results below the button

## Configuration ⚙️

### Customizing Providers and Models

Edit `config.yaml` to add or modify AI providers and models:

```yaml
providers:
  openai:
    name: "OpenAI"
    enabled: true
    models:
      - id: "gpt-4o"
        name: "GPT-4o"
        description: "Most advanced GPT-4 model"
        supports_vision: true
```

### Application Settings

You can modify application settings in `config.yaml`:

```yaml
app:
  title: "CV AI Analyzer"
  max_file_size_mb: 10
  supported_formats:
    - "pdf"
```

## Troubleshooting 🔧

### Issue: "API key not configured"
**Solution**: Make sure you've created a `.env` file with valid API keys (not the placeholder values from `env.example`)

### Issue: "Error processing PDF"
**Solution**: 
- Ensure the PDF is not encrypted or password-protected
- Try a different PDF file
- Check that the PDF contains extractable text (not just images)

### Issue: "Module not found"
**Solution**: 
- Activate the virtual environment: `source .venv/bin/activate`
- Reinstall dependencies: `uv pip install -e .`

### Issue: uv command not found
**Solution**: 
- Reinstall uv following the installation instructions above
- Try restarting your terminal
- Add uv to your PATH manually

## Development 👨‍💻

### Code Style

This project follows clean code principles:
- **SOLID** principles for class design
- **DRY** (Don't Repeat Yourself)
- **KISS** (Keep It Simple, Stupid)
- Comprehensive docstrings for all classes and methods

### Project Architecture

- **Providers**: Abstract base class with concrete implementations for each AI provider
- **Utils**: Reusable utility modules for configuration and PDF processing
- **App**: Main Streamlit application with separation of concerns

### Adding a New Provider

1. Create a new file in `providers/` (e.g., `new_provider.py`)
2. Inherit from `BaseAIProvider`
3. Implement `generate_response()` and `test_connection()` methods
4. Add provider configuration to `config.yaml`
5. Update `app.py` to include the new provider

## Dependencies 📦

Main dependencies:
- `streamlit` - Web UI framework
- `openai` - OpenAI and DeepSeek API client
- `google-generativeai` - Google AI API client
- `PyPDF2` - PDF processing
- `python-dotenv` - Environment variable management
- `pyyaml` - YAML configuration parsing

## Security Notes 🔒

- Never commit your `.env` file to version control
- Keep your API keys secure and don't share them
- The `.gitignore` file is configured to exclude sensitive files

## License 📄

This project is provided as-is for educational and personal use.

## Support 💬

If you encounter any issues or have questions:
1. Check the Troubleshooting section above
2. Verify your API keys are correctly configured
3. Ensure all dependencies are installed
4. Check that you're using Python 3.10 or higher

## Changelog 📝

### Version 0.1.0
- Initial release
- Support for OpenAI, Google AI, and DeepSeek
- PDF processing and text extraction
- Modern Streamlit UI
- YAML-based configuration
