#A stack is a linear data structure that works on LIFO(last in first out) principle.
#Which means the item that has been added last will be picked up first.

#[] to make an empty stack
#4 main operations to work on stack: push (add a value on top), pop (remove the value on top), peak/top (check the value on top), isEmpty (check if the stack is empty)

class Stack:
    def __init__(self,n): #self is the current object in creation, n is the maximum size of stack
        self.stack = []
        self.n = n
    
    def push(self,m):
        if len(self.stack) < self.n:
            self.stack.append(m)
        else:
            print("The stack is full.")
    
    def pop(self):
        if len(self.stack) == 0:
            print("The stack is empty.")
        else:
            self.stack.pop(-1) #-1 refers to the element on top

    def peak(self):
        if len(self.stack) == 0:
            print("The stack is empty.")
        else:
            return self.stack[-1]
        
    def size(self):
        return len(self.stack)
    
    def display(self):
        print(self.stack)

s = Stack(5)
s.push(12)
s.push(24)
s.push(31)
s.push(44)
s.push(55)

s.pop()
print(s.peak())
print(s.size())

s.display()