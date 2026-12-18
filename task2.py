def parse_item(line):
    first = line.partition("|") # режем по первой палочке
    code = first[0].strip()
    if first[1] == "": # если разделителя нет, то строка некорректная
        return None

    second = first[2].partition("|") # то, что осталось, режем по второй палочке
    name = second[0].strip()
    count = second[2].strip()
    if second[1] == "": # второй палочки нет, значит поля не хватает
        return None

    if code == "" or name == "" or count == "": # все поля должны быть заполнены
        return None
    if not count.isdigit(): # количество только из цифр
        return None
    if int(count) <= 0: # и больше нуля
        return None

    return (code.upper(), name, int(count)) # код большими буквами, количество числом

def main():
    tests = [" bk-12 | Тетрадь | 4 ", " pen-1|Ручка|0", "a-3|Ластик|два", "x-2|Папка"]
    for t in tests:
        res = parse_item(t)
        print(f'"{t}" ->', res)

if __name__ == "__main__":
    main()