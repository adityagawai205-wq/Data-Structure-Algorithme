# Node
class Node:

    def __init__(self, data):
        self.data = data
        self.next = None


# Singly Linked List
class SinglyLinkedList:

    def __init__(self):
        self.head = None

    # Add node at end
    def insert_at_end(self, data):

        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node

    # Display nodes
    def display(self):

        current = self.head

        while current is not None:
            print(current.data, end=" -> ")
            current = current.next

        print("None")

    # Sum of all nodes
    def sum_nodes(self):

        current = self.head
        total = 0

        while current is not None:
            total += current.data
            current = current.next

        return total


# Create linked list
linked_list = SinglyLinkedList()

linked_list.insert_at_end(10)
linked_list.insert_at_end(20)
linked_list.insert_at_end(30)
linked_list.insert_at_end(40)

linked_list.display()

print("Sum:", linked_list.sum_nodes())