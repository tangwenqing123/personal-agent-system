"""File parsing service - Handle PDF, TXT, EPUB file parsing"""

import os
import re
from typing import Optional, List, Dict, Any
from pathlib import Path

from app.utils.logger import get_logger

logger = get_logger(__name__)


class FileParser:
    """File parser for various book formats"""

    @staticmethod
    def parse_file(file_path: str) -> Dict[str, Any]:
        """Parse file based on extension"""
        path = Path(file_path)
        extension = path.suffix.lower()

        if extension == '.pdf':
            return FileParser.parse_pdf(file_path)
        elif extension == '.txt':
            return FileParser.parse_txt(file_path)
        elif extension == '.epub':
            return FileParser.parse_epub(file_path)
        else:
            raise ValueError(f"Unsupported file format: {extension}")

    @staticmethod
    def parse_txt(file_path: str) -> Dict[str, Any]:
        """Parse plain text file"""
        logger.info(f"Parsing TXT file: {file_path}")

        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Split into chapters (basic logic)
        chapters = FileParser._split_into_chapters(content)

        return {
            'title': Path(file_path).stem,
            'content': content,
            'chapters': chapters,
            'total_chars': len(content),
            'total_words': len(content.split()),
        }

    @staticmethod
    def _split_into_chapters(content: str) -> List[Dict[str, str]]:
        """Split content into chapters"""
        # Simple chapter detection
        chapter_pattern = r'(?:^|\n)(?:第[一二三四五六七八九十\d]+[章卷]|Chapter \d+|Part \d+|[IVX]+[\.\)])'
        parts = re.split(chapter_pattern, content, flags=re.MULTILINE)

        chapters = []
        for i, part in enumerate(parts):
            if part.strip():
                chapters.append({
                    'chapter_number': str(i + 1),
                    'title': f'第{i + 1}章',
                    'content': part.strip()
                })

        # If no chapters detected, create single chapter
        if not chapters:
            chapters.append({
                'chapter_number': '1',
                'title': '全文',
                'content': content
            })

        return chapters

    @staticmethod
    def parse_pdf(file_path: str) -> Dict[str, Any]:
        """Parse PDF file"""
        logger.info(f"Parsing PDF file: {file_path}")

        try:
            import PyPDF2

            with open(file_path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                pages = []

                for i, page in enumerate(reader.pages):
                    text = page.extract_text()
                    pages.append({
                        'page_number': i + 1,
                        'text': text
                    })

                # Combine all text
                full_content = '\n\n'.join([p['text'] for p in pages])

                # Extract title from first page
                title = pages[0]['text'][:100] if pages else Path(file_path).stem

                return {
                    'title': title,
                    'content': full_content,
                    'pages': pages,
                    'total_pages': len(pages),
                    'total_chars': len(full_content),
                }

        except ImportError:
            logger.warning("PyPDF2 not installed, using basic parsing")
            return {
                'title': Path(file_path).stem,
                'content': 'PDF parsing requires PyPDF2. Please install: pip install PyPDF2',
                'chapters': [],
                'error': 'PyPDF2 not installed'
            }
        except Exception as e:
            logger.error(f"Failed to parse PDF: {e}")
            raise

    @staticmethod
    def parse_epub(file_path: str) -> Dict[str, Any]:
        """Parse EPUB file"""
        logger.info(f"Parsing EPUB file: {file_path}")

        try:
            import ebooklib
            from ebooklib import epub

            book = epub.read_epub(file_path)

            # Extract metadata
            title = book.get_metadata('DC', 'title')
            title = title[0][0] if title else Path(file_path).stem

            author = book.get_metadata('DC', 'creator')
            author = author[0][0] if author else ''

            # Extract content
            chapters = []
            full_content = ""

            for item in book.get_items():
                if item.get_type() == 9:  # EPUBHtml
                    content = item.get_content()
                    # Strip HTML tags
                    text = re.sub(r'<[^>]+>', '', content.decode('utf-8', errors='ignore'))
                    if text.strip():
                        chapters.append({
                            'title': item.get_name(),
                            'content': text.strip()
                        })
                        full_content += text + '\n\n'

            return {
                'title': title,
                'author': author,
                'content': full_content,
                'chapters': chapters,
                'total_chapters': len(chapters),
                'total_chars': len(full_content),
            }

        except ImportError:
            logger.warning("ebooklib not installed, using basic parsing")
            return {
                'title': Path(file_path).stem,
                'content': 'EPUB parsing requires ebooklib. Please install: pip install ebooklib',
                'chapters': [],
                'error': 'ebooklib not installed'
            }
        except Exception as e:
            logger.error(f"Failed to parse EPUB: {e}")
            raise

    @staticmethod
    def extract_chapters_from_content(content: str) -> List[Dict[str, str]]:
        """Extract chapters from raw content"""
        # Various chapter patterns
        patterns = [
            r'(?:^|\n)(第[一二三四五六七八九十\d]+[章卷])\s*(.+)',
            r'(?:^|\n)(Chapter \d+)\s*[:\-]?\s*(.+)',
            r'(?:^|\n)(Part [IVX]+)\s*[:\-]?\s*(.+)',
        ]

        chapters = []
        current_chapter = {'title': '前言', 'content': ''}

        for line in content.split('\n'):
            matched = False
            for pattern in patterns:
                match = re.match(pattern, line.strip())
                if match:
                    # Save previous chapter
                    if current_chapter['content']:
                        chapters.append(current_chapter)

                    # Start new chapter
                    current_chapter = {
                        'title': match.group(1),
                        'content': ''
                    }
                    matched = True
                    break

            if not matched:
                current_chapter['content'] += line + '\n'

        # Add last chapter
        if current_chapter['content']:
            chapters.append(current_chapter)

        # If no chapters, create single chapter
        if not chapters:
            chapters.append({
                'title': '全文',
                'content': content
            })

        return chapters


file_parser = FileParser()
