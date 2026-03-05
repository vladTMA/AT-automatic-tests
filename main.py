# main.py
import unicodedata

# Определяем гласные
vowels = ['а', 'е', 'ё', 'и', 'о', 'у', 'ы', 'э', 'ю', 'я']

# Считаем гласные
def count_vowels(s: str) -> int:
    s = unicodedata.normalize("NFC", s.lower())
    return sum(1 for ch in s if ch in vowels)

print([ord(ch) for ch in vowels])

if __name__ == "__main__":
    s = input("Enter a string: ")

