import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ABS: Consumer Price Index', 'https://www.abs.gov.au/'), ('RBA: Measures of CPI inflation', 'https://www.rba.gov.au/inflation/measures-cpi.html')]
register_concepts({'cpi': 'How CPI measures inflation', 'real-vs-nominal': 'Real versus nominal returns', 'cash-erosion-2': 'Inflation and savers'})
register_terms({'cpi': 'Consumer price index: the ABS measure of how the price of a typical basket of goods and services changes over time.',
                'inflation': 'The rate at which prices rise over time, which reduces what each dollar buys.',
                'trimmed mean': 'A measure of underlying inflation that ignores the biggest rises and falls, so one-off swings matter less.'})

L = Lesson('9.3', 'Inflation and CPI', 'Explain how CPI is measured and why inflation matters to savers', sources=SRC)
L.hook(slider('cpi', 'Guess: prices rise 4% a year. What does a $100 grocery basket cost next year?', 100, 120, 1, '100 * 1.04', 1, '$100 × 1.04 = $104.', prefix='$'))
L.tryit(tf('cpi', 'True or false: the [[CPI]] tracks the price of a typical basket of goods and services.', True, 'The ABS collects prices and compares the basket over time.'))
L.core('What CPI does', 'The ABS prices a "basket" of what households buy: food, rent, fuel, services. [[CPI]] shows how that basket\'s cost changes. Year-ended consumer inflation was {{cpiAnnual}} in the September quarter 2026, with trimmed mean at {{cpiTrimmedMean}} (RBA table G1).',
       v_stat('CPI = basket cost change', 'quarterly, from the ABS'))
L.core('The target', 'The RBA aims to keep [[inflation]] at {{rbaInflationTarget}} on average over time. [[Trimmed mean]] helps it see through one-off swings. Low, steady inflation helps people plan. High inflation erodes savings.',
       v_steps('ABS publishes CPI', 'RBA compares it with target', 'Adjusts the cash rate'))
L.core('Inflation and your savings', 'If prices rise 3% and your savings earn 2%, you can buy less than before. Real return ≈ interest rate − inflation. Savers want rates at or above inflation. Borrowers can benefit from inflation, since debts are fixed in dollars.',
       v_compare(('Savers', ['Hurt if rates < inflation']), ('Borrowers', ['Debt shrinks in real terms'])))
L.example('Worked example: Nina\'s savings', 'Nina has **$20,000** earning **3.5%** while inflation is **3.9%**. What is her approximate real return, and what does she lose in buying power over a year?',
          v_steps('Real return ≈ 3.5% − 3.9% = **−0.4%**', 'Loss ≈ 0.4% × $20,000 = **$80**', 'She earns interest but buys slightly less'))
L.guided(num('cpi', 'A $5 coffee rises 6% in a year. New price?', '5 * 1.06', '$5 × 1.06 = $5.30.', prefix='$', d=2, hint='Multiply by 1.06.'))
L.guided(num('real-vs-nominal', 'Savings rate 4%, inflation 3%. Approximate real return?', '4 - 3', '4% − 3% = 1%.', suffix='%', hint='Subtract.'))
L.guided(num('cash-erosion-2', '$10,000 and prices rise 3% a year for 5 years. What buys what $10,000 does today (nearest dollar)?', '10000 * 1.03^5', '$10,000 × 1.03^5 ≈ $11,593.', prefix='$', tol=2, hint='Compound at 3% for 5 years.'))
L.guided(tf('real-vs-nominal', 'True or false: a 3% savings rate always grows your buying power.', False, 'Not if inflation is higher than 3%.', hint='Compare with inflation.'))
L.independent(num('cpi', 'A $1,200 monthly bill rises 4.5%. New amount?', '1200 * 1.045', '$1,200 × 1.045 = $1,254.', prefix='$', d=2))
L.independent(num('real-vs-nominal', 'Savings rate 2.5%, inflation 3.9%. Approximate real return?', '2.5 - 3.9', '2.5% − 3.9% = −1.4%.', suffix='%', tol=0.05, d=2))
L.independent(sort('cpi', 'Who does higher inflation tend to help or hurt?', ['Hurts', 'Helps'], [('Savers with low rates', 0), ('Pensioners on fixed income', 0), ('Borrowers with fixed debt', 1), ('Owners of assets that rise with prices', 1)], 'Fixed incomes lose out, fixed debts shrink.', d=2))
L.apply('Real return check', 'Find your savings rate and the latest CPI. Subtract.', 'Write your real return.')
L.recap('CPI tracks a basket of household prices.', 'The RBA targets {{rbaInflationTarget}}.', 'Real return is rate minus inflation.')
L.review(num('cpi', 'A $200 item rises 5%. New price?', '200 * 1.05', '$200 × 1.05 = $210.', prefix='$', d=1))
L.review(tf('real-vs-nominal', 'True or false: real return is roughly interest minus inflation.', True, 'That is the rough rule.'))
L.review(blank('cpi', 'Inflation reduces what each ___ can buy.', ['dollar', 'share'], 0, 'Buying power falls.'))
L.review(mcq('cpi', 'Trimmed mean helps because…', ['It ignores the biggest swings', ('It adds the biggest swings', 'The reverse.'), ('It is a tax', 'No.')], 0, 'It shows underlying inflation.'))
print(L.write())
