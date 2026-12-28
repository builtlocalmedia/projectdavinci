"""Run with Python 3.10+ using the included data or an original Census file."""
import csv
import math
from pathlib import Path
import sys

path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('georgia.csv')
expected = {'Monroe County': 821, 'Bibb County': 380, 'Henry County': 4381,
            'Lamar County': 270, 'Spalding County': 300}
with path.open(encoding='latin1', newline='') as file:
    for row in csv.DictReader(file):
        name = row['CTYNAME']
        if row['STATE'] != '13' or name not in expected:
            continue
        start = int(row['POPESTIMATE2023'])
        delta = int(row['POPESTIMATE2024']) - start
        natural = int(row['BIRTHS2024']) - int(row['DEATHS2024'])
        movement = int(row['DOMESTICMIG2024']) + int(row['INTERNATIONALMIG2024'])
        assert natural == int(row['NATURALCHG2024'])
        assert movement == int(row['NETMIG2024'])
        assert delta == natural + movement + int(row['RESIDUAL2024'])
        assert delta == expected.pop(name) == int(row['NPOPCHG2024'])
        print(f'{name:18} {delta:+,}  {delta / start:.2%}')
assert not expected, expected

# Hawaiʻi DBEDT 2024, Table 1, dollars in millions except the daily rate.
personal = 20488.7 + 89.3
assert math.isclose(personal + 141.7, 20719.7)
assert round(personal * 1e6 / 84516023, 2) == 243.48
assert round((personal * 1e6 - 9701499 * 8.71 * 243) / 1e6, 1) == 44.5

# Illustrative shipping costs in millions by scenario and strategy.
costs = [(2, 9, 5), (6, 9, 7), (8, 10, 8), (24, 12, 15)]
weights = [.60, .20, .15, .05]
assert math.isclose(sum(weights), 1)
assert list(map(max, zip(*costs))) == [24, 12, 15]
assert [max(row[i] - min(row) for row in costs) for i in range(3)] == [12, 7, 3]
assert [round(sum(a*b for a,b in zip(weights, col)), 2)
        for col in zip(*costs)] == [4.80, 9.30, 6.35]
assert math.isclose(.25*40000 + .75*.10*250000 + 3000, 31750)
assert round((8*.2**2 + 2*.8**2)/10, 2) == .16

# Other examples in illustrative units.
assert math.isclose(100*60000*(.5*.08 - .9*.03), 78000)
assert round(20*365*.6*140*.28/.08) == 2146200
assert min(90000/300, 120000/(300*2.5), 60*3) == 160
assert math.ceil(240000 / 135) == 1778
assert 8*365*.60*135 - 190000 == 46520
assert round(46520/.08 - 515000) == 66500
print('PASS county components and selected teaching calculations')
