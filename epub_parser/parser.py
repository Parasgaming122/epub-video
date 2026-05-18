import os
from bs4 import BeautifulSoup
import ebooklib
from ebooklib import epub

def extract_chapters(epub_path):
    """
    Extracts text content from an EPUB file.
    Returns a list of chapters (strings).
    """
    try:
        book = epub.read_epub(epub_path)
    except Exception as e:
        print(f"Error reading EPUB: {e}")
        return []

    chapters = []
    
    # Iterate through items in the EPUB
    for item in book.get_items():
        if item.get_type() == ebooklib.ITEM_DOCUMENT:
            # Parse HTML content
            soup = BeautifulSoup(item.get_content(), 'html.parser')
            
            # Extract text
            text = soup.get_text()
            
            # Clean up whitespace and empty lines
            lines = [line.strip() for line in text.splitlines() if line.strip()]
            cleaned_text = '\n\n'.join(lines)
            
            if cleaned_text:
                chapters.append(cleaned_text)
                
    return chapters

def split_text(text, max_words=5000):
    """
    Splits text into chunks of at most max_words.
    Tries to split at paragraph boundaries (\n\n) to keep content coherent.
    """
    paragraphs = text.split('\n\n')
    chunks = []
    current_chunk = []
    current_words = 0
    
    for para in paragraphs:
        words_in_para = len(para.split())
        
        # If adding this paragraph exceeds the limit
        if current_words + words_in_para > max_words:
            # Save the current chunk if it has content
            if current_chunk:
                chunks.append('\n\n'.join(current_chunk))
                current_chunk = []
                current_words = 0
            
            # If a single paragraph is larger than max_words, we must split it
            if words_in_para > max_words:
                words = para.split()
                for i in range(0, len(words), max_words):
                    chunks.append(' '.join(words[i:i + max_words]))
                continue
                
        current_chunk.append(para)
        current_words += words_in_para
        
    # Add the last chunk
    if current_chunk:
        chunks.append('\n\n'.join(current_chunk))
        
    return chunks

def parse_range(range_str, max_len):
    """
    Parses a range string like '1-10' or '1,2,3' or 'all' into a list of indices.
    Assumes 1-based indexing from user input and returns 0-based indices.
    """
    if range_str.lower() == 'all':
        return list(range(max_len))
        
    indices = []
    parts = range_str.split(',')
    for part in parts:
        part = part.strip()
        if '-' in part:
            try:
                start, end = map(int, part.split('-'))
                # Convert to 0-indexed
                indices.extend(range(start - 1, end))
            except ValueError:
                print(f"Skipping invalid range: {part}")
        else:
            try:
                indices.append(int(part) - 1)
            except ValueError:
                print(f"Skipping invalid index: {part}")
            
    # Filter out invalid indices and duplicates
    return sorted(list(set([i for i in indices if 0 <= i < max_len])))

if __name__ == "__main__":
    # Quick test if run directly
    print("Parser module loaded.")
