'''price'''
import numpy as np
def line_totals(qty, price):
    '''price'''
    return qty * price
QTY = np.array(input().split(), dtype=float)
PRICE = np.array(input().split(), dtype=float)
result = line_totals(QTY, PRICE)
print(np.round(result, 2).tolist())
