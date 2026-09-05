class Node:

    def __init__(self, data):
        self.data = data 
        self.next = None


class SinglyLinkedList:

    def __init__(self):
        self.head = None
        self.size = 0

    def count_of_nodes(self):

        current = self.head

        if self.head is None:
            return f"There 0 nodes"

        while current != None:

            current = current.next
            self.size += 1

        


