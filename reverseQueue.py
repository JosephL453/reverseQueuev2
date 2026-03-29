from stack import Stack
from queue_1 import queue_1
# Reverse First K Elements
# Task: Reverse the order of the first K elements in a queue, leaving the rest unchanged.
# Input: Queue [10, 20, 30, 40, 50], K = 3.
# Goal: Output: [30, 20, 10, 40, 50].
# Logic (Give If Needed):
# Dequeue the first K elements and push them onto a Stack.
# Pop elements from the Stack and Enqueue them back into the Queue.
# Dequeue the remaining (N - K) elements and immediately Enqueue them again (to move them to the back).

K = 3
stack1 = Stack(K)
queue = queue_1(5)
queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)
queue.enqueue(40)
queue.enqueue(50)

for i in range(K):
    stack1.push(queue.getFront())
    queue.dequeue()
for j in range(K):
    queue.enqueue(stack1.pop())
for i in range(queue.size - K):
    temp = queue.getFront()
    queue.dequeue()
    queue.enqueue(temp)

queue.printQueue()



