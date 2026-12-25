# def divide(a, b):
#     try:
#         print("Başlıyor")
#         result = a / b
#         print("Sonuç:", result)
#     except ZeroDivisionError:
#         print("Sıfıra bölünemez!")
#     print("Bitti")
# divide(10, 4)
# divide(5, 0)
from unittest import expectedFailure

# def readposint():
#     while True:
#         text = input("enter a positive integer: ")
#         try:
#             n = int(text)
#             if n > 0:
#                 return n
#             else:
#                 print(n,"is not a positive integer")
#         except ValueError:
#             print(text,"is not an integer, try again")
#
# number = readposint()
# print("the number you entered: ",number)






# def calculate(text):
#     parts = text.split()
#     if len(parts) != 3:
#         return "hatalı ifade"
#     operator = parts[1]
#     try:
#         a= float(parts[0])
#         b= float(parts[2])
#         if operator == "+":
#             return a+b
#         elif operator == "-":
#             return a-b
#         elif operator == "*":
#             return a*b
#         elif operator == "/":
#             return a/b
#         else:
#             return "bilinmeyen işlem"
#
#     except ValueError:
#         return "sayı değil"
#     except ZeroDivisionError:
#         return "you cannot divide by zero"
#     return result
#
#
# while True:
#     text = input("Operation (to quit press q)  ")
#     if text == "q":
#         break
#     print(calculate(text))






# def process(data, index):
#     try:
#         value = data[index]
#         result = 100 / value
#     except IndexError:
#         print("Geçersiz indeks")
#     except ZeroDivisionError:
#         print("Sıfıra bölme")
#     else:
#         print("Sonuç:", result)
#     finally:
#         print("İşlem tamam")
# nums = [4, 0, 5]
# process(nums, 0)
# process(nums, 1)
# process(nums, 7)


prices = {"elma": 10, "muz": 15, "armut": 20}
cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}

def totalCost(prices, cart):
    total = 0
    for item in cart:
        try:
            quantity = int(cart[item])
            total = total + prices[item] * quantity
        except ValueError:
            print("Invalid cart item")
        except KeyError:
            print("the key is not found")
    return total
print(totalCost(prices, cart))










