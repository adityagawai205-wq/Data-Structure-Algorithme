class Node:

    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:

    def __init__(self):
        self.head = None

    def minmum_element(self):

        current = self.head

        if current is None:
            return None

        current_min = current.data

        while current.next != None:

            if current.data < current_min:
                current_min = current.data

            current = current.next

        if current.data < current_min:
            current_min = current.data

        return current_min