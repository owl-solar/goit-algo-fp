class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        """Adds a new node to the end of the list."""
        if not self.head:
            self.head = Node(data)
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = Node(data)

    def print_list(self):
        """Prints the linked list structure."""
        cur = self.head
        while cur:
            print(cur.data, end=" -> ")
            cur = cur.next
        print("None")

    def reverse(self):
        """Reverses the linked list by changing node pointers."""
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    def insertion_sort(self):
        """Sorts the linked list using the insertion sort algorithm."""
        sorted_head = None
        current = self.head
        while current:
            next_node = current.next
            sorted_head = self._sorted_insert(sorted_head, current)
            current = next_node
        self.head = sorted_head

    def _sorted_insert(self, head_ref, new_node):
        """Helper function to insert a node into a sorted list."""
        if not head_ref or head_ref.data >= new_node.data:
            new_node.next = head_ref
            return new_node
        current = head_ref
        while current.next and current.next.data < new_node.data:
            current = current.next
        new_node.next = current.next
        current.next = new_node
        return head_ref

def merge_sorted_lists(list1, list2):
    """Merges two sorted linked lists into one sorted list."""
    dummy = Node()
    tail = dummy
    curr1, curr2 = list1.head, list2.head
    
    while curr1 and curr2:
        if curr1.data <= curr2.data:
            tail.next, curr1 = curr1, curr1.next
        else:
            tail.next, curr2 = curr2, curr2.next
        tail = tail.next
        
    tail.next = curr1 or curr2
    res = LinkedList()
    res.head = dummy.next
    return res