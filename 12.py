expression = input().split()

num1 = float(expression[0])
operator = expression[1]
num2 = float(expression[2])

if operator == '+':
    result = num1 + num2
elif operator == '-':
    result = num1 - num2
elif operator == '*':
    result = num1 * num2
elif operator == '/':
    result = num1 / num2

if result.is_integer():
    print(int(result))
else:
    print(result)
