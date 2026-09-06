
class Node:

    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:

    def __init__(self):
        self.head = None

    def delete_all_occurrence(self, target):

        current = self.head
        pre_node = None
        deleted = False

        if current is None:
            return "List is empty"

        while current != None:

            # If current node contains target
            if current.data == target:

                deleted = True

                # If current is the head
                if current == self.head:
                    self.head = current.next
                    current = self.head

                # If current is not the head
                else:
                    pre_node.next = current.next
                    current = current.next

            else:
                pre_node = current
                current = current.next

        if deleted:
            return "All elements deleted successfully!"

        return "Element not found!"

