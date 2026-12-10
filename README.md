# Python-Assignment (Queue-Lab)
"""
QueueLab: Stack & Queue Simulator
---------------------------------
A menu-driven Python application demonstrating three linear data structures:
1. Single Stack (LIFO) for checking balanced brackets.
2. Two Stacks (LIFO) for simulating Text Editor Undo/Redo history.
3. Double-Ended Queue (FIFO) using collections.deque for an office printer queue
   with urgent job prioritization, plus a performance benchmark against Python lists.
"""

from collections import deque
import time


def check_bracket_balance(a):
    """
    Checks whether all brackets (), [], and {} in a string are properly balanced.

    Args:
        a (str): The input expression containing brackets and other characters.

    Returns:
        bool: True if all brackets are balanced and properly nested, False otherwise.
    """
    stack = []  # Stack (LIFO) to store opening brackets
    matching_brackets = {')': '(', ']': '[', '}': '{'}

    for i in a:
        if i in "([{":
            # Push opening brackets onto the top of the stack
            stack.append(i)
        elif i in ")]}":
            # Edge case: closing bracket appears when stack is empty
            if not stack:
                return False
            # Pop the most recent opening bracket and check if it matches
            if stack.pop() != matching_brackets[i]:
                return False

    # Balanced only if no unclosed opening brackets remain on the stack
    return len(stack) == 0


def bracket_checker_menu():
    """Runs the interactive CLI menu for the Bracket Balance Checker simulator."""
    print("\n--- 1. Bracket Balance Checker ---")
    b = input("Enter an expression with brackets (e.g., {[a + b] * (c)}): ")

    # Handle empty or whitespace-only input gracefully
    if not b.strip():
        print("Empty input provided -> Considered Balanced (True).")
    elif check_bracket_balance(b):
        print("Result: BALANCED")
    else:
        print("Result: UNBALANCED")


def text_editor_menu():
    """
    Runs the interactive CLI menu for the Text Editor Undo/Redo simulator.
    Uses two stacks (undo_stack and redo_stack) to manage state transitions.
    """
    current_text = ""
    undo_stack = []  # Stores previous text states for Undo
    redo_stack = []  # Stores undone text states for Redo

    while True:
        print(f"\n--- 2. Text Editor | Current Text: '{current_text}' ---")
        print("1. Append Text")
        print("2. Undo")
        print("3. Redo")
        print("4. Back to Main Menu")
        choice = input("Choose an option (1-4): ")

        if choice == "1":
            new_text = input("Enter text to add: ")
            undo_stack.append(current_text)  # Save current state before editing
            redo_stack.clear()               # Clear redo history on new edit
            current_text += new_text

        elif choice == "2":
            # Guard against popping from an empty undo stack
            if not undo_stack:
                print("Nothing to undo!")
            else:
                redo_stack.append(current_text)
                current_text = undo_stack.pop()
                print("Undo performed.")

        elif choice == "3":
            # Guard against popping from an empty redo stack
            if not redo_stack:
                print("Nothing to redo!")
            else:
                undo_stack.append(current_text)
                current_text = redo_stack.pop()
                print("Redo performed.")

        elif choice == "4":
            break
        else:
            print("Invalid choice.")


def printer_queue_menu():
    """
    Runs the interactive CLI menu for the Office Printer Queue simulator.
    Uses collections.deque for O(1) FIFO operations and urgent front-insertions.
    """
    queue = deque()  # Left = Front of line (next to print), Right = Back of line

    while True:
        print("\n--- 3. Office Printer Queue (FIFO) ---")
        print("1. Add Normal Print Job (Back of Queue)")
        print("2. Add URGENT Print Job (Front of Queue)")
        print("3. Print Next Job")
        print("4. View Waiting Jobs")
        print("5. Back to Main Menu")
        choice = input("Choose an option (1-5): ")

        if choice == "1":
            job = input("Enter document name: ")
            queue.append(job)  # Standard FIFO: enqueue at the back
            print(f"Added '{job}' to back of queue.")

        elif choice == "2":
            job = input("Enter URGENT document name: ")
            queue.appendleft(job)  # Priority override: insert directly at the front
            print(f"Added '{job}' to FRONT of queue!")

        elif choice == "3":
            # Guard against dequeuing from an empty printer queue
            if not queue:
                print("Printer queue is empty. Nothing to print.")
            else:
                print(f"Printing: {queue.popleft()}")  # FIFO: dequeue from the front

        elif choice == "4":
            print("Current Queue (Front -> Back):", list(queue) if queue else "Empty")

        elif choice == "5":
            break
        else:
            print("Invalid choice.")


def run_performance_benchmark():
    """
    Benchmarks FIFO front-removal speed between Python's list.pop(0) [O(n)]
    and collections.deque.popleft() [O(1)] across multiple input sizes.
    """
    print("\n--- 4. Performance Benchmark: list.pop(0) vs deque.popleft() ---")
    sizes = [1000, 5000, 10000]

    # Print formatted table header
    print(f"{'Items':<10} | {'list.pop(0) (sec)':<20} | {'deque.popleft() (sec)':<22}")
    print("-" * 58)

    for n in sizes:
        # Measure list.pop(0) time (requires shifting remaining elements left)
        test_list = list(range(n))
        start_time = time.perf_counter()
        while test_list:
            test_list.pop(0)
        list_time = time.perf_counter() - start_time

        # Measure deque.popleft() time (constant-time pointer update)
        test_deque = deque(range(n))
        start_time = time.perf_counter()
        while test_deque:
            test_deque.popleft()
        deque_time = time.perf_counter() - start_time

        print(f"{n:<10} | {list_time:<20.6f} | {deque_time:<22.6f}")


def main():
    """Main control loop displaying the QueueLab module menu."""
    while True:
        print("\n==========================================")
        print("   QueueLab: Stack & Queue Simulator")
        print("==========================================")
        print("1. Bracket Balance Checker (Stack)")
        print("2. Text Editor Undo/Redo (Two Stacks)")
        print("3. Office Printer Queue (FIFO Deque)")
        print("4. Performance Benchmark (list vs deque)")
        print("5. Exit")

        choice = input("Select a module (1-5): ")

        if choice == "1":
            bracket_checker_menu()
        elif choice == "2":
            text_editor_menu()
        elif choice == "3":
            printer_queue_menu()
        elif choice == "4":
            run_performance_benchmark()
        elif choice == "5":
            print("Exiting QueueLab. Goodbye!")
            break
        else:
            print("Invalid option. Please enter 1-5.")


if __name__ == "__main__":
    main()
