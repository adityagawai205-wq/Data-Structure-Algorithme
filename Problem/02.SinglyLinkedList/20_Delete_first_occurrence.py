class Node:

    def __init__(self, data):
        self.data = data 
        self.next = None


class SinglyLL:

    def __init__(self):
        self.head = None

    def delete_first(self, target):

        if self.head is None:
            return "List is Empty"
        

        if self.head.data == target:
            self.head = self.head.next
            print("Element detel succesfully")
            return

        prev = self.head
        current = self.head.next

        while current.next != None:

            if current.data == target:
                prev.next = current.next
                print("Element detele succefully!!")
                return

            prev = current
            current = current.next
            
        if current.data == target:
            prev.next = current.next
            return f"Element detel succefully!!"

        return "Element doesn't exsits!!"
