<<<<<<< HEAD

=======
import Numpy
>>>>>>> d0613ed3acccb0262cf6c33dc6393f58318a52c8


class Node:

  def __init__(self, data):
    self.data = data
    self.next = None

    

class SinglyLinkedList:

  def __init__(self):
    self.head = None
    self.size = 0 #to count the length of list

  def is_empty(self):
    return self.head is None

  def __len__(self):
    return self.size

  #Basic CRUD opration

  #Insert 

  def insert_at_head(self, data):
    new_node = Node(data)
    new_node.next = self.head
    self.head = new_node
    self.size += 1
    print("Value Insert succefully!!")

  def inset_at_position(self, data, position):
    if position == 0:
      return self.insert_at_head(data)

    new_node = Node(data)
    current = self.head

    for _ in range(position - 1):
      if current  is None:
        raise IndexError("Position out of bounds")

      current = current.next

    new_node.next = current.next
    current.next = new_node
    self.size += 1

  def insert_at_tail(self, data):
    new_node = Node(data)

    if self.head is None:
      self.head = new_node
    else:
      current = self.head

      while current.next:
        current = current.next

      current.next = new_node
      print("Value insert succefully")

    self.size += 1

  #reading (Traverse / search)

  def search(self, target):
    current = self.head
    index = 0

    while current:
      if current.data == target:
        return index

      current = current.next
      index += 1

  def get(self, index):
    current = self.head

    for _ in range(index):
      if current is None:
         raise IndexError("Index out range")

      current = current.next

    if current is None:
      raise IndexError("Index out range")

    return current.data

  def diplayLL(self):
    elements = []
    current = self.head

    while current:
      elements.append(str(current.data))
      current = current.next
    return " -> ".join(elements) if elements else "Empty list"

obj = SinglyLinkedList()


obj.insert_at_tail(40)
obj.insert_at_tail(50)
obj.insert_at_tail(60)

obj.insert_at_head(30)

obj.diplayLL()

print(obj.search(50))
print(obj.get(3))
print(obj.diplayLL())