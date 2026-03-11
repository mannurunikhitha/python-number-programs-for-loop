# Check Armstrong Number or Not Using For Loop
num=int(input('Enter Number: '))
dup=num
Sum=0
power=len(str(num))
for i in str(num):
    Sum+=(int(i)**power)
if Sum==dup:
    print('Armstrong Number')
else:
    print('Not An Armstrong Number')
    
