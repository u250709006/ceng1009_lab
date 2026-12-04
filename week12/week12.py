# def combine_lists(list1, list2):
#     combined = list1 + list2
#     print(combined)
#
# a =[1,2,3,4,]
# b=["red","yellow", "green"]
# combine_lists(a,b)
from encodings import normalize_encoding


# def print_common_elements(list1, list2):
#     for elem in list1:
#         if elem in list2:
#             print(elem)
#
# a= [1,2,3,4,5]
# b=[4, 5, 6, 7, 8]
# print_common_elements(a,b)



# def check_palindrome(a_list):
#     reversed_list = []
#     for elem in a_list:
#         reversed_list.insert(0,elem)
#     if reversed_list == a_list:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
#
# list=[1,2,3,2,1]
# b= [4,5,6]
# check_palindrome(list)
# check_palindrome(b)

# def second_largest(arr):
#     largest = max(arr)
#     second= None
#     for elem in arr:
#         if elem != largest:
#             if second == None or elem > second:
#                 second = elem
#     return second
#
# a = [1,2,3,4,5,6]
# print(second_largest(a))





# def filter_range(list):
#     result = []
#     for i in list:
#         if 10<=i<=50:
#             result.append(i)
#     return result
#
# a = [1,7,14,16,50,75]
# print(filter_range(a))









# def interleaveStrings(s1, s2):
#     result = ""
#     for i in range(len(s1)):
#         result += s1[i] + s2[i]
#     return result


# def factorial(n):
#     result = 1
#     for i in range(2, n+1):
#         result *= i
#     return result
#
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total += factorial(int(digit))
#     return total == n


# passed = 0
# failed = 0
# total_score= 0
# count = 0
#
# while True :
#     score = int(input("Enter score:"))
#     if score == -1:
#         break
#
#     total_score += score
#     count += 1
#
#     if score>= 60:
#         passed += 1
#     else:
#         failed += 1
#
#     print(f"Passed: {passed} ")
#     print(f"Failed: {failed} ")
#
# if count ==0 :
#     print("no scores entered")
# else:
#     average_score = total_score / count
#     print(f"Average: {average_score} ")






