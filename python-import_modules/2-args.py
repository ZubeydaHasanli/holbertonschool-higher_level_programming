#!/usr/bin/python3
import sys

argv = sys.argv
count = len(argv) - 1
if count == 1:
    print("{} argument:".format(count))
elif count == 0:
    print("{} arguments.".format(count))
else:
    print("{} arguments:".format(count))

if __name__ == "__main__":
    for i in range(1, len(argv)):
        print("{}: {}".format(i, argv[i]))
