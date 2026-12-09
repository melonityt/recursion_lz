
def convert(num,sist,final):                        #конвертируем в систему счисления
    final += (f'{num % sist},')                     #добовляем числа через ,
    if num // sist !=0:
        return convert((num//sist),sist,final)      #рекурсия
    else:
        return (final)

def translation(unsort):                            #перевод чисел больше 9
    massiv = unsort.split(',')
    for i in range(0, len(massiv)):
        if massiv[i] in {'10','11','12','13','14','15'}:
            if massiv[i] == '10':
                massiv[i] = 'A'
            elif massiv[i] == '11':
                massiv[i] = 'B'
            elif massiv[i] == '12':
                massiv[i] = 'C'
            elif massiv[i] == '13':
                massiv[i] = 'D'
            elif massiv[i] == '14':
                massiv[i] = 'E'
            elif massiv[i] == '15':
                massiv[i] = 'F'
    return ''.join(massiv[:-1][::-1])            #соединяем элементы маччива в 1 строку, обрезаем '' (пустой элемент) в конце и переворачиваем список справо на лево
            
def main():
    num = int(input("Введите число которое вы хотите конвертировать: "))
    sist = int(input("Введите систему счисления от 2 до 16: "))
    final = ''
    print(translation(convert(num, sist, final)))

if __name__ == '__main__':
    main()