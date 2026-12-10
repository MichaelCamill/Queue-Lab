from collections import deque
import time

def check_bracket_balance(a):
    stack = []
    matching_brackets = {')': '(', ']': '[', '}': '{'}

    for i in a:
        if i in "([{":
            stack.append(i) 
        elif i in ")]}":
            if not stack:  
                return False
            if stack.pop() != matching_brackets[i]:
                return False

    return len(stack) == 0  


def bracket_checker_menu():
    print("\n 1. Bracket Balance Checker")
    b = input("Enter an expression with brackets (e.g., {[a + b] * (c)}): ")
    if not b.strip():
        print("Empty input provided -> Considered Balanced (True).")
    elif check_bracket_balance(b):
        print("Result: BALANCED")
    else:
        print("Result: UNBALANCED")

def text_editor_menu():
    current_text = ""
    undo_stack = []
    redo_stack = []

    while True:
        print(f"\n 2. Text Editor | Current Text: {current_text}")
        print("1. Append Text")
        print("2. Undo")
        print("3. Redo")
        print("4. Back to Main Menu")
        choice = input("Choose an option (1-4): ")

        if choice == "1":
            new_text = input("Enter text to add: ")
            undo_stack.append(current_text)  
            redo_stack.clear()               
            current_text += new_text

        elif choice == "2":
            if not undo_stack:  
                print("Nothing to undo!")
            else:
                redo_stack.append(current_text)
                current_text = undo_stack.pop()
                print("Undo performed.")

        elif choice == "3":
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
    queue = deque()

    while True:
        print("\n 3. Office Printer Queue (FIFO)")
        print("1. Add Normal Print Job (Back of Queue)")
        print("2. Add URGENT Print Job (Front of Queue)")
        print("3. Print Next Job")
        print("4. View Waiting Jobs")
        print("5. Back to Main Menu")
        choice = input("Choose an option (1-5): ")

        if choice == "1":
            job = input("Enter document name: ")
            queue.append(job)  
            print(f"Added '{job}' to back of queue.")

        elif choice == "2":
            job = input("Enter URGENT document name: ")
            queue.appendleft(job)  
            print(f"Added '{job}' to FRONT of queue!")

        elif choice == "3":
            if not queue:  
                print("Printer queue is empty. Nothing to print.")
            else:
                print(f"Printing: {queue.popleft()}")  

        elif choice == "4":
            print("Current Queue (Front -> Back):", list(queue) if queue else "Empty")

        elif choice == "5":
            break
        else:
            print("Invalid choice.")


def run_performance_benchmark():
    print("\n 4. Performance Benchmark: list.pop(0) vs deque.popleft() ")
    sizes = [1000, 5000, 10000]

    print(f"{'Items':<10} | {'list.pop(0) (sec)':<20} | {'deque.popleft() (sec)':<22}")
    print("-" * 58)

    for n in sizes:
        test_list = list(range(n))
        start_time = time.perf_counter()
        while test_list:
            test_list.pop(0)
        list_time = time.perf_counter() - start_time

        test_deque = deque(range(n))
        start_time = time.perf_counter()
        while test_deque:
            test_deque.popleft()
        deque_time = time.perf_counter() - start_time

        print(f"{n:<10} | {list_time:<20.6f} | {deque_time:<22.6f}")

def main():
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
