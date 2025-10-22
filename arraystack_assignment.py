"""
Name: Milad Gheliji
Date: 10/19/2025
Summary: Implements an ArrayStack and exercises it by:
         - Pushing numbers 6..16
         - Printing length
         - Checking emptiness
         - Peeking at top
         - Popping last item
         - Pushing 45
         - Clearing all items
         - Checking emptiness again
"""

class ArrayStack:
    """A simple array-based stack (LIFO)."""
    def __init__(self):
        self.items = []
        self.size = 0

    # Core operations
    def push(self, item):
        """Push item onto the top of the stack."""
        if self.size == len(self.items):
            # grow underlying storage
            self.items.append(item)
        else:
            self.items[self.size] = item
        self.size += 1

    def pop(self):
        """Remove and return the top item. Raises IndexError if empty."""
        if self.isEmpty():
            raise IndexError("pop from empty stack")
        self.size -= 1
        top_item = self.items[self.size]
        # Optional: trim underlying list to keep representation clean
        self.items.pop()
        return top_item

    def peek(self):
        """Return the top item without removing it. Raises IndexError if empty."""
        if self.isEmpty():
            raise IndexError("peek from empty stack")
        return self.items[self.size - 1]

    def clear(self):
        """Remove all items from the stack."""
        self.items = []
        self.size = 0

    # Introspection
    def isEmpty(self):
        return self.size == 0

    def __len__(self):
        return self.size

    def __str__(self):
        # Display from bottom -> top like [bottom, ..., top]
        return "[" + ", ".join(str(self.items[i]) for i in range(self.size)) + "]"


# ---- Test per assignment ----
def exercise_stack():
    s = ArrayStack()

    # Add numbers from 6 to 16 inclusive
    for n in range(6, 17):
        s.push(n)
    print("After pushing 6..16:", s)

    # Print the length of the stack
    print("Length of stack:", len(s))

    # Check if the stack is empty
    print("Is stack empty?", s.isEmpty())

    # Show the item on the top of the stack
    print("Top item (peek):", s.peek())

    # Remove the last item in the stack
    popped = s.pop()
    print("Popped item:", popped)
    print("Stack after one pop:", s)

    # Add 45 to the stack
    s.push(45)
    print("After pushing 45:", s, "| Top now:", s.peek())

    # Remove all items in the stack
    while not s.isEmpty():
        s.pop()
    print("After clearing all items:", s)

    # Check if the stack is empty
    print("Is stack empty now?", s.isEmpty())

if __name__ == "__main__":
    exercise_stack()
