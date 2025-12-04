number = int(input("Enter a number: "))

binary = ""   

while number > 0:
    remainder = number % 2
    number = number // 2
    binary += str(remainder)  


print(binary[::-1])



    


