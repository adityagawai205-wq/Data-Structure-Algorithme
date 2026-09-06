class Node:

    def __init__(self, data):
        self.data = data 
        self.next = None


class SinglyLinkedList:

    def __init__(self):
        self.head = None

    def even_node(self):
        current = self.head

        if current is None:
            return 0

        while current.next != None:
            try:
                if int(current.data) % 2 == 0:
                    print(current.data)
            except ValueError:
                print("Please Insert a valid value")
                return

            current = current.next

        if int(current.data) % 2 == 0:
            print(current.data)

        return None
    
