def read_matrix(filename):
    with open(filename, "r") as file:
        return [list(line.strip()) for line in file if line.strip()]


def count_squares(matrix):
    if not matrix:
        return 0

    rows = len(matrix)
    cols = len(matrix[0])
    count = 0

    for i in range(rows):
        for j in range(cols):

            # Check top-left corner
            if matrix[i][j] != '#':
                continue

            # Find top-right corner in the same row
            for k in range(j + 1, cols):

                distance = k - j
                bottom_row = i + distance

                # Check matrix boundary
                if bottom_row >= rows:
                    break

                if matrix[i][k] != '#':
                    continue

                # Check bottom-left and bottom-right corners
                if (matrix[bottom_row][j] == '#' and
                        matrix[bottom_row][k] == '#'):
                    count += 1

    return count


# day 3 part 2
def count_squares_even_diagonally(matrix):
    points = [
        (r, c)
        for r, row in enumerate(matrix)
        for c, ch in enumerate(row)
        if ch == '#'
    ]

    point_set = set(points)
    count = 0

    for i, (r1, c1) in enumerate(points):
        for j in range(i + 1, len(points)):
            r2, c2 = points[j]

            # Twice the midpoint coordinates
            sr = r1 + r2
            sc = c1 + c2

            # Diagonal displacement
            dr = r2 - r1
            dc = c2 - c1

            # Calculate remaining corners
            # Skip fractional coordinates
            if (sr + dc) % 2 or (sc - dr) % 2:
                continue

            p3 = ((sr + dc) // 2, (sc - dr) // 2)
            p4 = ((sr - dc) // 2, (sc + dr) // 2)

            if p3 in point_set and p4 in point_set:
                count += 1

    # Every square has exactly two diagonals
    return count // 2

matrix = read_matrix("input.txt")
print("Total squares:", count_squares(matrix))

matrix = read_matrix("input.txt")
print("Total squares even diagonally:", count_squares_even_diagonally(matrix))
