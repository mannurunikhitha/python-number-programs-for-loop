# Check Strong Number or Not Using For Loop
num=int(input('Enter Number: '))
Sum=0
for i in str(num):
    fact=1
    for j in range(1,int(i)+1):
        fact*=j
    Sum+=fact
if Sum==num:
    print('Strong Number')
else:
    print('Not A Strong Number')
