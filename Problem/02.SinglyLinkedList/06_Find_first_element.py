class Node:

    def __init__(self, data):
        self.data = data 
        self.next = None

class SinglyLinkedList:

    def __init__(self):
        self.head = None

    def first_element(self):

        current = self.head

        if self.head is None:
            return "None"

        return current.data