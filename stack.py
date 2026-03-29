class Stack:
    def __init__(self, n):
        self.stack = []
        self.n = n
    
    def push(self, k):
        if len(self.stack) >= self.n:
            print("Stack Is Full")
        else:
            self.stack.append(k)
    def pop(self):
        if len(self.stack) == 0:
            print("Stack Is Empty")
        else:
            self.stack.pop(-1)
    def top(self):
        if len(self.stack) == 0:
            print("Stack Is Empty")
        return self.stack[-1]