def Nod(num1, num2):                            #подсчёт НОД
    if num1 != 0 and num2 !=0:                  #защита от деления на 0
        if num2 > num1:         
            if num2 % num1 !=0:                 
                return Nod(num1, num2 % num1)   #Евклид через рекурсию
            else:
                return num1
        else:
            if num1 % num2 !=0:
                return Nod(num2, num1 % num2)   #тоже Евклид через рекурсию но если 1 число больше 2
            else:
                return num2
    else:
        return 'необходимы натуральные числа'
            
def main():
    num1 = int(input("Введите первоое число: "))
    num2 = int(input("Введите второе число: "))
    print(Nod(num1,num2))
    
if __name__ == '__main__':
    main()