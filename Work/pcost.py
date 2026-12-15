import sys

def portfolio_cost(filename):
    "takes filename containing portfolio detail in valid csv format to count cost"
    f = open(filename, 'r')
    next(f)
    cost = 0
    for line in f:
        fields = line.split(',')
        try:
            nshares = int(fields[1])
            price = float(fields[2])
            cost += nshares * price
        except ValueError:
            print("Couldn't parse:", line.strip())
    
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
