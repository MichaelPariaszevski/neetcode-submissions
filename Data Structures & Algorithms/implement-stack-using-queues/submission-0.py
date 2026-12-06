class MyStack:

    def __init__(self):
        self.queue: List[int] = []
        

    def push(self, x: int) -> None:
        curr_len = len(self.queue)

        self.queue.append(x)

        for _ in range(curr_len): 
            front_val = self.pop()
            self.queue.append(front_val)

        

    def pop(self) -> int:
        front_val = self.queue[0]

        self.queue = self.queue[1:]

        return front_val
        

    def top(self) -> int:
        return self.queue[0]
        

    def empty(self) -> bool:
        return True if len(self.queue) <= 0 else False
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()