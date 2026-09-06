class Node:

    def __init__(self, data):
        self.data = data 
        self.next = None

class SinglylinkedList:

    def __init__(self):
        self.head = None

    def max_element(self):

        current = self.head
        

        if current is None:
            return None

        current_max = current.data

        while current.next != None:

            if current.data > current_max:
                current_max = current.data

            current = current.next

        if current.data > current_max:
            current_max = current.data

        return current_max

        