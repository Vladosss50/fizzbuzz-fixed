def fizzbuzz(max_num):
    """This method implements FizzBuzz"""
    three_mul = 'fizz'
    five_mul = 'buzz'
    num1 = 3
    num2 = 5
    
    for i in range(1, max_num + 1):
        if i % num1 == 0 and i % num2 == 0:
            print(i, three_mul + five_mul)  # Выводит число и "fizzbuzz"
        elif i % num1 == 0:
            print(i, three_mul)              # Выводит число и "fizz"
        elif i % num2 == 0:
            print(i, five_mul)              # Выводит число и "buzz"
        else:
            print(i)                         # Выводит только число

# Вызов функции
fizzbuzz(20)