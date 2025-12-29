# Q2

# def get_windows(sequence, window, step):
#     out_come = []
#     i = 0
#     while i + window <= len(sequence):
#         out_come.append(sequence[i:i + window])
#         i = i + step
#     return out_come
# print(get_windows("ACTTAGAGC", 6, 1))

# exam

# def analyse_text(name):
#     words = []
#     number = []
#     i = 0 
#     while i < len(name):
#         if name[i].isalpha():
#             words.append(name[i])
#         elif name[i].isdigit():
#             number.append(name[i])
#         i = i + 1 
#     return len(words) , len(number)

# print(analyse_text("ishimwe1233"))


# Q 3

# def contained_in(x1, y1, w1, h1, x2, y2, w2, h2):
#     if (x2 <= x1 and x1 + w1 <= w2 + x2 and y2 <= y1 and y2 + h2 >= y1 + h1):
#         return True
#     else:
#         return False
# print(contained_in( 5,4,2,6,4,3,4,3))

# exercies 2
# def prime_sub_string(string):
#     # Helper function to check if a number is prime
#     def is_prime(n):
#         if n < 2:
#             return False
#         for i in range(2, int(n ** 0.5) + 1):
#             if n % i == 0:
#                 return False
#         return True
    
#     # Get characters at prime indices (1-based indexing)
#     return [string[i-1] for i in range(1, len(string) + 1) if is_prime(i)]

# prime_sub_string("Hello World!")


# Q 2 

# def un_fold_dict(dictionary):
#     keys = list(dictionary.keys())
#     values = list(dictionary.values())
#     return (keys, values)
# Q3

def all_different(s, start=None, end=None):
    # If start is not provided, use 0
    if start is None:
        start = 0
    
    # If end is not provided, use len(s)-1
    if end is None:
        end = len(s) - 1
        
    # Get the subsequence we want to check
    subsequence = s[start:end + 1]
    
    # Convert to set to remove duplicates and compare lengths
    # If lengths are equal, all elements were different
    return len(set(subsequence)) == len(subsequence)


# exsersise 2

# Q 1

def find_occurrences(word, paragraph):
    """
    Find occurrences of a word in a paragraph, including one word before and after if they exist.
    Handles special characters and is case insensitive.
    
    Args:
        word (str): The word to search for
        paragraph (str): The text to search in
        
    Returns:
        list: List of strings containing the word with context (word before and/or after)
    """
    # Convert to lowercase for case-insensitive search
    word = word.lower()
    paragraph = paragraph.lower()
    
    # Replace special characters with spaces
    cleaned_paragraph = ''.join(char if char.isalnum() or char.isspace() else ' ' for char in paragraph)
    
    # Split into words and remove empty strings
    words = [w for w in cleaned_paragraph.split() if w]
    
    result = []
    
    # Find all occurrences
    for i in range(len(words)):
        if words[i] == word:
            # Initialize context with the target word
            context = [word]
            
            # Add word before if it exists
            if i > 0:
                context.insert(0, words[i-1])
                
            # Add word after if it exists
            if i < len(words) - 1:
                context.append(words[i+1])
                
            # Join the context words with spaces
            result.append(' '.join(context))
    
    return result

# Test cases
def main():
    # Basic test (8/10)
    print(find_occurrences("a", "a b c"))  # ['a b']
    print(find_occurrences("b", "a b c"))  # ['a b c']
    print(find_occurrences("c", "a b c"))  # ['b c']
    
    # Special characters test (10/10)
    print(find_occurrences("hello", "hi, hello: world"))  # ['hi hello world']
    print(find_occurrences("hi", "hello, hi: world"))  # ['hello hi world']
    
    # Case insensitive test (+1)
    print(find_occurrences("Hello", "hi, HELLO: world"))  # ['hi hello world']
    print(find_occurrences("WORLD", "Hello, world!"))  # ['hello world']
    
    # Multiple occurrences test
    print(find_occurrences("the", "the cat and the dog"))  # ['the cat', 'and the dog']



# 2

def move_piece(start_location, movement_instructions):
    """
    Calculate the final position of a piece on an endless chess board after a series of movements.
    The piece can move left, right, up, or down any number of steps.
    
    Args:
        start_location (tuple): Initial (x, y) coordinates as a tuple of integers
        movement_instructions (list): List of tuples containing (direction, steps)
                                    where direction is 'left', 'right', 'up', or 'down'
                                    and steps is an integer
    
    Returns:
        tuple: Final (x, y) coordinates after all movements
    """
    # Initialize current position with start location
    current_x, current_y = start_location
    
    # Dictionary to map directions to coordinate changes
    direction_map = {
        'right': (1, 0),   # Move right: increase x
        'left': (-1, 0),   # Move left: decrease x
        'up': (0, 1),      # Move up: increase y
        'down': (0, -1)    # Move down: decrease y
    }
    
    # Process each movement instruction
    for direction, steps in movement_instructions:
        # Get the coordinate changes for this direction
        dx, dy = direction_map[direction]
        
        # Update current position
        current_x += dx * steps
        current_y += dy * steps
    
    return (current_x, current_y)

# Test cases
def main():
    # Test case 1: Basic movements in all directions
    start1 = (0, 0)
    movements1 = [('right', 1), ('up', 5), ('left', 3), ('down', 1)]
    print(f"Test 1: Start at {start1}, movements {movements1}")
    print(f"Final position: {move_piece(start1, movements1)}")  # Expected: (-2, 4)
    
    # Test case 2: Starting from non-zero position
    start2 = (2, 3)
    movements2 = [('left', 4), ('down', 2)]
    print(f"\nTest 2: Start at {start2}, movements {movements2}")
    print(f"Final position: {move_piece(start2, movements2)}")  # Expected: (-2, 1)
    
    # Test case 3: Single direction multiple times
    start3 = (0, 0)
    movements3 = [('right', 3), ('right', 2), ('right', 1)]
    print(f"\nTest 3: Start at {start3}, movements {movements3}")
    print(f"Final position: {move_piece(start3, movements3)}")  # Expected: (6, 0)
    
    # Test case 4: No movement
    start4 = (5, 5)
    movements4 = []
    print(f"\nTest 4: Start at {start4}, movements {movements4}")
    print(f"Final position: {move_piece(start4, movements4)}")  # Expected: (5, 5)

if __name__ == "__main__":
    main()


# Q3

def check_brackets(given):
    """
    Check if brackets in a string are correctly nested.
    
    Args:
        given (str): String containing brackets to check
        
    Returns:
        bool: True if brackets are correctly nested, False otherwise
    """
    # Stack to keep track of opening brackets
    stack = []
    
    # Define matching bracket pairs
    brackets = {
        '(': ')',
        '[': ']',
        '{': '}'
    }
    
    for char in given:
        # If it's an opening bracket, push to stack
        if char in brackets:
            stack.append(char)
        
        # If it's a closing bracket
        elif char in brackets.values():
            # Check if stack is empty (no matching opening bracket)
            if not stack:
                return False
            
            # Get the last opening bracket
            last_opening = stack.pop()
            
            # Check if closing bracket matches the last opening bracket
            if char != brackets[last_opening]:
                return False
    
    # Check if all brackets were closed (stack should be empty)
    return len(stack) == 0

# Test cases
def main():
    # Basic test cases
    print(check_brackets("()"))           # True
    print(check_brackets("((()))"))       # True
    print(check_brackets("(()"))          # False
    print(check_brackets(")("))           # False
    
    # Mixed bracket types
    print(check_brackets("{[()]}"))       # True
    print(check_brackets("{[(])}"))       # False
    print(check_brackets("([{}])"))       # True
    
    # Empty string
    print(check_brackets(""))             # True
    
    # Single brackets
    print(check_brackets("("))            # False
    print(check_brackets(")"))            # False
    
    # Complex nested cases
    print(check_brackets("((()()))"))     # True
    print(check_brackets("((()())"))      # False
    print(check_brackets("{[()()]}"))     # True
    
    # Non-bracket characters (ignored)
    print(check_brackets("(a[b{c}d]e)"))  # True
    print(check_brackets("Hello()World")) # True

if __name__ == "__main__":
    main()


# Example 3

# Q 1
def generate_fibonacci(max_n):
    """
    Generate Fibonacci numbers up to max_n.
    
    Args:
        max_n (int): Upper limit for generating Fibonacci numbers
        
    Returns:
        list: List of Fibonacci numbers up to max_n
    """
    fib = [0, 1]  # Initialize with first two numbers
    while fib[-1] < max_n:
        fib.append(fib[-1] + fib[-2])
    return fib

def fib_sub_string(text):
    """
    Extract characters from a string at Fibonacci sequence positions.
    
    Args:
        text (str): Input string to process
        
    Returns:
        list: List of characters at Fibonacci positions
    """
    # Handle empty string
    if not text:
        return []
    
    # Generate Fibonacci numbers up to length of string
    fib_positions = generate_fibonacci(len(text))
    
    # Filter out Fibonacci numbers that exceed string length
    fib_positions = [pos for pos in fib_positions if pos < len(text)]
    
    # Extract characters at Fibonacci positions
    return [text[pos] for pos in fib_positions]

# Test cases
def main():
    # Test case 1: Basic example
    print(f"'Hello World' -> {fib_sub_string('Hello World')}")  # ['H', 'e', 'e', 'l', 'l', ' ', 'r']
    
    # Test case 2: Short string
    print(f"'Hi' -> {fib_sub_string('Hi')}")  # ['H', 'i']
    
    # Test case 3: Empty string
    print(f"'' -> {fib_sub_string('')}")  # []
    
    # Test case 4: Single character
    print(f"'A' -> {fib_sub_string('A')}")  # ['A']
    
    # Test case 5: Longer string
    print(f"'Fibonacci Test' -> {fib_sub_string('Fibonacci Test')}")  # ['F', 'i', 'i', 'o', 'a', 'c', 'i']
    
    # Test case 6: String with special characters
    print(f"'1@3$5^7&9' -> {fib_sub_string('1@3$5^7&9')}")  # ['1', '@', '@', '3', '5', '^', '&']
    
    # Test case 7: Numeric string
    print(f"'123456789' -> {fib_sub_string('123456789')}")  # ['1', '2', '2', '3', '4', '6', '9']

if __name__ == "__main__":
    main()


# 2 

def list_to_dict(keys, values):
    """
    Convert two lists into a dictionary where items from the first list are keys
    and items from the second list are corresponding values.
    
    Args:
        keys (list): List of items to be used as dictionary keys
        values (list): List of items to be used as dictionary values
        
    Returns:
        dict: Dictionary created from the two lists
    """
    # Use zip to pair elements and convert to dictionary
    return dict(zip(keys, values))

# Test cases
def main():
    # Test case 1: Basic example with strings and integers
    keys1 = ['Ten', 'Twenty', 'Thirty']
    values1 = [10, 20, 30]
    print(f"Test 1: {list_to_dict(keys1, values1)}")  # {'Ten': 10, 'Twenty': 20, 'Thirty': 30}
    
    # Test case 2: All strings
    keys2 = ['name', 'age', 'city']
    values2 = ['John', '25', 'New York']
    print(f"Test 2: {list_to_dict(keys2, values2)}")  # {'name': 'John', 'age': '25', 'city': 'New York'}
    
    # Test case 3: All numbers
    keys3 = [1, 2, 3]
    values3 = [100, 200, 300]
    print(f"Test 3: {list_to_dict(keys3, values3)}")  # {1: 100, 2: 200, 3: 300}
    
    # Test case 4: Empty lists
    keys4 = []
    values4 = []
    print(f"Test 4: {list_to_dict(keys4, values4)}")  # {}
    
    # Test case 5: Mixed data types
    keys5 = ['a', 2, 'three', 4.0]
    values5 = [1, 'two', 3.0, 'four']
    print(f"Test 5: {list_to_dict(keys5, values5)}")  # {'a': 1, 2: 'two', 'three': 3.0, 4.0: 'four'}

if __name__ == "__main__":
    main()


# Q 3

def all_the_same(s, start=None, end=None):
    """
    Check if all elements in sequence s from position start to end (inclusive) are the same.
    
    Args:
        s (sequence): Input sequence to check
        start (int, optional): Starting index (inclusive). Defaults to None (start of sequence)
        end (int, optional): Ending index (inclusive). Defaults to None (end of sequence)
        
    Returns:
        bool: True if all elements in the specified range are the same, False otherwise
    """
    # Handle empty sequence
    if not s:
        return True
        
    # Set default values if not provided
    if start is None:
        start = 0
    if end is None:
        end = len(s) - 1
        
    # Handle negative indices and out of range indices
    start = max(0, min(start, len(s) - 1))
    end = max(0, min(end, len(s) - 1))
    
    # If start is greater than end after adjustments, return True
    # (empty range is considered to have all elements the same)
    if start > end:
        return True
        
    # Get the first element in range as reference
    reference = s[start]
    
    # Check if all elements in range match the reference
    return all(s[i] == reference for i in range(start, end + 1))

# Test cases
def main():
    # Test case 1: Basic examples from prompt
    print(all_the_same((34, 34, 34)))                    # True
    print(all_the_same((34, 34, 44)))                    # False
    print(all_the_same((34, 34, 44), start=0, end=1))   # True
    print(all_the_same((34, 34, 44), start=0, end=2))   # False
    print(all_the_same((34, 34, 44), start=0, end=0))   # True
    print(all_the_same((34, 34, 44), start=-1, end=10)) # False
    print(all_the_same((34, 34, 34), start=-1, end=10)) # True
    
    # Additional test cases
    print("\nAdditional test cases:")
    # Empty sequence
    print(all_the_same(()))                              # True
    
    # Single element
    print(all_the_same((42,)))                          # True
    
    # Different data types
    print(all_the_same(('a', 'a', 'a')))                # True
    print(all_the_same(('a', 'a', 'b')))                # False
    
    # Zero-length range
    print(all_the_same((1, 2, 3), start=1, end=0))      # True
    
    # Overlapping indices
    print(all_the_same((1, 1, 2), start=-5, end=1))     # True
    
    # Lists instead of tuples
    print(all_the_same([1, 1, 1]))                      # True
    print(all_the_same([1, 1, 2]))                      # False

if __name__ == "__main__":
    main()
