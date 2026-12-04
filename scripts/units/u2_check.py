import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *

qs = [
 num('pct-change', 'A weekly grocery shop rises from $180 to $198. What is the percentage rise?', '(198-180)/180*100', '$18 ÷ $180 = 10%.', suffix='%'),
 mcq('percentage-points', 'A loan rate moves from 5% to 6%. Which is the exact description?', ['Up 1 percentage point', ('Up 1%', 'A 1% rise on 5% is only 5.05%.'), ('Up 6%', 'Six is the new rate.')], 0, 'Going from 5% to 6% is +1 percentage point.'),
 num('loss-recovery', 'An investment falls 25%. What gain does it need to break even? (Nearest whole number.)', '(1/0.75-1)*100', '$100 → $75 needs +$25 on $75, about 33%.', suffix='%', tol=1, d=3),
 num('compound-interest', '$3,000 at 4% compounding yearly for 3 years. Value to the nearest dollar?', '3000 * 1.04^3', '$3,000 × 1.04^3 ≈ $3,375.', prefix='$', tol=1, d=2),
 tf('simple-interest', 'True or false: simple interest is worked out on interest already earned.', False, 'Simple interest uses only the original amount each year.'),
 num('rule-of-72', 'About how many years does money take to double at 6% a year?', '72 / 6', '72 ÷ 6 = 12 years.', suffix=' years', d=1),
 num('real-return', 'Quick estimate: 6% nominal, 2.5% inflation. Real return?', '6 - 2.5', 'About 3.5% a year.', suffix='%'),
 mcq('comparison-rate', 'Which rate best compares two loans with different fees?', ['The comparison rate', ('The headline rate', 'It leaves fees out.'), ('The effective annual rate', 'That counts compounding, not fees.')], 0, 'The comparison rate includes most fees.', d=2),
 num('present-value', 'What is $20,000 in 4 years worth today at a 5% discount rate, to the nearest dollar?', '20000 / 1.05^4', '$20,000 ÷ 1.05^4 ≈ $16,454.', prefix='$', tol=1, d=3),
 blank('risk-return', 'Higher expected return usually comes with higher ___.', ['risk', 'fees'], 0, 'Risk is the price of a higher expected return.'),
 # earlier units, for spaced review
 num('budget-50-30-20', 'Take-home pay is $3,000 a month. Under 50/30/20, how much goes to savings and extra debt?', '3000 * 0.2', '20% of $3,000 = $600.', prefix='$'),
 num('pay-cycles', 'Maya takes home $500 a week. What is that per month to budget with?', '500 * 52 / 12', '$500 × 52 ÷ 12 ≈ $2,167.', prefix='$', tol=1, d=2),
]
write_check(2, 'Unit 2 check: The maths of money', qs)
print('ok')
