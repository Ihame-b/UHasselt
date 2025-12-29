def encode(minefield):
    """
    Convert a minefield string into its adjacency encoding.
    X represents a mine, space represents no mine.
    Returns a string of digits representing number of adjacent mines.
    """
    if not minefield:  # Handle empty string case
        return ''
        
    if len(minefield) == 1:  # Handle single character case
        return '0'
        
    result = ''
    # For each position in the minefield
    for i in range(len(minefield)):
        adjacent_mines = 0
        # Check left neighbor if not at start
        if i > 0 and minefield[i-1] == 'X':
            adjacent_mines += 1
        # Check right neighbor if not at end
        if i < len(minefield)-1 and minefield[i+1] == 'X':
            adjacent_mines += 1
        result += str(adjacent_mines)
    
    return result

def decode(encoding):
    """
    Convert an adjacency encoding back to possible minefield configurations.
    Returns a list of valid minefields that match the encoding.
    """
    if not encoding:  # Handle empty string case
        return ['']
    
    if len(encoding) == 1:  # Handle single character case
        if encoding == '0':
            return [' ', 'X']  # Both empty space and mine are valid for '0'
        return []  # No valid configuration for other single digits
    
    def is_valid(minefield):
        """Check if a minefield matches the given encoding"""
        return encode(minefield) == encoding
    
    def generate_minefields(current="", pos=0):
        """Recursively generate all possible minefields"""
        if pos == len(encoding):
            if is_valid(current):
                solutions.append(current)
            return
            
        # Try both possibilities: mine (X) and no mine (space)
        generate_minefields(current + "X", pos + 1)
        generate_minefields(current + " ", pos + 1)
    
    solutions = []
    generate_minefields()
    
    # Return sorted list of unique solutions
    return sorted(set(solutions))