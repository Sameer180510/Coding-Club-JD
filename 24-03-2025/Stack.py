# Stack Implementation with Operations: Push, Pop, Display, Min/Max Value

class Stack:
    def __init__(self, max_size=7):
        self.stack = []
        self.max_size = max_size
    
    def push(self, value):
        if len(self.stack) >= self.max_size:
            print("Stack Overflow! Cannot push more elements.")
        else:
            self.stack.append(value)
            print(f"Pushed {value}: {self.stack}")
    
    def pop(self):
        if not self.stack:
            print("Stack Underflow! No elements to pop.")
        else:
            popped_value = self.stack.pop()
            print(f"Popped {popped_value}: {self.stack}")
    
    def display(self):
        print(f"Current Stack: {self.stack}")
    
    def min_value(self):
        if self.stack:
            return min(self.stack)
        return None
    
    def max_value(self):
        if self.stack:
            return max(self.stack)
        return None

# Example usage
stack = Stack()

# Take user input for stack operations
while True:
    print("\nChoose an operation:")
    print("1. Push")
    print("2. Pop")
    print("3. Display")
    print("4. Min Value")
    print("5. Max Value")
    print("6. Exit")
    
    choice = input("Enter your choice (1/2/3/4/5/6): ")

    if choice == '1':
        value = int(input("Enter value to push: "))
        stack.push(value)
    
    elif choice == '2':
        stack.pop()
    
    elif choice == '3':
        stack.display()
    
    elif choice == '4':
        min_val = stack.min_value()
        if min_val is not None:
            print(f"Min Value: {min_val}")
        else:
            print("Stack is empty.")
    
    elif choice == '5':
        max_val = stack.max_value()
        if max_val is not None:
            print(f"Max Value: {max_val}")
        else:
            print("Stack is empty.")
    
    elif choice == '6':
        print("Exiting the program.")
        break
    
    else:
        print("Invalid choice! Please try again.")