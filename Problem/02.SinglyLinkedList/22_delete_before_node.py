class Node:

    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLL:

    def __init__(self):
        self.head = None

    def delete_before(self, target):

        if self.head is None:
            return "List is Empty!!"

        # No node exists before head
        if self.head.data == target:
            return "There is no node before the first node!!"

        # Need at least 3 nodes to use before_prev → prev → current
        if self.head.next is None:
            return "Target not found!!"

        before_prev = self.head
        prev = self.head.next
        current = self.head.next.next

        while current is not None:

            if current.data == target:
                before_prev.next = current
                return "Element deleted successfully!!"

            before_prev = prev
            prev = current
            current = current.next

        return "Value doesn't exist!!"