class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class MyLinkedList(object):

    def __init__(self):
        self.head = None

    def get(self, index):
        count = 0
        curr = self.head
        while curr is not None:
            if count == index:
                return curr.val
            curr = curr.next
            count += 1
        return -1

    def addAtHead(self, val):
        self.addAtIndex(0, val)

    def addAtTail(self, val):
        if self.head is None:
            self.addAtHead(val)
            return
        curr = self.head
        count = 1
        while curr.next is not None:
            curr = curr.next
            count += 1
        self.addAtIndex(count, val)

    def addAtIndex(self, index, val):
        if index < 0:
            return
        newnode = Node(val)
        if index == 0:
            newnode.next = self.head
            self.head = newnode
            return

        prenode = None
        curr = self.head
        count = 0
        while count < index and curr is not None:
            prenode = curr
            curr = curr.next
            count += 1
        if count == index and prenode is not None:
            prenode.next = newnode
            newnode.next = curr

    def deleteAtIndex(self, index):
        if index < 0 or self.head is None:
            return
        if index == 0:
            self.head = self.head.next
            return

        curr = self.head
        count = 0
        while curr is not None and count < index - 1:
            curr = curr.next
            count += 1

        if curr is not None and curr.next is not None:
            curr.next = curr.next.next