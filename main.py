import argparse,csv
from pathlib import Path
from datetime import date
from decimal import Decimal,InvalidOperation

FIELDS=['date','product','store','price']


def add(path,product,store,price,day=None):
    price=Decimal(str(price))
    if not price.is_finite() or price<=0: raise ValueError('Price must be positive')
    day=day or date.today().isoformat(); date.fromisoformat(day)
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True); fresh=not path.exists()
    with path.open('a',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=FIELDS)
        if fresh: w.writeheader()
        w.writerow(dict(date=day,product=product,store=store,price=str(price)))


def history(path,product):
    if not Path(path).exists(): return []
    with open(path,encoding='utf-8-sig') as f:
        rows=[dict(r,price=Decimal(r['price'])) for r in csv.DictReader(f) if r['product'].casefold()==product.casefold()]
    return sorted(rows,key=lambda r:r['date'])


def stats(rows):
    if not rows: return None
    return min(rows,key=lambda r:r['price']), max(rows,key=lambda r:r['price']), rows[-1]


if __name__=='__main__':
    p=argparse.ArgumentParser(); s=p.add_subparsers(dest='action',required=True)
    a=s.add_parser('add'); a.add_argument('product'); a.add_argument('store'); a.add_argument('price'); a.add_argument('--date'); a.add_argument('--file',default='local/prices.csv')
    r=s.add_parser('report'); r.add_argument('product'); r.add_argument('--file',default='local/prices.csv'); args=p.parse_args()
    try:
        if args.action=='add': add(args.file,args.product,args.store,args.price,args.date)
        else:
            rows=history(args.file,args.product); result=stats(rows)
            if result is None: print('No price records yet')
            else:
                low,high,last=result
                for row in rows: print(row['date'],row['store'],f"Rs {row['price']:.2f}", '#' * max(1,int(30*row['price']/high['price'])))
                print('Lowest recorded:',low['price'],low['store']); print('Latest record:',last['price'],last['date'])
    except (ValueError,InvalidOperation) as e: p.error(str(e))
