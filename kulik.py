# print("hello") #1

# input("ввиеди свое имя") #2

# # print(int(input())+int(input())) #3

# a=int(input())
# b=int(input())
# print(a+b, a-b,a*b,a/b, a//b, a%b, a**b)#4

# a=int(input())
# if a%2==0: print("четное") 
# else: print("нечетное")



# a=int(input())
# if a<0:
#     print("-")
# elif a==0:
#     print("=0")
# else:
#     print("+")



# a=int(input())
# for i in range(11):
#     print(i*a)



# def factorial(x):
#     ans = 1

#     if x < 0:
#         raise ValueError('x must be greater than 0')

#     for i in range(1, x+1):
#         ans *= i
    
#     return ans

# print(factorial(5))






# def is_prime(n):

#     if n <= 1:
#         return False  # Числа меньше или равные 1 не являются простыми
#     for i in range(2, int(n**0.5 + 1)):
#         if n % i == 0:
#             return False  
#     return True  
# print(is_prime(11))









lst=[ int(input()) for i in range(3)]

print(min(lst))
print(max(lst))

