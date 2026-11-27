a=34.45
print(a)
print(type(a))
#True="hello"  it is string
#print(True)

#mynameis
myNameIs=78 #camelcase
my_name_is=90 #snakecase
MyNameIs=55#pascalcase


#1)Numeric Data Type=integer,float,complex
#2)Text data type=String
#3)Sequence data type=list,range,tuple
a=[12,34,"hello"] #it is list(mutable(change garna milni))
b=(45,"hello")#it is tuple(immutable(change garna namilni))
#a=range(start,end,step) it is the syntax of range

#4)set data type=set(mutable),frozen set(immutable)
#5)Map data type=dictionary(pair of key and value)
grade={
    "name":"sita",# name is key and sita is value
    "age":78
}
#6)Binary data type=bytes,bytearray
#7)Boolean data type=True and False
#8)None data type
a=None
print(a)


#conditional statement
a="welcome to my bus"
print(a.center(50,"*"))
age=int(input("enter your age:"))
if age<12:
    print("you have to pay 20rs")
elif age<18 and age>12:
    print("you have to pay rs50")
else:
    print("you have to pay rs80")
    

    #loop
    #for loop

    for i in range(1,11,1):
        print(i) #output=1 2 3 4 5 6 7 8 9 10
#while loop
    while 3>2:
        print("hello") #hello infinity samma janxa

i=1#first iteration
while i<7:
    print("hello")
    i=i+1

    #function:
    #type of function=Build-in-function,

    # print(),input(),sum(),max(),min()
    # user defined function
    def show(): #show is function name
        print("welcome")
    show()


    def fact():
        print("hello")
        return 2 #return vnda tala ko run hunna and the output is hello 2
    print("lumbini city college")
    print(fact())
 