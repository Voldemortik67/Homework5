def make_rating(students):
    result = sorted(students, key=lambda s: (-s[1], s[0].lower()))# минус перед баллами, чтобы больший балл был раньше, а имена сравниваем через lower()
    return result

def main():
    students = [("Борис", 80), ("анна", 95), ("Вера", 80), ("Глеб", 95)]
    rating = make_rating(students)
    print("Рейтинг:", rating)
    print("Исходный список после сортировки:", students) # должен остаться как был

    empty = []
    print("Пустой список:", make_rating(empty))

if __name__ == "__main__":
    main()