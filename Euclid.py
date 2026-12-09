def Nod(num1, num2):
    if num1 != 0 and num2 !=0:
        if num2 > num1:
            if num2 % num1 !=0:
                return Nod(num1, num2 % num1)
            else:
                return num1
        else:
            if num1 % num2 !=0:
                return Nod(num2, num1 % num2)
            else:
                return num2
    else:
        return 'необходимы натуральные числа'
            
def main():
    num1 = int(input("Введите первоое число: "))
    num2 = int(input("Введите второе число: "))
    print(Nod(num1,num2))
    
main()