class Node:
    def __init__(self, val, next = None):
        self.val = val
        self.next = next

class NodeTree:
    def __init__(self, val, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right

class LinkedList:
    def __init__(self, head = None):
        self.head = head

    def show_list(self):
        node = self.head
        while node:
            print(node.val)
            node = node.next

    def insert_begin(self, val):
        if not self.head:
            self.head = Node(val)
        else:
            node = Node(val, self.head)
            self.head = node

    def insert_end(self, val):
        if not self.head:
            self.head = Node(val)
        else:
            node = self.head
            while node.next:
                node = node.next
            node.next = Node(val)

    def inverte(self):
        prev = None
        current = self.head
        
        while current:
            next = current.next
            current.next = prev
            prev = current
            current = next
        
        self.head = prev

class Stack:
    def __init__(self, top = None):
        self.top = top
    
    def push(self, val):
        if not self.top:
            self.top = Node(val)
        else:
            node = Node(val, self.top)
            self.top = node

    def show_stack(self):
        node = self.top
        while node:
            print(node.val)
            node = node.next

    def pop(self):
        if self.top:
            self.top = self.top.next

class Queue:
    def __init__(self, first = None, last = None):
        self.first = first
        self.last = last

    def push(self, val):
        if not self.first:
            self.first = Node(val)
            self.last = self.first
        else:
            node = Node(val)
            self.last.next = node
            self.last = node

    def pop(self):
        if self.first:
            self.first = self.first.next

    def show_queue(self):
        node = self.first
        while node:
            print(node.val)
            node = node.next

class Tree:
    def __init__(self, head=None):
        self.head = head

    def insert(self, val):
        if not self.head:
            self.head = NodeTree(val)
        else:
            self.insert_mais(self.head, val)

    def insert_mais(self, node, val):
        if val < node.val:
            if node.left is None:
                node.left = NodeTree(val)
            else:
                self.insert_mais(node.left, val)
        elif val > node.val:
            if node.right is None:
                node.right = NodeTree(val)
            else:
                self.insert_mais(node.right, val)

    def pre_ordem(self, node):
        # Red
        if node:
            print(node.val)
            self.pre_ordem(node.left)
            self.pre_ordem(node.right)

    def em_ordem(self, node):
        # eRd
        if node:
            self.em_ordem(node.left)
            print(node.val)
            self.em_ordem(node.right)

    def pos_ordem(self, node):
        # edR
        if node:
            self.pos_ordem(node.left)
            self.pos_ordem(node.right)
            print(node.val)


lista = LinkedList()
lista.insert_end(3)
lista.insert_end(2)
lista.insert_begin(1)
lista.inverte()
lista.show_list()
