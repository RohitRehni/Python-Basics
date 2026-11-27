"""
Topic: singly_linked_list | Concept: linked-lists | Stage: 04-dsa
Run:   python3 04-dsa/linked-lists/singly_linked_list.py

Explore:
* Each node holds a value and a pointer to the next node
* push_front O(1); append O(1) with a tail pointer; index access O(n)
* Delete needs the previous node
* Classic interview tasks: reverse in place, find the middle, detect a cycle
"""


class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class SinglyLinkedList:
    def __init__(self, values=()):
        self.head = None
        self.tail = None
        self.size = 0
        for v in values:
            self.append(v)

    def push_front(self, value):
        self.head = Node(value, self.head)
        if self.tail is None:
            self.tail = self.head
        self.size += 1

    def append(self, value):
        node = Node(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def remove(self, value):
        prev, cur = None, self.head
        while cur is not None:
            if cur.value == value:
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next
                if cur is self.tail:
                    self.tail = prev
                self.size -= 1
                return True
            prev, cur = cur, cur.next
        return False

    def reverse(self):
        prev, cur = None, self.head
        self.tail = self.head
        while cur is not None:
            cur.next, prev, cur = prev, cur, cur.next
        self.head = prev

    def middle(self):
        slow = fast = self.head
        while fast is not None and fast.next is not None:
            slow, fast = slow.next, fast.next.next
        return slow.value if slow else None

    def __iter__(self):
        cur = self.head
        while cur is not None:
            yield cur.value
            cur = cur.next

    def __len__(self):
        return self.size

    def __repr__(self):
        return " -> ".join(map(str, self)) + " -> None"


def has_cycle(head):
    """Floyd's tortoise and hare: O(n) time, O(1) space."""
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            return True
    return False


def main() -> None:
    print("Topic: singly linked list")
    lst = SinglyLinkedList([1, 2, 3])
    lst.push_front(0)
    lst.append(4)
    print(f"list:    {lst} (len {len(lst)})")
    assert list(lst) == [0, 1, 2, 3, 4]
    print(f"middle:  {lst.middle()}")
    assert lst.middle() == 2

    lst.remove(0)
    lst.remove(4)
    print(f"removed 0 and 4: {lst}")
    assert list(lst) == [1, 2, 3] and lst.tail.value == 3

    lst.reverse()
    print(f"reversed: {lst}")
    assert list(lst) == [3, 2, 1]

    print(f"has_cycle: {has_cycle(lst.head)}")
    lst.tail.next = lst.head  # make a cycle on purpose
    print(f"has_cycle after linking tail -> head: {has_cycle(lst.head)}")
    assert has_cycle(lst.head)
    print("all checks passed")


if __name__ == "__main__":
    main()
