# Check Palindrom Number or Not Using For Loop
num=int(input('Enter Number: '))
Sum=''
for i in str(num):
    Sum=i+Sum
if int(Sum)==num:
    print('Palindrom Number')
else:
    print('Not Palindrom Number')

#Another Approach
    
num=int(input('Enter Number: '))
Sum=0
dup=num
for i in str(num):
    rem=dup%10
    Sum=Sum*10+rem
    dup//=10
if Sum==num:
        print('Palindrom Number')
else:
    print('Not Palindrom Number')
    
