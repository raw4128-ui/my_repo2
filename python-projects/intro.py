print("Hello World!")
# this is a comment like //
'''
this is like 
/*
comment line
*/
'''

x=100
y=5.5
x="hello"
print(x)

x=100+1
x=100/10
print(int(x))
print(x)
x=100//10
print(x)
x=101%10
min_val=min([1,2,3,4,5])
print(min_val)

x=2**4
x=pow(2,5)

if x>10:
    x=5
    y=10

if x>10 and y>5:
    print("x greater than 10")
    y=10

if x>10 or y==10:
    print("10")

if x < 0:
    x=0
elif x > 10:
    x=0
else:
    x=100

for i in range(5):
    print(i)

lst=[1,2,3,4,5]
for i in range(len(lst)-1,-1,-1):
    print(i,lst[i])

for i, num in enumerate(lst):
    print(i,num)

for val in lst:
    print(val)
num=0
while num < 10:
    print(num)
    num+=1

#Exercise 1
for i in range(1,21):
    if i%3==0:
        print(i)

#Exercise 2
num=1
sum=0
while num < 51:
    if num%2==0:
        sum=sum+num
    num+=1
print(sum)

#Exercise 3
numbers=[5,8,2,15,10,3,7]
for num in numbers:
    if num>5:
        print(num)

#Challenge: Running Sum
lst=[1,2,3,4,5]
lst2=[]
lst2.append(lst[0])
for i in range(1,len(lst)):
    lst2.append(lst[i]+lst2[i-1])
print(lst2)

#Functions
def hello():
    print("Hello World")
hello()

def greeting(name="Alice"):
    print("Hello", name)
greeting("Bob")
greeting()

#Exercise 1
def swap(lst):
    temp=lst[0]
    lst[0]=lst[-1]
    lst[-1]=temp
lst=[0,3,8,4,5]
swap(lst)
print(lst)

demo="Kathleen's email address is"
email="kathleen@gmail.com"

for c in demo:
    print(c)
last_char=email[-1]
print(last_char)

email="kmalone@gmail.com"
# str[start:end]
domain=email[8:17]
print(email[-4:]*2)
