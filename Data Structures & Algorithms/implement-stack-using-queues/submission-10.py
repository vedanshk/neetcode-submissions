from collections import deque
class MyStack:

    def __init__(self):
        self.queue1 = deque([])
        self.queue2 = deque([])
        self.size =  0 

        

    def push(self, x: int) -> None:

        self.queue1.append(x)
        self.size = self.size + 1

    def pop(self) -> int:
        if self.empty():
            return 
        front = None
        while len(self.queue1) > 1 :
            front =  self.queue1[0]
        
            self.queue2.append(front)
            self.queue1.popleft()
        self.size = self.size - 1
        
        front = self.queue1.popleft()
        while len(self.queue2) != 0 :
            self.queue1.append(self.queue2.popleft())

        return front
    

    def top(self) -> int:

        if self.size == 0 :
            return 
        
        if len(self.queue1) >= 1:
            return self.queue1[-1]
        if len(self.queue2) >= 1:
            return self.queue2[-1]

        

    def empty(self) -> bool:
        return self.size == 0
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()