import sys
import csv

def portfolio_cost(filename):
    "takes filename containing portfolio detail in valid csv format to count cost"
    f = open(filename, 'r')
    rows = csv.reader(f)
    header = next(rows)
    cost = 0
    for rowno, row  in enumerate(rows, start=1):
        try:
            nshares = int(row[1])
            price = float(row[2])
            cost += nshares + price
        except ValueError:
            print(f"Row {rowno}: Couldn't convert: {row}")
    
    return cost    

if len(sys.argv) == 2:
    filename = sys.argv[1]
else:
    filename = 'Data/portfolio.csv'

cost = portfolio_cost(filename)
print('Total cost:', cost)
# pcost.py
#
# Exercise 1.27
