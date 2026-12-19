# Draws a line chart with normal letters, so no extra packages are needed.


def draw(values, target, width=64, height=16):
    top = max(max(values), target, 0)
    bottom = min(min(values), target, 0)
    span = (top - bottom) or 1

    def row(value):
        return round((top - value) / span * (height - 1))

    grid = [[" "] * width for _ in range(height)]
    grid[row(target)] = ["-"] * width
    for x in range(width):
        grid[row(values[x * (len(values) - 1) // (width - 1)])][x] = "*"
    labels = {row(target): target, 0: top, height - 1: bottom}
    return "\n".join(f"{labels[i]:8.2f} |" + "".join(line) if i in labels else " " * 9 + "|" + "".join(line)
                     for i, line in enumerate(grid))
