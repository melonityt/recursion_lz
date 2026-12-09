def find(num, d, spisok):
    if d == num:
        return spisok                       #условие выхода
    if num % d == 0:
        spisok.append(d)
    return find(num, d+1, spisok)

def perfection(num, spisok):
    if num == sum(spisok):
        return 'совершенное число'
    else:
        return 'не совершенное число'
            
def main():
    num = int(input("Введите число: "))
    spisok = []
    print(f'{num} - {perfection(num,(find(num,1,spisok)))}')
    
main()