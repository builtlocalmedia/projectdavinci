"""Reconcile the six fictional hours in the PDV power desk case. Python 3.10+."""
from pathlib import Path
import csv
from decimal import Decimal as D

def settle(r):
    q, load = r["scheduled_mwh"], r["metered_mwh"]
    error = load - q
    scheduled = q * r["da_node"]
    balancing = error * r["rt_node"]
    cost = scheduled + balancing
    perfect = load * r["da_node"]
    hub = q * r["da_hub"] + error * r["rt_hub"]
    return dict(load=load, error=error, absolute=abs(error), scheduled=scheduled,
                balancing=balancing, cost=cost, perfect=perfect, hub=hub,
                location=cost-hub, timing=cost-perfect,
                congestion=q*(r["da_node"]-r["da_hub"]),
                residual=error*(r["rt_node"]-r["rt_hub"]))

def read_data():
    with Path(__file__).with_name('hourly.csv').open(encoding='utf8',newline='') as f:
        return [{k:D(v) for k,v in row.items()} for row in csv.DictReader(f)]

if __name__ == '__main__':
    rows=read_data()
    assert [r['hour_ending'] for r in rows] == list(range(15,21))
    results = [settle(r) for r in rows]
    for r, out in zip(rows,results):
        assert out['timing']==out['error']*(r['rt_node']-r['da_node'])
        assert out['location']==out['congestion']+out['residual']
        print('HE',r['hour_ending'], 'cost',out['cost'],'timing',out['timing'],'location',out['location'])
    total={k:sum(x[k] for x in results) for k in results[0]}
    for k,v in total.items():
        print(k,v)
    print('average price', round(total['cost']/total['load'],2))
    print('MAE',round(total['absolute']/len(rows),2))
    # A flat 100 MW schedule has the same total energy as the original schedule.
    flat = sum(settle(dict(r, scheduled_mwh=D('100')))['cost'] for r in rows)
    perfect_hub = sum(r['metered_mwh'] * r['da_hub'] for r in rows)
    combined = total['cost'] - perfect_hub
    interaction = total['location'] + total['timing'] - combined
    print('flat schedule', flat, 'perfect hub', perfect_hub)
    print('combined effect', combined, 'overlap', interaction)
