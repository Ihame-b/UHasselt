# Question 1 Given two strings, paragraph and word, find the occurrences of word in paragraph.
# Write a function find occurrences(word, paragraph) that returns a list with all occurrences
# of the word together with one word before and after it (only if it exists). Examples can be seen
# in the main-function of the template.

# Examples / Tests
# paragraph = "Hello, this is a simple example. A test, a sample, a paragraph!"
# word = "a"

# >>> find_occurrences(word, paragraph)
# ['is a simple', 'test a sample', 'sample a paragraph']

# paragraph2 = "Python is great. I like python, do you like Python?"
# word2 = "python"

# >>> find_occurrences(word2, paragraph2)
# ['Python is great', 'like python do', 'like Python']

def find_occurrences(word, paragraph):
    # Remove punctuation manually (keep only letters, digits, and spaces)
    cleaned = ''
    for ch in paragraph:
        if ch.isalnum() or ch.isspace():
            cleaned += ch
        else:
            cleaned += ' '  # replace punctuation with space to separate words
    
    # Split paragraph into words
    words = cleaned.split()
    
    # Convert word to lower case for case-insensitive search
    word_lower = word.lower()
    
    results = []
    
    for i in range(len(words)):
        if words[i].lower() == word_lower:
            context = []
            if i > 0:
                context.append(words[i-1])
            context.append(words[i])
            if i < len(words) - 1:
                context.append(words[i+1])
            results.append(' '.join(context))
    
    return results


# Question 2 Consider a piece that has to be designed to move on an endless chess board. The
# only movement the piece is capable of is to the left, right, up or down. It can move any number
# of steps to any of these directions. For example:
# movements = [(’right’, 1), (’up’, 5),(’left’, 3), (’down’, 1)]
# So, assuming the piece starts at position (0, 0) in the grid, it will end up at position (-2, 4).
# Write a functionmove piece(start location, movement instructions) which takes in the
# instructions from the user and returns the final position of the piece on the board. You can assume
# the input will always be of the right format and the steps to be taken will always be an integer.
# Examples can be seen in the main-function of the template.

# start = (0, 0)
# movements1 = [('right', 1), ('up', 5), ('left', 3), ('down', 1)]
# >>> move_piece(start, movements1)
# (-2, 4)

# movements2 = [('up', 2), ('up', 3), ('right', 4)]
# >>> move_piece((0,0), movements2)
# (4, 5)

# movements3 = [('down', 1), ('left', 2), ('right', 3)]
# >>> move_piece((0,0), movements3)
# (1, -1)



def move_piece(start_location, movements):
    x, y = start_location
    
    for direction, steps in movements:
        if direction.lower() == 'right':
            x += steps
        elif direction.lower() == 'left':
            x -= steps
        elif direction.lower() == 'up':
            y += steps
        elif direction.lower() == 'down':
            y -= steps
        else:
            # If input is assumed correct, this case won't happen
            pass
    
    return (x, y)

# Question 3 Write a function check brackets(given) that takes a string with nested brackets
# as input and that checks whether they are correctly nested. The return value of the function
# should be a boolean. Examples can be seen in the main-function of the template.

# >>> check_brackets("()")
# True
# >>> check_brackets("([]{})")
# True
# >>> check_brackets("([)]")
# False
# >>> check_brackets("((()))")
# True
# >>> check_brackets("[{()}]")
# True
# >>> check_brackets("[{()]}")
# False
# >>> check_brackets("")
# True


def check_brackets(given):
    stack = []
    # Mapping of closing to opening brackets
    bracket_map = {')':'(', ']':'[', '}':'{'}
    
    for ch in given:
        if ch in '([{':
            stack.append(ch)
        elif ch in ')]}':
            if not stack or stack[-1] != bracket_map[ch]:
                return False
            stack.pop()
    
    # If stack is empty, all brackets were matched
    return len(stack) == 0
