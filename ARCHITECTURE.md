# CV AI Analyzer - Architecture Documentation

## Overview

CV AI Analyzer follows a modular, extensible architecture based on SOLID principles, allowing easy integration of new AI providers and features.

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Streamlit Web UI                         │
│                       (app.py)                              │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ├─────────────┬──────────────┐
                      │             │              │
           ┌──────────▼────┐  ┌────▼─────┐  ┌────▼──────┐
           │  Config       │  │   PDF    │  │ Providers │
           │  Loader       │  │ Processor│  │  Factory  │
           └───────────────┘  └──────────┘  └─────┬─────┘
                                                   │
                              ┌────────────────────┼────────────────────┐
                              │                    │                    │
                    ┌─────────▼──────┐  ┌─────────▼──────┐  ┌─────────▼──────┐
                    │  OpenAI        │  │  Google AI     │  │  DeepSeek      │
                    │  Provider      │  │  Provider      │  │  Provider      │
                    └────────────────┘  └────────────────┘  └────────────────┘
```

## Component Breakdown

### 1. Presentation Layer

**File**: `app.py`

**Responsibilities**:
- User interface rendering
- User input handling
- Session state management
- Error display and user feedback

**Key Classes**:
- `CVAnalyzerApp`: Main application controller

**Design Patterns**:
- MVC (Model-View-Controller) pattern
- Singleton pattern for application instance

### 2. Business Logic Layer

#### Configuration Management

**File**: `utils/config_loader.py`

**Class**: `ConfigLoader`

**Responsibilities**:
- Load YAML configuration
- Provide access to provider settings
- Manage application settings

**Methods**:
- `get_providers()`: Retrieve all configured providers
- `get_enabled_providers()`: Filter enabled providers
- `get_provider_models(provider_key)`: Get models for specific provider
- `get_app_config()`: Get application-level settings

#### PDF Processing

**File**: `utils/pdf_processor.py`

**Class**: `PDFProcessor`

**Responsibilities**:
- Extract text from PDF files
- Validate PDF format
- Provide PDF metadata

**Methods**:
- `extract_text_from_pdf(file_content)`: Extract text content
- `validate_pdf(file_content)`: Verify PDF validity
- `get_page_count(file_content)`: Count PDF pages

### 3. Integration Layer

#### Base Provider (Abstract)

**File**: `providers/base_provider.py`

**Class**: `BaseAIProvider`

**Design Pattern**: Template Method Pattern

**Purpose**: Define common interface for all AI providers

**Abstract Methods**:
- `generate_response(prompt, cv_text, model_id)`: Generate AI response
- `test_connection()`: Test API connectivity

**Concrete Methods**:
- `_validate_api_key()`: Validate API key presence

#### OpenAI Provider

**File**: `providers/openai_provider.py`

**Class**: `OpenAIProvider`

**API**: OpenAI Chat Completions API

**Supported Models**:
- GPT-4o
- GPT-4o Mini
- GPT-4 Turbo
- GPT-3.5 Turbo

**Implementation Details**:
- Uses system/user message pattern
- Temperature: 0.7
- Max tokens: 2000

#### Google AI Provider

**File**: `providers/google_provider.py`

**Class**: `GoogleAIProvider`

**API**: Google Generative AI (Gemini)

**Supported Models**:
- Gemini 1.5 Pro
- Gemini 1.5 Flash
- Gemini Pro

**Implementation Details**:
- Uses Google's generative AI SDK
- Direct prompt formatting

#### DeepSeek Provider

**File**: `providers/deepseek_provider.py`

**Class**: `DeepSeekProvider`

**API**: DeepSeek API (OpenAI-compatible)

**Supported Models**:
- DeepSeek Chat
- DeepSeek Coder

**Implementation Details**:
- Uses OpenAI SDK with custom base URL
- Temperature: 0.7
- Max tokens: 2000

## Data Flow

### Analysis Request Flow

```
1. User enters prompt and uploads PDF
          ↓
2. UI validates input
          ↓
3. PDFProcessor extracts text from PDF
          ↓
4. ConfigLoader provides selected model info
          ↓
5. Provider factory creates appropriate provider instance
          ↓
6. Provider sends request to AI API
          ↓
7. AI API returns response
          ↓
8. Response displayed in UI
```

### Configuration Loading Flow

```
1. App starts
          ↓
2. ConfigLoader reads config.yaml
          ↓
3. Parse YAML into Python dict
          ↓
4. Validate structure
          ↓
5. Provide access methods to app
```

## Design Principles Applied

### SOLID Principles

1. **Single Responsibility Principle (SRP)**
   - Each class has one clear responsibility
   - `PDFProcessor` only handles PDF operations
   - `ConfigLoader` only handles configuration
   - Each provider only handles its specific API

2. **Open/Closed Principle (OCP)**
   - System is open for extension (new providers)
   - Closed for modification (existing providers unchanged)
   - Adding new provider requires only:
     - New provider class inheriting from `BaseAIProvider`
     - Configuration entry in `config.yaml`
     - Registration in `app.py`

3. **Liskov Substitution Principle (LSP)**
   - All providers are interchangeable
   - Any provider can be used without changing app logic
   - All implement same interface from `BaseAIProvider`

4. **Interface Segregation Principle (ISP)**
   - `BaseAIProvider` defines minimal required interface
   - No provider is forced to implement unused methods
   - Clean, focused interface

5. **Dependency Inversion Principle (DIP)**
   - App depends on `BaseAIProvider` abstraction
   - Not on concrete provider implementations
   - Enables easy testing and mocking

### Other Principles

**DRY (Don't Repeat Yourself)**
- Common validation in base class
- Shared utilities in utils package
- Configuration-driven model lists

**KISS (Keep It Simple, Stupid)**
- Clear, straightforward code
- Minimal complexity
- Easy to understand flow

**Separation of Concerns**
- UI logic separate from business logic
- Business logic separate from API integration
- Configuration separate from code

## Error Handling Strategy

### Layered Error Handling

1. **Provider Layer**
   - Catch API-specific errors
   - Convert to meaningful messages
   - Raise with context

2. **Business Logic Layer**
   - Validate inputs
   - Handle processing errors
   - Provide fallbacks where appropriate

3. **Presentation Layer**
   - Display user-friendly error messages
   - Provide actionable guidance
   - Maintain application state

### Error Types

- **Configuration Errors**: Missing or invalid config
- **API Errors**: API key issues, rate limits, network errors
- **Processing Errors**: PDF extraction failures
- **Validation Errors**: Invalid user input

## Security Considerations

### API Key Management
- Stored in environment variables
- Never committed to version control
- Validated before use
- Not logged or displayed

### Input Validation
- PDF format validation
- File size limits
- Sanitized prompts
- Type checking

### Error Messages
- No sensitive data in error messages
- No API keys or internal paths exposed
- User-friendly without revealing internals

## Extensibility Points

### Adding New Provider

1. Create new provider class inheriting from `BaseAIProvider`
2. Implement `generate_response()` and `test_connection()`
3. Add configuration to `config.yaml`
4. Register in `app.py` provider map
5. Add API key to environment variables

### Adding New Features

1. **Multiple File Upload**
   - Extend `PDFProcessor` to handle multiple files
   - Update UI for multiple file selection
   - Modify provider calls to handle multiple CVs

2. **Result Export**
   - Add export utilities in `utils/`
   - Add export buttons in UI
   - Support PDF/Word/Markdown formats

3. **Caching**
   - Add caching layer between UI and providers
   - Cache based on prompt + CV hash
   - Reduce API calls and costs

## Testing Strategy

### Unit Tests
- Test each utility class independently
- Mock external dependencies
- Test error conditions

### Integration Tests
- Test provider integrations with mock APIs
- Test full flow with test data
- Test error handling end-to-end

### Manual Testing
- Test each provider with real APIs
- Test various PDF formats
- Test error scenarios

## Performance Considerations

### Current Optimizations
- Lazy provider initialization
- Session state for PDF processing
- Minimal reprocessing on reruns

### Future Optimizations
- Implement caching layer
- Async API calls
- Background processing for large files
- Rate limiting and queuing

## Dependencies

### Core Dependencies
- `streamlit`: Web UI framework
- `python-dotenv`: Environment management
- `pyyaml`: Configuration parsing

### AI Provider SDKs
- `openai`: OpenAI and DeepSeek API
- `google-generativeai`: Google AI API

### Utilities
- `PyPDF2`: PDF processing
- `pillow`: Image support

## Configuration Management

### config.yaml Structure

```yaml
providers:
  <provider_key>:
    name: <display_name>
    enabled: <boolean>
    models:
      - id: <model_id>
        name: <display_name>
        description: <description>
        supports_vision: <boolean>

app:
  title: <app_title>
  max_file_size_mb: <integer>
  supported_formats: [<format_list>]
```

### Environment Variables

```
OPENAI_API_KEY=<key>
GOOGLE_API_KEY=<key>
DEEPSEEK_API_KEY=<key>
```

## Deployment Considerations

### Local Development
- Use `uv` for dependency management
- Virtual environment isolation
- Hot reload with Streamlit

### Production Deployment
- Use Docker container
- Set environment variables securely
- Configure HTTPS
- Implement rate limiting
- Add logging and monitoring

## Future Architecture Improvements

1. **Database Layer**
   - Store analysis history
   - User management
   - Session persistence

2. **Queue System**
   - Handle long-running analyses
   - Rate limiting
   - Background processing

3. **API Layer**
   - RESTful API for programmatic access
   - Authentication and authorization
   - API rate limiting

4. **Microservices**
   - Separate PDF processing service
   - Separate AI provider service
   - Message queue communication
