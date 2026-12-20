# Why APS's pension and retiree-benefit credits collapsed in 2025. Non-service cost = interest cost + expected return +
# amortisation (service cost sits in O&M). Pinnacle West consolidated, before the share capitalised; APS is ~99% of it.
import csv, os
from common import HERE
rows = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'benefit_cost_components.csv'))))
def ns(r): return sum(float(r[k]) for k in ['interest_cost', 'expected_return', 'prior_service_amort', 'actuarial_loss_amort']) / 1000
by = {}
for r in rows: by.setdefault(r['period'], {})[r['plan']] = r
print("period    pension non-service  other non-service  total ($m; negative is a credit)  of which retiree-medical prior-service credit")
for p in ['2023', '2024', '2025', 'H1 2025', 'H1 2026']:
    a, b = ns(by[p]['pension']), ns(by[p]['other'])
    print(f"{p:8s}      {a:+7.1f}            {b:+7.1f}            {a+b:+7.1f}                           {float(by[p]['other']['prior_service_amort'])/1000:+6.1f}")
d_tot = (ns(by['2025']['pension']) + ns(by['2025']['other'])) - (ns(by['2024']['pension']) + ns(by['2024']['other']))
d_psc = (float(by['2025']['other']['prior_service_amort']) - float(by['2024']['other']['prior_service_amort'])) / 1000
print(f"\n2025 vs 2024: credits fell ${d_tot:.1f}m; the end of the 2014 prior-service credit accounts for ${d_psc:.1f}m of it")
print("That credit was scheduled: amortised since 2015 and fully amortised as of 31 January 2025 (10-K). The 2024 order set")
print("benefit cost at calendar 2022, while the credit was still being amortised.")
