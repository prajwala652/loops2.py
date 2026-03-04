 #to print the range 
# for x in range(2,5,2):
#      print(x)

# #1. to print numbers from 10 to 40
# for  x in range(10,14):
#      print(x)

#step value is considering +1 by default.


#to print from 40 to 10
# for x in range(40,9,-1):
#      print(x)



 #sum of all numbers from 1 to 10
# sum=0
# for x in range(1,11):
#     sum=sum+x
#     #print(x)
# print(sum)

#sum of squares of all numbers from 1 to 10
# sum=0
# for x in range(1,11):
#      sum=sum+x**2
#      print(sum)

#print squares of all numbers in given range
"""
5--->10
square of 5 is 25
square of 6 is 36
square of 7 is 49
square of 10 is 100
"""

# starting_value=int(input("enter the start value :"))
# ending_value=int(input("enter the nding value :"))

# for i in range(starting_value,ending_value+1):
#      print(f"square of {i} is {i**2}")


# #print only vowels in given string
# str1="data science"

# seq='aeiouAEIOU'
# count=0
# for char in str1:
#      if char in seq:
#          count+=1
#          print(char)

# print(f"{count} vowels are available in the given string")



# str='madam'

#  str1='seven-hours'
# print characters in reverse



# for char in range (len(str1)-1,-1,-1):
#       print(str1[char])



#reverse a string and put it
# rev=""
# for char in range(len(sr1)-1,-1,-1):
#      print(char)
#      rev+=str1[char]
# print(rev)
# if(str1==rev):
#      print("it is palindrome")
# else:
#      print("it is not palindrome")



# set1={4,5,6,'hello','hi',12,13}
# for  x  in set1:
#     print(x)

# for x in range(len(set1)-1,-1,-1):
#     print(set1[x])
    # print(x)

#we can't access values in the set using indexes.

#while loop:
"""
when we need to execute statement in a loop until condition become true,then we can go for while loop.
when count of itreation is not known then we can go for while loop.
syntax:

while condition:
   set of statements

this will executes the statement in a loop or infinite loop until condition becomes fail.

"""

#for num in range(1,11):
     #print(num)


#with in the syntax of loop we have where we start and where we stop.
#if in while loop--->starting and upadting rules we need to write .

# num=1
# while(num<=10):
#     num+=1
#     print(num)
#     num+=1

# num=1
# while True:
#     print(num)

# str1="welcome"

# while x<=len(str1)-1:
#     print(x)
#     x+=1

# x=len(str1)-1
# while x>=0:
#     print(str1[x])
 #   x-=1




#num=1254
#print(num[2])


#print(125%10)


#1.1254--->need to print last digit 4
#2.make  125--->12

#12--->print 2
#make 1 and print-1


#TASK        TASK             TASK            TASK              TASK            TASK             TASK                 TASK               TASK                  TASK


num=1254
ld1=num%10
print("ld1 :",ld1)
rn1=num//10
print("rn1:",rn1)

ld2=rn1%10
print("ld2 :",ld2)
rn2=rn1//10
print("rn2:",rn2)


nums=1254
while nums!=0:
    print(nums%10)
    nums=nums//10