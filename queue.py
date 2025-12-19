class Queue:
    def __init__(self,size):
        self.list = []
        self.size = size
    def enqueue(self,item):
        if len(self.list)<self.size:
            self.list.append(item)
        else:
            print("too many items")
    def dequeue(self):
        if len(self.list)>0:
            self.list.pop(0)
        else:
            print("not enough items")
    def peek(self):
        print(self.list[0])
    def display(self):
        print(self.list)

queue1 = Queue(5)
queue1.enqueue(10)
queue1.enqueue(1)
queue1.enqueue(5)
queue1.enqueue(3)
queue1.enqueue(2)
queue1.dequeue()
queue1.display()
queue1.peek()
queue1.dequeue()
queue1.dequeue()
queue1.dequeue()
queue1.dequeue()
queue1.dequeue()
queue1.dequeue()
queue1.enqueue(10)
queue1.enqueue(1)
queue1.enqueue(5)
queue1.enqueue(3)
queue1.enqueue(2)
queue1.enqueue(2)