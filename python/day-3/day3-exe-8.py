num=int(input("Enter desired four digit number: "))
thousand_digit=num//1000
hundred_digit=(num//100)%10
ten_digit=(num//10)%10
unit_digit=num%10

print(f"The thousand digit is {thousand_digit}")
print(f"The hundred digit is {hundred_digit}")
print(f"The ten digit is {ten_digit}")
print(f"The unit digit is {unit_digit}")
print(f"The sum of thousand digit and ten digit is {thousand_digit + ten_digit}")