class Node:

    def __init__(self, data):
        self.data = data
        self.next = data

class SinglyLinkedList:

    def __init__(self):
        self.head = None

    def last_element(self):

        current = self.head

        while current.next != None:

            current = current.next

        return current.data
    