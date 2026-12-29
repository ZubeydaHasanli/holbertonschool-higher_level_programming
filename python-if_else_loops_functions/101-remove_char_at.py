#!/usr/bin/python3
def remove_char_at(str, n):
    yeni = ""
    for i in range(len(str)):
        if i == n:
            continue
        else:
            yeni += str[i]
    return yeni
