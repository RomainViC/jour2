import sys


if __name__ == '__main__':
    # get the file name
    args = sys.argv[1:]

    #set up
    position = {"up": 0, "forward": 0, "down":0}
    n_line = 0

    # file management
    with open(args[0], "r") as file:
        line = file.readline().split()
        n_line += 1
        while line:
            if not line[1].isdigit():
                print(f"line {n_line}: invalid value in file")
                sys.exit()
            # sum each movement to their category in position dictionary
            position[line[0]] += int(line[1])
            line = file.readline().split()
    file.close()

    # compute positions
    x = position["forward"]
    depth = position["down"]-position["up"]

    # results
    print(x*depth)

