"""Utility for formatting AI responses in a beautiful and readable way."""

import json
import re
from typing import Any, Dict


class ResponseFormatter:
    """
    Formats AI responses for beautiful display in Streamlit.
    Handles JSON formatting, code blocks, and markdown rendering.
    """

    @staticmethod
    def is_json(text: str) -> bool:
        """
        Check if the given text is valid JSON.

        Args:
            text: Text to validate

        Returns:
            True if text is valid JSON, False otherwise
        """
        try:
            json.loads(text.strip())
            return True
        except (json.JSONDecodeError, ValueError):
            return False

    @staticmethod
    def format_json(json_str: str) -> str:
        """
        Format JSON string into a beautiful, readable format.

        Args:
            json_str: JSON string to format

        Returns:
            Formatted JSON as markdown code block
        """
        try:
            data = json.loads(json_str.strip())
            formatted_json = json.dumps(data, indent=2, ensure_ascii=False)
            return f"```json\n{formatted_json}\n```"
        except (json.JSONDecodeError, ValueError):
            return json_str

    @staticmethod
    def format_text(text: str) -> str:
        """
        Format plain text response with proper markdown and code block handling.

        Args:
            text: Text to format

        Returns:
            Formatted text with proper markdown
        """
        # Check if text already has markdown formatting
        if re.search(r'```|#{1,6}\s|\*\*|__|\n-\s|\n\d+\.', text):
            return text
        
        # Otherwise, just return the text as is
        return text

    @staticmethod
    def format_response(content: str) -> str:
        """
        Intelligently format response content based on its structure.

        Args:
            content: Raw response content

        Returns:
            Formatted content ready for display
        """
        if not content:
            return "*No response generated*"
        
        content = content.strip()
        
        # Check if entire response is JSON
        if ResponseFormatter.is_json(content):
            return ResponseFormatter.format_json(content)
        
        # Otherwise format as text (may contain markdown)
        return ResponseFormatter.format_text(content)

    @staticmethod
    def create_usage_display(
        input_tokens: int,
        output_tokens: int,
        total_cost: float
    ) -> str:
        """
        Create a beautiful display for token usage and cost information.

        Args:
            input_tokens: Number of input tokens used
            output_tokens: Number of output tokens used
            total_cost: Total cost in USD

        Returns:
            Formatted HTML/markdown string for display
        """
        total_tokens = input_tokens + output_tokens
        
        usage_info = f"""
### 📊 Token Usage & Cost

| Metric | Value |
|--------|-------|
| 🔹 Input Tokens | {input_tokens:,} |
| 🔸 Output Tokens | {output_tokens:,} |
| 🔷 Total Tokens | {total_tokens:,} |
| 💵 Total Cost | ${total_cost:.6f} USD |
"""
        return usage_info

    @staticmethod
    def create_full_display(
        content: str,
        input_tokens: int,
        output_tokens: int,
        total_cost: float
    ) -> str:
        """
        Create a complete formatted display with response and usage info.

        Args:
            content: AI response content
            input_tokens: Number of input tokens used
            output_tokens: Number of output tokens used
            total_cost: Total cost in USD

        Returns:
            Complete formatted display string
        """
        formatted_content = ResponseFormatter.format_response(content)
        usage_display = ResponseFormatter.create_usage_display(
            input_tokens,
            output_tokens,
            total_cost
        )
        
        full_display = f"""
{formatted_content}

---

{usage_display}
"""
        return full_display

