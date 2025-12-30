# credentials = {
#     "url": "https://www.google.com/search?q=google.com",
#     "user": "qa_tester",
#     "id": 555
# }
#
#
# print(f"Navigating to {credentials['url']}to log in as {credentials['user']},(ID {credentials['id']})")
# def perform_login(user):
#     print(f"Log in successful for user {user}")
# perform_login("Ravi")
# perform_login("raj")

# def adder(a, b):
#     total = a + b
#     return total
# result = adder(10, 5)
#
# print(result)

# def safe_divide(a,b):
#
#  try:
#      return a/b
#  except ZeroDivisionError:
#   print("Error: Cannot divide by zero")
#
#
# print(safe_divide(10,2))
# safe_divide(10,0)



x = input("Enter a value: ")
x = int(x)
d=input("operation")
y = input("Enter a value: ")
y = int(y)
if d=="+":
    print(x+y)
elif d=="*":
    print(x*y)
elif d=="-":
    print(x-y)
elif d== "%":
    print(x%y)
elif d == "%":
    print(x % y)
else:
    print("Invalid input")





