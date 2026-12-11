class Stack:
    def __init__(self):
        self.container= []
    def push(self,value):
        self.container.append(value)
    def pop(self):
        if self.is_empty():
            return None
        return self.container.pop()
    def peek(self):
        if self.is_empty():
            return None
        return self.container[-1]
    def is_empty(self):
        return len(self.container)==0
    def size(self):
        return len (self.container)
    def reverse(self):
        return self.container[::-1]#try [-1::]- it would return only the last element as a list
    def __str__(self):#this function allows print to display the stck contents cleanly
        return str(self.container)

def is_match(ch1,ch2):
    match_dict={
        ']':'[',
        ')':'(',
        '}':'{'
    }
    return match_dict[ch1]==ch2

def is_balanced(s):
    stack=Stack()
    for ch in s:
        if ch=='(' or ch=='{' or ch=='[':
            stack.push(ch)
        if ch==')' or ch=='}' or ch=="]":
            if stack.size()==0:
                return False
            if not is_match(ch, stack.pop()):
                return False
    if stack.size()==0:   
        print("The file is balanced")
        return True
    return False
            


if __name__=='__main__': 
    a=Stack()
    a.push("h")
    a.push("i")
    print(a)
    print(a.reverse())
    s='((('
    print(is_balanced(s))