"""String manipulation and simple English-language text analysis."""

from collections import Counter
import re


def count_letters(text: str) -> tuple[int, int]:
    """Count English vowels and consonants; skip other characters."""
    letters = [char for char in text.lower() if "a" <= char <= "z"]
    vowels = sum(char in "aeiou" for char in letters)
    return vowels, len(letters) - vowels


def is_palindrome(text: str) -> bool:
    """Ignore punctuation, whitespace and case; empty input is a palindrome."""
    normalized = "".join(char for char in text.casefold() if char.isalnum())
    return normalized == normalized[::-1]


def word_frequency(text: str) -> dict[str, int]:
    """Count case-insensitive words; keep internal apostrophes."""
    words = re.findall(r"\b[^\W_]+(?:['’][^\W_]+)*\b", text.casefold())
    return dict(Counter(words))


def analyze_text(text: str) -> dict:
    vowels, consonants = count_letters(text)
    frequencies = word_frequency(text)
    return {
        "length": len(text),
        "reversed": text[::-1],
        "palindrome": is_palindrome(text),
        "vowels": vowels,
        "consonants": consonants,
        "word_count": sum(frequencies.values()),
        "word_frequency": frequencies,
    }


def main() -> None:
    for key, value in analyze_text("Never odd or even").items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
