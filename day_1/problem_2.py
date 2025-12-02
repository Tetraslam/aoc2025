def solve():
    dial_position = 50
    zeroes = 0
    with open("day_1/input.txt", "r") as file:
        for line in file:
            line = line.strip()
            if line[0] == "L":
                move_amount = int(line[1:])
                started_at_zero = dial_position == 0
                dial_position -= move_amount
                wraps = 0
                while dial_position < 1 and dial_position != 0:
                    dial_position = 100 + dial_position
                    wraps += 1
                if dial_position == 0:
                    if started_at_zero:
                        if wraps > 0:
                            zeroes += wraps - 1
                        zeroes += 1
                    else:
                        zeroes += wraps + 1
                else:
                    if started_at_zero:
                        if wraps > 0:
                            zeroes += wraps - 1
                    else:
                        zeroes += wraps
            elif line[0] == "R":
                dial_position += int(line[1:])
                while dial_position > 99 and dial_position != 100:
                    dial_position = dial_position - 100
                    zeroes += 1
                if dial_position == 100:
                    dial_position = 0
                    zeroes += 1
            else:
                break
    print(f"Dial position: {dial_position}")
    print(f"Zeroes: {zeroes}")
