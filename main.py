import argparse,csv
from collections import defaultdict
from datetime import date
from decimal import Decimal
from statistics import median


def recurring(rows):
    groups=defaultdict(list)
    for row in rows:
        amount=Decimal(row['amount'])
        if amount>0: groups[row['merchant'].strip().casefold()].append((date.fromisoformat(row['date']),amount))
    found=[]
    for merchant,items in groups.items():
        items.sort(); run=[]; best=[]
        for day,amount in items:
            if run and not (25<=(day-run[-1][0]).days<=35 and abs(amount-run[-1][1])<=run[-1][1]*Decimal('0.1')): run=[]
            run.append((day,amount))
            if len(run)>=len(best): best=run.copy()
        if len(best)>=3: found.append((merchant,median([a for _,a in best]),len(best)))
    return sorted(found,key=lambda x:x[1],reverse=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('csv',nargs='?',default='sample.csv'); args=parser.parse_args()
    with open(args.csv,encoding='utf-8-sig',newline='') as f: results=recurring(csv.DictReader(f))
    print('Possible monthly subscriptions')
    for name,amount,count in results: print(f'{name:20} Rs {amount:.2f} ({count} payments)')
    print(f'Estimated monthly total: Rs {sum(a for _,a,_ in results):.2f}')
