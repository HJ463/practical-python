# mortgage.py

principal = 500000.0
rate = 0.05
payment = 2684.11
extra_payment_start_month = 61
extra_payment_end_month = 108
extra_payment = 1000
total_paid = 0.0
month = 0

while principal > 0:
    month += 1
    current_payment = payment
    if extra_payment_start_month <= month <= extra_payment_end_month:
      current_payment = payment + extra_payment
    
    principal = principal * (1 + rate / 12)

    if current_payment > principal:
        current_payment = principal

    principal = principal - current_payment
    total_paid = total_paid + current_payment
    
    print(month, round(total_paid,2), round(principal,2))

print('Total paid', round(total_paid,2), 'Month', month)
