
def generate_squares(k):
    """Generate two distinct, non-symmetric Latin squares."""
    if k < 3:
        raise ValueError("k must be at least 3.")

    # First square: swap the first two column offsets.
    offsets = list(range(k))
    offsets[0], offsets[1] = offsets[1], offsets[0]

    square1 = [
        [(i + offsets[j]) % k + 1 for j in range(k)]
        for i in range(k)
    ]

    # Second square: use decreasing modular offsets.
    square2 = [
        [(i - j) % k + 1 for j in range(k)]
        for i in range(k)
    ]

    return square1, square2


def is_latin_square(square):
    """Check that each symbol appears once per row and column."""
    k = len(square)
    expected = set(range(1, k + 1))

    if any(set(row) != expected for row in square):
        return False

    for j in range(k):
        if {square[i][j] for i in range(k)} != expected:
            return False

    return True


def is_symmetric(square):
    """Check whether the square equals its transpose."""
    k = len(square)
    return all(
        square[i][j] == square[j][i]
        for i in range(k)
        for j in range(k)
    )


def print_square(square):
    for row in square:
        print(" ".join(f"{value:3}" for value in row))


def main(k):
    square1, square2 = generate_squares(k)

    assert is_latin_square(square1)
    assert is_latin_square(square2)
    assert not is_symmetric(square1)
    assert not is_symmetric(square2)
    assert square1 != square2

    print(f"Latin Square 1 (order {k}):")
    print_square(square1)

    print(f"\nLatin Square 2 (order {k}):")
    print_square(square2)


if __name__ == "__main__":
    try:
        k = int(input("Enter the order k (k >= 3): "))
        main(k)
    except ValueError as error:
        print(f"Error: {error}")
