def exchange(spisok):                               #нахождение перестановок                  
    if len(spisok) <= 1:                            #предохранитель от нулевых списков
        return [spisok]
    final = []
    for i in range(0, len(spisok)):
        first = spisok[i]                           #перебор первых элементов
        promegutok = spisok[:i] + spisok[i + 1:]
        for p in exchange(promegutok):
            final.append([first] + p)               # p мини перестановка

    return final

def main():
    spisok = []
    spisok = list(map(int, input("Введите список: ").split(' ')))           #создаём список через ввод с пробелами
    print(exchange(spisok))
    
if __name__ == '__main__':
    main()