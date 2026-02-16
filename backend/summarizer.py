import re

def generate_summary(text: str, max_sentences: int = 3):
    # Split text into sentences using regex
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())

    # Remove very short sentences
    sentences = [s for s in sentences if len(s.split()) > 5]

    return sentences[:max_sentences]
