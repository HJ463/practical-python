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


def total_gain_loss(portfolio,prices):

    valuation = 0
    cost = 0
    
    po = read_portfolio(portfolio)
    pr = read_prices(prices)
    
    for i in po: 
        cost += i['shares'] * i['price'] 
        valuation += i['shares'] * pr[i['name']]

    return round(valuation - cost,2)
 







# report.py
#
# Exercise 2.4
