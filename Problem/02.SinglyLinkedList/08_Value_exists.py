class Node:

    def __init__(self, data):
        self.data = data 
        self.next = None


class SinglyLinkedList:

    def __init__(self):
        self.head = None

    def value_exists(self, value):
        
        current = self.head

        while current.next != None:

            if current.data == value:
                return f"yes {value} in List"

            current = current.next

        if current.data == value:
            return f"Yes {value} in list"

        return f"{value} not found in list"

        