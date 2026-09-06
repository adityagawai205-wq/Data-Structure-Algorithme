class Node:

    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:

    def __init__(self):
        self.head = None

    def delete_index_value(self, target):
        current = self.head
        pre_node = current

        if current is None:
            return None
        
        if target == 0:
            self.head = self.head.next
            return

        i = 0
        while current.next != None:

            if i == target:
                pre_node.next = current.next
                return

            current = current.next
            pre_node = pre_node.next
            i += 1

        if target == i:
            pre_node.next  = None
            return

        return "index out of range"