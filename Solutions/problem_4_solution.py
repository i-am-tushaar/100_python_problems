num = int(input("Enter the 3 digit number: "))

a = num % 10 #(345%10 = 5)
num = num // 10 #(345//10 = 34)
b = num % 10 #(34%10 = 4)
c = num // 10 #(34//10 =3)

sum = (a+b+c)
print(sum)