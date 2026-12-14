with open('Data/portfolio.csv', 'rt') as f:
    next(f)
    total = 0
    for line in f:
        total = total + int(line.split(',')[1]) * float(line.split(',')[2])

print(total)


# pcost.py
#
# Exercise 1.27
