# doodle.py

import sys

# Pattern 1: Cat
def make_cat():
    return [
        " /\\_/\\ ",
        "( o.o )",
        " > ^ < "
    ]

# Pattern 2: Dog
def make_dog():
    return [
        " /^ ^\\ ",
        "/ 0 0 \\ ",
        " V\\ Y /V",
        "  / - \\ ",
        " |    \\ ",
        " || (__V"
    ]

# Pattern 3: Tree
def make_tree():
    return [
        "   *   ",
        "  ***  ",
        " ***** ",
        "*******",
        "  ***  ",
        "  ***  "
    ]

# Pick which pattern to draw
def get_pattern(n):
    if n == 1:
        return make_cat()
    elif n == 2:
        return make_dog()
    elif n == 3:
        return make_tree()
    else:
        return None

# Draw rows x cols copies of the pattern
def draw(pattern, rows, cols):
    height = len(pattern)

    for _ in range(rows):
        for i in range(height):
            line = ""
            for _ in range(cols):
                line += pattern[i]
            print(line)

def main():
    # Need exactly 3 command-line args
    if len(sys.argv) != 4:
        print("Usage: python doodle.py <pattern:1-3> <rows:1-10> <cols:1-10>")
        return
        
    # Convert inputs
    try:
        p = int(sys.argv[1])
        r = int(sys.argv[2])
        c = int(sys.argv[3])
    except ValueError:
        print("Error: All parameters must be integers.")
        return

    # Validate pattern choice
    if p not in [1, 2, 3]:
        print("Error: Pattern must be 1, 2, or 3.")
        return

    # Validate rows/columns
    if r < 1 or r > 10 or c < 1 or c > 10:
        print("Error: Rows and columns must be between 1 and 10.")
        return

    pattern = get_pattern(p)

    if pattern is None:
        print("Error selecting pattern.")
        return

    draw(pattern, r, c)


# Standard "call main" block
if __name__ == "__main__":
    main()
