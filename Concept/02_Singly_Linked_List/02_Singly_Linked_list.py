class Node:

    def __init__(self, info, next=None):
        self.data = info
        self.next = next


class SinglyLinkedList:

    def __init__(self, head=None):
        self.head = head

    def insert_at_end(self, value):

        temp = Node(value)

        if (self.head != None):

            t1 = self.head

            while (t1.next != None):
                t1 = t1.next

            t1.next = temp

        else:
            self.head = temp

    def insert_at_mid(self, value, x):

        temp = Node(value)

        t1 = self.head

        while (t1 != None):

            if (t1.data == x):

                temp.next = t1.next
                t1.next = temp
                break

            t1 = t1.next

    def insert_at_beg(self, value):

        temp = Node(value)

        temp.next = self.head
        self.head = temp

    def deleteLL(self, value):

        t1 = self.head
        prev = None

        while (t1 != None):

            if (t1.data == value):

                if (prev == None):
                    self.head = t1.next

                else:
                    prev.next = t1.next

                break

            prev = t1
            t1 = t1.next

    def printLL(self):

        t1 = self.head

        while (t1.next != None):
            print(t1.data)
            t1 = t1.next

        print(t1.data)


obj = SinglyLinkedList()

obj.insert_at_end(10)
obj.insert_at_end(20)
obj.insert_at_end(30)

obj.insert_at_beg(89)

obj.insert_at_mid(40, 20)

obj.deleteLL(40)

obj.printLL()