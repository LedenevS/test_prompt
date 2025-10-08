"""PDF processing utilities for extracting text from CV files."""

import PyPDF2
from pathlib import Path
from typing import Optional


class PDFProcessor:
    """Handles PDF file processing and text extraction."""

    @staticmethod
    def extract_text_from_pdf(file_content: bytes) -> str:
        """
        Extract text content from PDF file.

        Args:
            file_content: Binary content of the PDF file

        Returns:
            Extracted text as a string

        Raises:
            Exception: If PDF processing fails
        """
        try:
            from io import BytesIO
            
            pdf_file = BytesIO(file_content)
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            
            text_content = []
            for page_num, page in enumerate(pdf_reader.pages):
                page_text = page.extract_text()
                if page_text:
                    text_content.append(f"--- Page {page_num + 1} ---\n{page_text}")
            
            return "\n\n".join(text_content)
        
        except Exception as e:
            raise Exception(f"Error extracting text from PDF: {str(e)}")

    @staticmethod
    def validate_pdf(file_content: bytes) -> bool:
        """
        Validate if the file is a valid PDF.

        Args:
            file_content: Binary content of the file

        Returns:
            True if valid PDF, False otherwise
        """
        try:
            from io import BytesIO
            
            pdf_file = BytesIO(file_content)
            PyPDF2.PdfReader(pdf_file)
            return True
        except Exception:
            return False

    @staticmethod
    def get_page_count(file_content: bytes) -> Optional[int]:
        """
        Get the number of pages in the PDF.

        Args:
            file_content: Binary content of the PDF file

        Returns:
            Number of pages or None if error occurs
        """
        try:
            from io import BytesIO
            
            pdf_file = BytesIO(file_content)
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            return len(pdf_reader.pages)
        except Exception:
            return None
