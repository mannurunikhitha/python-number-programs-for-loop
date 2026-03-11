#Check Prime Number or Not Using For Loop

num=int(input('Enter Number: '))
count=0
for val in range(1,num+1):
    if num%val==0:
        count+=1
if count==2:
    print('Prime Number')
else:
    print('Not A Prime Number')
