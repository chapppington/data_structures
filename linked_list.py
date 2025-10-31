class LinkedList:
    head = None
    length = 0

    class Node:
        element = None
        next_node = None

        def __init__(self, element, next_node=None):
            self.element = element
            self.next_node = next_node

    def append(self, element):
        if not self.head:
            self.head = self.Node(element)
            self.length += 1
            return element

        node = self.head

        while node.next_node:
            node = node.next_node

        node.next_node = self.Node(element)
        self.length += 1

    def insert(self, element, index):
        i = 0

        node = self.head
        prev_node = self.head

        while i < index:
            prev_node = node
            node = node.next_node
            i += 1

        prev_node.next_node = self.Node(element, next_node=node)
        self.length += 1
        return element

    def get(self, index):
        i = 0
        node = self.head

        while i < index:
            node = node.next_node
            i += 1

        return node.element
    
    def set(self, index, element):
        i = 0
        node = self.head

        while i < index:
            node = node.next_node
            i += 1

        node.element = element
        return element

    def remove(self, index):
        i = 0
        node = self.head
        prev_node = node

        while i < index:
            prev_node = node
            node = node.next_node
            i += 1

        prev_node.next_node = node.next_node
        self.length -= 1
        return node.element

    def out(self):
        node = self.head

        while node.next_node:
            print(node.element)
            node = node.next_node

        print(node.element)


ll = LinkedList()
ll.append(1)
ll.append(2)
ll.append(3)
ll.insert(99999, 1)
ll.insert(88888, 2)
ll.remove(2)
ll.set(2, 99999)
ll.set(3, 88888)
ll.out()

print("===========")
print(ll.get(3))
print(ll.length)
