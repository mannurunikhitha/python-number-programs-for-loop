# Check Fascinating Number or Not Using For Loop
num=int(input('Enter Number: '))
result=str(num*1)+str(num*2)+str(num*3)
for i in range(1,10):
    if str(i) not in result:
        print('Not A Fascinating Number')
        break
else:
    print('Fascinating Number')
    
