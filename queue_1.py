class queue_1():
    def __init__(self, size):
        self.queue = [None]*size
        self.front = 0
        self.rear = 0
        self.size = size
        self.available = size

    def enqueue(self, item):
        if (self.available > 0):
            self.queue[self.rear] = item
            self.rear = (self.rear + 1) % self.size
            self.available -= 1
        else:
            print("Queue Is Full")

    def dequeue(self):
        if (self.available != self.size):
            self.queue[self.front] = None
            self.front = (self.front + 1) % self.size
            self.available += 1
        else:
            print("Queue is Empty")
    
    def getRear(self):
        return self.queue[self.rear]
    
    def getFront(self):
        return self.queue[self.front]

    def printQueue(self):
        print(self.queue)

    