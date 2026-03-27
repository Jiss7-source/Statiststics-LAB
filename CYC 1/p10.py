s=input("enter a sentence:")
c=0
v=0
q=0
w=0
words=s.split()
for char in s:
    if char.lower() in 'aeiou':
        v=v+1
    elif char.lower().isalpha():
        c=c+1
    elif char.lower() == '?':
        q=q+1
print("the no of vowels is:",v)        
print("the no of consts is:",c)  
print("the no of words is:",len(words))  
print("the no of qmarks is:",q)  
    




