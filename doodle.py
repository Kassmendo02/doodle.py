# doodle.py

import sys


# -------- ASCII PATTERNS -------- #

def pattern_cat():
    """Return a list of strings representing one ASCII cat."""
    return [
        r" /\_/\ ",
        r"( o.o )",
        r" > ^ < "
    ]


def pattern_dog():
    """Return a list of strings representing one ASCII dog."""
    return [
        r" /^ ^\ ",
        r"/ 0 0 \ ",
        r" V\ Y /V",
        r"  / - \ ",
        r" |    \ ",
        r" || (__V"
    ]


def pattern_tree():
    """Return a list of strings representing one ASCII tree."""
    return [
        r"   *   ",
        r"  ***  ",
        r" ***** ",
        r"*******",
        r"  ***  ",
        r"  ***  "
    ]


def get_pattern(choice: int):
    """Return the correct ASCII art pattern based on user choice."""
    if choice == 1:
        return pattern_cat()
    elif choice == 2:
        return pattern_dog()
    elif choice == 3:
        return pattern_tree()
    else:
        return None


# -------- TESSELLATION DRAWING -------- #

def draw_tessellation(pattern, rows: int, cols: int):
    """
    Draw the tessellation by repeating the pattern in a grid
    specified by rows and columns.
    """
    pattern_height = len(pattern)

    for _ in range(rows):
        for line_index in range(pattern_height):
            for _ in range(cols):
                print(pattern[line_index], end="")
            print()  # Move to next line


# -------- MAIN PROGRAM -------- #

def main():
    # Validate argument count
    if len(sys.argv) != 4:
        print("Usage: python doodle.py <pattern:1-3> <rows:1-10> <cols:1-10>")
        return

    # Attempt conversion
    try:
        pattern_choice = int(sys.argv[1])
        rows = int(sys.argv[2])
        cols = int(sys.argv[3])
    except ValueError:
        print("Error: All parameters must be valid integers.")
        return

    # Validate pattern
    if pattern_choice not in {1, 2, 3}:
        print("Error: Pattern type must be 1, 2, or 3.")
        return

    # Validate rows/cols
    if not (1 <= rows <= 10) or not (1 <= cols <= 10):
        print("Error: Rows and columns must be between 1 and 10.")
        return

    pattern = get_pattern(pattern_choice)

    # Should never happen because input was validated
    if pattern is None:
        print("Error retrieving pattern.")
        return

    # Draw tessellation
    draw_tessellation(pattern, rows, cols)


if __name__ == "__main__":
    main()
