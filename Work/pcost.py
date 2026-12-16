import sys
import csv

def portfolio_cost(filename):
    "takes filename containing portfolio detail in valid csv format to count cost"
    f = open(filename, 'r')
    rows = csv.reader(f)
    header = next(rows)
    cost = 0
    for rowno, row  in enumerate(rows, start=1):
        record = dict(zip(header,row))
        try:
            nshares = int(record['shares'])
            price = float(record['price'])
            cost += nshares * price
        except ValueError:
            print(f"Row {rowno}: Couldn't convert: {row}")
    
    return cost    

# pcost.py
#
# Exercise 1.27
