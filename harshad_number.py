# Check Harshad Number or Not Using For Loop
num=int(input('Enter Number: '))
Sum=0
for i in str(num):
    Sum+=int(i)
if num%Sum==0:
    print('Harshad Number')
else:
    print('Not A Harshad Number')
