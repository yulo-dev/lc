class MyCircularQueue:

    def __init__(self, k: int):
        self.queue = [-1] * k
        self.size = k
        self.first = 0
        self.last = -1
        self.cnt = 0

    def enQueue(self, value: int) -> bool:
        if not self.isFull():
            # +1是確保移動到下個位子 
            # %self.size是移到尾端會繞回開頭
            self.last = (self.last + 1) % self.size 
            self.queue[self.last] = value
            self.cnt += 1
            return True

        else:
            return False

    def deQueue(self) -> bool:
        if not self.isEmpty(): 
            self.queue[self.first] = -1 #清除原本first的舊值
            self.first = (self.first + 1) % self.size #更新起點
            self.cnt -= 1
            return True

        else:
            return False
        
    def Front(self) -> int:
        if not self.isEmpty(): 
            return self.queue[self.first]
        else:
            return -1

    def Rear(self) -> int:
        if not self.isEmpty(): 
            return self.queue[self.last]
        else:
            return -1

    def isEmpty(self) -> bool:
        if self.cnt == 0:
            return True
        else:
            return False
        
    def isFull(self) -> bool:
        if self.cnt == self.size:
            return True
        else:
            return False
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()