class Node: 

    def __init__(self, data):
        self.data = data 
        self.next = None


class SinglyLL:

    def __init__(self):
        self.head = None

    def delete_after(self, target):
        

        if self.head is None:
            return "List is Empty!!"

        
        if self.head.data == target:
            if self.head.next == None:
                print("Node donsn't exists!!")
                return
            else:
                self.head.next = self.head.next.next
                return

        
        current = self.head
        

        while (current.next != None):

            if current.data == target:
                current.next = current.next.next
                return

            current = current.next

        if (current.data == target):
            return "There is no next node after it!!"

        return "Node not found!!"

