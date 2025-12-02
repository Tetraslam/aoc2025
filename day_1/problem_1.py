def solve():
    dial_position = 50
    zeroes = 0
    with open("day_1/input.txt", "r") as file:
        for line in file:
            line = line.strip()
            if line[0] == "L":
                dial_position -= int(line[1:])
                while dial_position < 1 and dial_position != 0:
                    dial_position = 100 + dial_position
                if dial_position == 0:
                    zeroes += 1
            elif line[0] == "R":
                dial_position += int(line[1:])
                while dial_position > 99:
                    dial_position = dial_position - 100
                if dial_position == 0:
                    zeroes += 1
            else:
                break
    print(f"Dial position: {dial_position}")
    print(f"Zeroes: {zeroes}")
