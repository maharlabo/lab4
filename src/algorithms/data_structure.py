class Stack():
    def __init__(self):
        self.arr = []
        self.length = 0

    def push(self, element):
        self.arr.append(element)
        self.length += 1

    def pop(self):
        self.length -= 1
        return self.arr.pop()

    def get_next(self):
        return self.arr[-1]

    def __len__(self):
        return self.length

    def __bool__(self):
        return self.length > 0
