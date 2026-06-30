#DAY 2
#string
#1 reverse a string  
a="python"
rev=""
for i in a:
    print(i)
    rev=i+rev
print(rev)
    
#2 check palindrome

a=str(input("enter the string::"))
a=a.upper()
b=a[::-1]
if a == b:
    print("palindrome")
else:
    print("not plaindrome")
    
#3count vowels
a=str(input("enter a string::"))
vow="aeiouAEIOU"
count=0
for i in a:
    if i in vow:
        print(i,end=" ")
        count+=1
print(count)

#4 character frequency
a="programming"
freq={}
for i in a:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1
print(freq)

#5 remove duplicate
a="abcdeabcdfgh"
unique=" "
for i in a:
    if i not in unique:
        unique=unique+i
print(unique)

#6 anagram

a="listen"
b="Silent"
a=a.lower()
b=b.lower()
if sorted(a)==sorted(b):
    print("Anagram")
else:
    print("Not a Anagram")
    


#without inbuild method
a="hello i am ash"
count=1
for i in a:
    if i == " ":
        count+=1
    if i!=" ":
        print(i,end="")
print(count)

#8 First Non Reapeating character
a="aabbccddeff"
freq={}
for i in a:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1
for i in freq:
    if freq[i]==1:
       print(i)
       
#9 longest word in a string
a="machine learning is subset of artificial intellegence"

words=a.split()
longest=words[0]

for i in words:
    if len(i)> len(longest):
        longest=i
print(longest)

#10 string comprehension
a="aabbcdd"
prev=a[0]
count=1
for i in a[1:]:
    if i == prev:
        count+=1  
    else:
        print(prev,count,end=" ")
        prev=i
        count=1
print(prev,count)

#11 reverse word

a="i love java"
b=a.split()
for i in range(len(b)-1,-1,-1):
    print(b[i],end=" ")

