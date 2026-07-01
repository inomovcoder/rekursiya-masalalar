def ikkilik_son(n):
    if n == 0:
        return 
    
    ikkilik_son(n // 2)
    print(n % 2, end = " ") 



n = int(input("N ni kiriting: "))

print(ikkilik_son(n))
    
