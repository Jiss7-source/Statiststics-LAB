s=input("enter a string:")
stack=[]
for char in s:
    if char == '(' or  char == '{' or  char == '[' :
        stack.append(char)
    elif char == ')':
        if not stack or stack[-1]!='(':
            print("invalid string")
            break
        stack.pop()
        
    elif char == '}':
        if not stack or stack[-1]!='{':
            print("invalid string")
            break
        stack.pop()
       
    elif char == ']':
        if not stack or stack[-1]!='[':
            print("invalid string")
            break
        stack.pop()
        
    else:
        print("invalid string")
        break
else:
    if not stack:
        print("valid string")
    else:
        print("invalid string")  