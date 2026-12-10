import calculator as calc

a = float(input("Unesite prvi broj: "))
b = float(input("Unesite drugi broj: "))

print("Sabiranje:", calc.add(a, b))
print("Oduzimanje:", calc.subtract(a, b))
print("Množenje:", calc.multiply(a, b))
print("Deljenje:", calc.divide(a, b))