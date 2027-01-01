#!/usr/bin/python3
def no_c(my_string):
    yeni = ""
    for i in my_string:
        if i != "c" and i != "C":
            yeni = yeni + i
    return yeni
