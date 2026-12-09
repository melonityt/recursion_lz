def find(num, d, spisok):                   #находим
    if d == num:                            #если число равно 1
        return spisok                       #условие выхода
    if num % d == 0:
        spisok.append(d)
    return find(num, d+1, spisok)           #добавляем в список все делители числа

def perfection(num, spisok):                #проверка на совершенность
    if num == sum(spisok):
        return 'совершенное число'
    else:
        return 'не совершенное число'
            
def main():
    num = int(input("Введите число: "))
    spisok = []
    print(f'{num} - {perfection(num,(find(num,1,spisok)))}')
    
if __name__ == '__main__':
    main()