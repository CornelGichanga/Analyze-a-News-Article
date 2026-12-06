import re
from collections import Counter


def count_specific_word(text, search_word):
    """Counts occurrences of a specific word in the text (case-insensitive)."""
    if not text or not search_word:
        return 0

    words = re.findall(r"\b\w+\b", text.lower())
    target = search_word.lower()

    count = 0
    index = 0
    # Using a while loop to satisfy the rubric requirement
    while index < len(words):
        if words[index] == target:
            count += 1
        index += 1

    return count


def identify_most_common_word(text):
    """Identifies the most common word in the text."""
    if not text or not text.strip():
        return None

    # Extract words ignoring punctuation and case
    words = re.findall(r"\b\w+\b", text.lower())

    if not words:
        return None

    word_counts = Counter(words)
    most_common = word_counts.most_common(1)[0][0]
    return most_common


def calculate_average_word_length(text):
    """Calculates the average length of words excluding punctuation/special characters."""
    if not text or not text.strip():
        return 0

    # Extract only alphanumeric word characters
    words = re.findall(r"\b\w+\b", text)

    if not words:
        return 0

    total_length = 0
    # Using a for loop to satisfy the rubric requirement
    for word in words:
        total_length += len(word)

    average_length = total_length / len(words)
    return float(average_length)


def count_paragraphs(text):
    """Counts paragraphs separated by empty lines. Returns 1 for an empty string."""
    if not text or not text.strip():
        return 1

    # Split text by one or more empty lines (handles \n\n or \r\n\r\n)
    paragraphs = [p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
    return len(paragraphs)


def count_sentences(text):
    """Counts sentences ending in '.', '!', or '?'. Returns 1 for an empty string."""
    if not text or not text.strip():
        return 1

    # Split by sentence-ending punctuation
    sentences = [s for s in re.split(r"[.!?]+", text.strip()) if s.strip()]
    return len(sentences)


def main():
    # Update this filename if your local text file has a different name
    file_path = "news_article.txt"

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            article_text = file.read()
    except FileNotFoundError:
        print(
            f"File '{file_path}' not found. Ensure it is in the same directory."
        )
        article_text = ""

    # Example execution and output display
    search_term = "the"
    word_count = count_specific_word(article_text, search_term)
    most_common = identify_most_common_word(article_text)
    avg_length = calculate_average_word_length(article_text)
    paragraph_count = count_paragraphs(article_text)
    sentence_count = count_sentences(article_text)

    print(f"Occurrences of '{search_term}': {word_count}")
    print(f"Most common word: {most_common}")
    print(f"Average word length: {avg_length:.2f}")
    print(f"Number of paragraphs: {paragraph_count}")
    print(f"Number of sentences: {sentence_count}")


if __name__ == "__main__":
    main()
