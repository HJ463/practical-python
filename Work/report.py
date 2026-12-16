import csv

def read_portfolio(filename):
    with open(filename, 'rt') as f:
        rows = csv.reader(f)
        header = next(rows)
        portfolio = []
        for row in rows:
            try:
                holding = {'name':row[0], 'shares':int(row[1]) , 'price':float(row[2]) }
                portfolio.append(holding)
            except ValueError:
                print("Couldn't parse:",(row[0],row[1],row[2]) )        


    return portfolio



def read_prices(filename):
    with open(filename, 'rt') as f:
        rows = csv.reader(f)
        prices = {}
        for row in rows:
            try:
                prices[row[0]] = float(row[1])
            except IndexError:
                pass
    return prices



# report.py
#
# Exercise 2.4
