def list_digits(n):
    list_digits = []
    
    while n > 0:
        digit = n % 10
        list_digits.append(digit)
        n = n // 10
    
    list_digits.reverse()
    
    return list_digits


print(f"{list_digits(123)}")

