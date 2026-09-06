class Node:

    def __init__(self, data):
        self.data = data 
        self.next = None

class SinglyLinkedList:

    def __init__(self):
        self.head = None

    def delete_value(self, target):

        current = self.head
        pre_node = current

        if current is None:
            return None

        if current.data == target:
            self.head = self.head.next
            return

        while current.next != None:

            if current.data == target:
                pre_node.next = current.next
                return


            current = current.next
            pre_node = pre_node.next

        if current.data == target:
            pre_node.next = None
            return

        return "Value doesn't exists"
