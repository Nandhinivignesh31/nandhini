'''no=int(input('Enter the number:'))
if(no%3==0)and(no%5==0):
    print('the number is divisible by both 3 and 5')
elif(no%3==0):
    print('the number is divisible by 3 only')
elif(no%5==0):
    print('the number is divisible by 5 only')
else:
    print('the number is neither divisible by 3 nor 5')

fruits=['apple','banana','orange','mango','grapes']
for f in fruits:
    print(f) 

for i in range(22):
    print(i)

    

for i in range(1,30,2):
    print(i,end='')



n=int(input('enter the number'))
for i in range(1,11):
    c = n*i
    print(n,'*',i,'=',c)



sum=0
for i in range (20):
    sum+i
    print('sum of the value is:',i)


sum=0
for i in range(2550):
    sum+i
print('sum is:',i)

size=['round','happy']
fruits=['apple','orange','grapes','dragon fruit']
for i in size:
    for j in fruits:
        print(i,j)



for i in range(0,5):
    for j in range(0,5):
        print('*',end=' ')
    print()



for i in range(1,8):
    print('*'*i,end=' ')
    print('*',end=' ')
print()   




n=int(input('Enter the number of rows:'))

for i in range(0,n):
    for j in range(0,i+1):
        print('$',end=' ')

    print()



for i in range(0,5):
    for j in range(0,5):
        print()'''



for i in range(5):
    for j in range(i+1):
        print(chr(j+65),end=' ')
    print()    

























