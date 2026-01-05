def add(a,b):
   result = a + b
   return result

def multiply(a,b):
    result = a * b
    return result

def divide(a,b):
    result = a/b
    return result

def mod(a,b):
    result = a % b
    return result

def exponent(a,b):
    result = a ** b
    return result

def subt(a,b):
    result = a - b
    return result

# https://www.codewars.com/kata/55a5befdf16499bffb00007b/train/python


def square_digits(num):
    num_str = str(num)
    result_str = str(num)
    result_str = ""
    for digit in num_str:
        result_str += str(int(digit)**2)
    return int(result_str)
# https://www.codewars.com/kata/546e2562b03326a88e000020/train/python


def descending_order(num):
    if num < 0:
        return "Number must be non-negative"
    numbers = list(str(num))
    numbers.sort(reverse=True)
    return int(''.join(numbers))
# https://www.codewars.com/kata/5467e4d82edf8bbf40000155/train/python