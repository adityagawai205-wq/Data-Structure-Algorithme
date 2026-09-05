class Node:

    def __init__(self, data):
        self.data = data 
        self.next = None

class SinglyLinkedList:

    def __init__(self):
        self.head = None

    def find_index(self, value):
        current = self.head
        index_ = 0

        if current.data == value:
            return "0"
        
        if current.next is None:
            return "Value doesn't exists"

        

        while current.next != None:

            
            if current.data == value:
                return f"index of {value} is {index_}"
            
            
            current = current.next
            index_ += 1

        if current.data == value:
            return f"the index of {value} is {index_}"

        return "Index out of range"