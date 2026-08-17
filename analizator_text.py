def normalize_text(text):
    """
    Приводит текст к нижнему регистру и убирает знаки препинания.
    
    Args:
        text: исходная строка
    
    Returns:
        Нормализованная строка (только буквы и пробелы)
    """
    # Твоя реализация здесь
    
    text = text.lower()
    result = ""
    for char in text:
        if char.isalpha() or char.isspace():
            result += char

    return result    

def get_words(text):
    """
    Разбивает текст на список слов.
    
    Args:
        text: нормализованная строка
    
    Returns:
        Список слов
    """
    # Твоя реализация здесь
    text = text.split()
    return text

def longest_word(words):
    """
    Находит самое длинное слово в списке.
    
    Args:
        words: список слов
    
    Returns:
        Самое длинное слово (строка)
    """
    # Твоя реализация здесь
    if len(words) == 0:
        return ""
    return max(words, key=len)

def average_word_length(words):
    """
    Считает среднюю длину слова.
    
    Args:
        words: список слов
    
    Returns:
        Средняя длина (число с плавающей точкой)
    """
    # Твоя реализация здесь
    if len(words) == 0:
        return 0
    total_length = sum(len(word) for word in words)
    return total_length / len(words)
    

def count_target(words, target):
    """
    Считает количество вхождений слова target.
    
    Args:
        words: список слов
        target: слово для поиска
    
    Returns:
        Количество вхождений (число)
    """
    # Твоя реализация здесь
    
    return words.count(target)

def count_longer_than(words, threshold):
    """
    Считает количество слов длиннее порога.
    
    Args:
        words: список слов
        threshold: порог длины
    
    Returns:
        Количество слов (число)
    """
    # Твоя реализация здесь
    count = 0
    for word in words:
        if len(word) > threshold:
            count += 1

    return count    

def top_longest_words(words, n):
    """
    Находит n самых длинных слов.
    
    Args:
        words: список слов
        n: количество слов
    
    Returns:
        Список самых длинных слов
    """
    # Твоя реализация здесь

    return sorted(words, key=len, reverse=True)[:n]


def print_report(words, target, threshold):
    """
    Печатает отчет по тексту.
    
    Args:
        words: список слов
        target: слово для поиска
        threshold: порог длины
    """
    # Твоя реализация здесь
    print(f"Самое длинное слово: {longest_word(words)}")
    print(f"Средняя длина слова: {average_word_length(words)}")
    print(f"Количество вхождений слова '{target}': {count_target(words, target)}")
    print(f"Количество слов длиннее {threshold}: {count_longer_than(words, threshold)}")
    print(f"Топ-3 самых длинных слов: {top_longest_words(words, 3)}")
    

def main():
    """Основная функция программы."""
    print("=== 📊 Консольный анализатор текста ===")
    
    # 1. Вход
    text = input("Введите текст: ")
    target = input("Введите слово для поиска: ").lower()
    threshold = int(input("Введите порог длины слова: "))
    
    # 2. Подготовка данных
    normalized_text = normalize_text(text)
    words = get_words(normalized_text)
    
    # 3. Обработка и вывод
    print_report(words, target, threshold)

if __name__ == "__main__":
    main()