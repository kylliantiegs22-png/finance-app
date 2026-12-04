import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
qs = [
 mcq('price-shifts', 'A drought wipes out much of a crop. All else equal, its price…', ['Rises', ('Falls', 'Less supply pushes price up.')], 0, 'Lower supply lifts prices.'),
 num('equilibrium', 'At $30, buyers want 900 and sellers offer 600. Shortage?', '900 - 600', '900 − 600 = 300.'),
 tf('supply-demand', 'True or false: more supply with the same demand lowers price.', True, 'Sellers compete harder.'),
 num('gdp', 'A $2,200 billion economy grows 2%. Billions added?', '2200 * 0.02', '2% of $2,200b = $44b.', prefix='$', suffix='b'),
 order('business-cycle', 'Order the cycle.', ['Expansion', 'Peak', 'Contraction', 'Trough'], 'Up, top, down, bottom.'),
 num('cpi', 'A $80 bill rises 5%. New amount?', '80 * 1.05', '$80 × 1.05 = $84.', prefix='$'),
 num('real-vs-nominal', 'Savings rate 3%, inflation 3.9%. Approximate real return?', '3 - 3.9', '3% − 3.9% = −0.9%.', suffix='%', tol=0.05),
 mcq('cash-rate', 'Inflation is well above target. The RBA would tend to…', ['Raise the cash rate', ('Cut the cash rate', 'That would add to inflation.')], 0, 'Higher rates cool demand.'),
 num('rate-pass-through', 'A $500,000 variable loan, rate up 0.25 points. Extra interest a year?', '500000 * 0.0025', '0.25% of $500,000 = $1,250.', prefix='$'),
 tf('fiscal-vs-monetary', 'True or false: tax and spending decisions are fiscal policy.', True, 'Fiscal covers tax and spending.'),
 num('deficit-surplus', 'Deficit $50b in a $2,500b economy. Percent of GDP?', '50 / 2500 * 100', '$50b ÷ $2,500b = 2%.', suffix='%'),
 num('unemployment', '45 unemployed in a labour force of 900. Rate?', '45 / 900 * 100', '45 ÷ 900 = 5%.', suffix='%'),
 num('exchange-rate', 'A US$130 item at 0.65 USD per AUD. Cost in AUD?', '130 / 0.65', '$130 ÷ 0.65 = A$200.', prefix='A$'),
 num('bond-yield', 'A $40 coupon bond when market yield is 5%. Fair price?', '40 / 0.05', '$40 ÷ 0.05 = $800.', prefix='$'),
]
write_check(9, 'Unit 9 check: Economics for investors', qs)
print('ok')
