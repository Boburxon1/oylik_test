def fizz_buzz(n):
    number = []
    for i in range(1, n+1):
        if i % 15 == 0:
            number.append("FizzBuzz")
        elif i % 3 == 0:
            number.append("Fizz")
        elif i % 5 == 0:
            number.append("Buzz")
        else:
            number.append(str(i))
    return number
print(fizz_buzz(100))
assert fizz_buzz(3) == ["1", "2", "Fizz"]
assert fizz_buzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
assert fizz_buzz(15) == ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz", "11", "Fizz", "13", "14", "FizzBuzz"]



