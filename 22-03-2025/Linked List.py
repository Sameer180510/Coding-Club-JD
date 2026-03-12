'''
write a simple python program to create a linked list for data 5, 2,10 and 7,
now take input and a) insert at begining , b) In the middle c) At the end
'''

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

    def insert_in_middle(self, data, position):
        new_node = Node(data)
        current = self.head
        count = 0
        while current and count < position - 1:
            count += 1
            current = current.next
        if current:
            new_node.next = current.next
            current.next = new_node
        else:
            print("Position out of bounds.")

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

# Create linked list and add data
linked_list = LinkedList()
linked_list.append(5)
linked_list.append(2)
linked_list.append(10)
linked_list.append(7)

# Print the initial list
print("Initial Linked List:")
linked_list.print_list()

# Take user input to perform insertion
while True:
    print("\nChoose an operation:")
    print("1. Insert at the beginning")
    print("2. Insert in the middle")
    print("3. Insert at the end")
    print("4. Display the linked list")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter data to insert at the beginning: "))
        linked_list.insert_at_beginning(data)
        linked_list.print_list()

    elif choice == 2:
        data = int(input("Enter data to insert in the middle: "))
        position = int(input("Enter the position to insert the data (starting from 1): "))
        linked_list.insert_in_middle(data, position)
        linked_list.print_list()

    elif choice == 3:
        data = int(input("Enter data to insert at the end: "))
        linked_list.insert_at_end(data)
        linked_list.print_list()

    elif choice == 4:
        print("\nCurrent Linked List:")
        linked_list.print_list()

    elif choice == 5:
        print("Exiting...")
        break

    else:
        print("Invalid choice, please try again.")