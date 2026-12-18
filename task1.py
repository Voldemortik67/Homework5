def clean_names(text):
    text = text.strip() # убираем пробелы в начале и конце
    if text == "": # если ничего не осталось, возвращаем пустую строку
        return ""
    words = text.split() # split() без аргументов сам убирает лишние пробелы между словами
    for i in range(len(words)):
        words[i] = words[i].title() # первая буква заглавная, остальные маленькие
    result = ", ".join(words) # склеиваем имена через запятую и пробел
    return result

def main():
    tests = ["  аННА    иВАН   МАРИЯ  ", " пЕТР ", "     "]
    for t in tests:
        res = clean_names(t)
        print(f'"{res}"')

if __name__ == "__main__":
    main()