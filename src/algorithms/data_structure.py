from algorithms.errors import EmptyDataStructure

class Stack():
    def __init__(self):
        self.arr = []
        self.length = 0

    def push(self, element):
        self.arr.append(element)
        self.length += 1

    def pop(self):
        if self.length == 0:
            raise EmptyDataStructure("Stack is empty")
        self.length -= 1
        return self.arr.pop()

    def get_next(self):
        if self.length == 0:
            raise EmptyDataStructure("Stack is empty")
        return self.arr[-1]

    def __len__(self):
        return self.length

    def __bool__(self):
        return self.length > 0
