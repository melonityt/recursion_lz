def find(num, d, spisok):
    if num % d == 0:
        return spisok + find(num, d + 1)
    else:
        return find(num, d + 1)
    


# def Perfection(num):
#     if num % 
#     final += (f',')
            
def main():
    num = int(input("Введите число: "))
    spisok = []
    print(find(num, 1, spisok))
    
main()