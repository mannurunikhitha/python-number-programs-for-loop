# Check Perfect Number or Not Using For Loop
num=int(input('Enter Number: '))
Sum=0
for i in range(1,num):
    if num%i==0:
        Sum+=i
if Sum==num:
    print('Perfect Number')
else:
    print('Not A Perfect Number')
