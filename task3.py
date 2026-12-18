def select_orders(codes):
    # проверяем: после strip код начинается с ORD-, длина 8 и после дефиса одни цифры
    good = list(filter(lambda c: c.strip().upper().startswith("ORD-") and len(c.strip()) == 8 and c.strip()[4:].isdigit(), codes))

    result = [] # новый список, исходный не трогаем
    for c in good:
        result.append(c.strip().upper()) # приводим к виду ORD-1234
    return result

def main():
    data1 = [" ord-0123 ", "ORD-77", "abc-1234", "Ord-9981", "ORD-12A4"]
    data2 = []

    print(data1, "->", select_orders(data1))
    print(data2, "->", select_orders(data2))
    print("исходный список:", data1) # проверяем, что он не изменился

if __name__ == "__main__":
    main()