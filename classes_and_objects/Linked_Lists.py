class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def count_nodes(head):
    count = 0
    while head is not None:
        count += 1
        head = head.next
    return count


if __name__ == "__main__":
    head = Node(1)
    node2 = Node(2)
    node3 = Node(3)
    node4 = Node(4)

    head.next = node2
    node2.next = node3
    node3.next = node4
    node4.next = None
    head.prev = None
    node2.prev = head
    node3.prev = node2
    node4.prev = node3

    print(count_nodes(node2.prev)) 
    print(node2.prev.data)