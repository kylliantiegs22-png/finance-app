import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SG = F['sgRate']; CC = F['concessionalCap']; CT = F['contributionsTax']
qs = [
 num('super-guarantee', 'Super at the guarantee rate on a $70,000 salary?', f'70000 * {SG} / 100', '$70,000 × 12% = $8,400.', prefix='$'),
 tf('super-preservation', 'True or false: super is locked until preservation age plus a condition of release.', True, 'That lock is called preservation.'),
 num('super-check', 'Ordinary pay $2,000 a fortnight. Super per payday at 12%?', f'2000 * {SG} / 100', '$2,000 × 12% = $240.', prefix='$'),
 mcq('payday-super', 'Payday super means employers pay super…', ['With each payday', ('Once a year', 'Too infrequent.'), ('Only on request', 'It is automatic.')], 0, 'Super arrives with wages.'),
 num('super-fees', 'A 0.9% fee on a $60,000 balance, per year?', '60000 * 0.009', '$60,000 × 0.9% = $540.', prefix='$'),
 mcq('fund-comparison', 'Which tool compares MySuper products?', ['The ATO YourSuper tool', ('An advert', 'Ads are not a comparison.'), ('A friend', 'Use data.')], 0, 'YourSuper compares fees and returns.'),
 sort('option-fit', 'Sort each by the option that may fit.', ('More growth may suit', 'More defensive may suit'), [('28, decades to go', 0), ('Retiring next year', 1), ('Cannot stomach falls', 1), ('Long horizon, calm about swings', 0)], 'Time horizon and comfort set the mix.'),
 num('cap-room', 'Cap {{concessionalCap}}, employer super $9,600. Room?', f'{CC} - 9600', '{{concessionalCap}} − $9,600 = $22,900.', prefix='$', d=2),
 num('salary-sacrifice', 'Saving from sacrificing $6,000 at 30% vs 15% fund tax?', f"6000 * ({F['taxRate3']} - {CT}) / 100", '$6,000 × 15% = $900.', prefix='$', d=2),
 tf('fhss-how', 'True or false: FHSS can release your employer guarantee payments.', False, 'Only voluntary contributions can be released.'),
 num('account-based-pension', '$500,000 and $25,000 drawn a year, no growth: years?', '500000 / 25000', '$500,000 ÷ $25,000 = 20 years.', suffix=' years', d=2),
 num('present-value', 'Earlier unit: PV of $10,000 in 5 years at 6%, to the nearest dollar?', '10000 / 1.06^5', '$10,000 ÷ 1.06^5 ≈ $7,473.', prefix='$', tol=1, d=3),
]
write_check(5, 'Unit 5 check: Superannuation', qs)
print('ok')
