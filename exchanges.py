def exchange(spisok):
    if len(spisok) <= 1:
        return [spisok]

    final = []
    for i in range(0, len(spisok)):
        first = spisok[i]
        promegutok = spisok[:i] + spisok[i + 1:]
        for p in exchange(promegutok):
            final.append([first] + p)               # p мини перестановка

    return final

def main():
    spisok = []
    spisok = list(map(int, input("Введите список: ").split(' ')))
    print(exchange(spisok))
    
main()