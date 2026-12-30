#!/usr/bin/python3
import sys

argv = sys.argv
cem = 0
if __name__ == '__main__':
    for i in range(1, len(argv)):
        cem = cem + int(argv[i])
    print(cem)
