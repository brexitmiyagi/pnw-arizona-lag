import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
def inputs():
    d = {}
    for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'inputs.csv'))):
        d[r['item']] = float(r['value'])
    return d
