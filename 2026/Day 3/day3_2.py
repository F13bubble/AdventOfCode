# thx @cracky22

def count_squares(filename):
    with open(filename, "r") as f:
        grid = [line.strip() for line in f if line.strip()]

    height = len(grid)
    width = len(grid)
    # print("h:", height, "w:", width)

    trees = {
        (x, y)
        for y in range(height)
        for x in range(width)
        if grid[y][x] == "#"
    }

    squares = set()
    limit = min(width, height)

    for x, y in trees:
        for dx in range(-limit + 1, limit):
            for dy in range(-limit + 1, limit):
                if dx == 0 and dy == 0:
                    continue

                corners = {
                    (x, y),
                    (x + dx, y + dy),
                    (x - dy, y + dx),
                    (x + dx - dy, y + dy + dx),
                }

                if all(corner in trees for corner in corners):
                    squares.add(tuple(sorted(corners)))

    print(squares)
    return len(squares)

if __name__ == "__main__":
    print("quadrate:", count_squares("day3_input.txt"))