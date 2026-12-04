import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
register_concepts({'debt-good-bad': 'Good debt and bad debt', 'cost-of-debt': 'The cost of borrowing', 'debt-purpose': 'What the debt buys'})
register_terms({'interest rate': 'The yearly price of borrowing, shown as a percentage of the amount you owe.'})

L = Lesson('3.1', 'Good debt, bad debt', 'Judge a debt by its cost, purpose and whether it funds an appreciating asset',
           sources=[('ASIC Moneysmart: Borrowing', 'https://moneysmart.gov.au/'), ('MIT OpenCourseWare 15.401 Finance Theory I', 'https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/')])
L.hook(slider('cost-of-debt', 'Guess: a **$5,000** card balance at **20%** a year, left alone for a year. Roughly how much interest does it add?', 0, 2000, 100, '5000 * 0.2', 150,
              'About $1,000. A 20% [[interest rate]] on $5,000 is $1,000 a year, and unpaid interest then earns interest too.', prefix='$'))
L.tryit(tf('debt-good-bad', 'True or false: all debt is bad and should be avoided.', False, 'Debt is a tool. It can build income or assets, or it can pay for things that are gone in a month.'))
L.core('Three tests for any debt', 'Ask three questions. **Cost:** what are the interest rate and fees? **Purpose:** does it build income or an asset, or buy something used up? **Affordability:** can you repay it comfortably from your pay? Passing all three makes debt far safer.',
       v_steps('**Cost:** rate plus fees', '**Purpose:** builds value, or consumed?', '**Affordability:** repayments fit your budget'))
L.core('Value that grows, value that fades', 'A course that lifts your pay, or a home that may rise in value, can justify borrowing. A holiday, a gadget or a car that loses value each year cannot repay itself. "Good" is never guaranteed: the home can fall, the course may not pay off.',
       v_compare(('May build value', ['Education', 'A home you will live in']), ('Mostly fades', ['Holidays', 'Gadgets, clothes'])))
L.core('Compare the rate with your savings', 'A debt costing 20% while savings earn 4% loses you about 16% a year on that amount. Once your emergency fund is set, spare cash usually works harder paying down expensive debt.',
       v_stat('20% debt vs 4% savings', 'about 16 points a year lost on the same dollars'))
L.example('Worked example: Tahlia\'s two debts', 'Tahlia, a young professional, could borrow **$8,000** two ways. Debt A funds a course that lifts her pay, at 8%. Debt B is a holiday on a card at 22%.',
          v_steps('Interest on A: $8,000 × 8% = **$640** a year', 'Interest on B: $8,000 × 22% = **$1,760** a year', 'B costs $1,120 more, buys nothing lasting'))
L.guided(num('cost-of-debt', 'Interest in one year on $8,000 at 22%, ignoring compounding?', '8000 * 0.22', '$8,000 × 22% = $1,760.', prefix='$', hint='Multiply the balance by the rate.'))
L.guided(sort('debt-purpose', 'Sort each purpose by what the debt buys.', ('May build income or assets', 'Mostly consumption'),
              [('A course that raises your pay', 0), ('A home you will live in', 0), ('A holiday on a card', 1), ('Takeaway on a pay-later app', 1), ('Tools for your own trade business', 0)],
              'Borrowing that builds earning power or lasting value can pay for itself. Borrowing for things used up usually cannot.', hint='Will it still help you earn or hold value in five years?'))
L.guided(mcq('cost-of-debt', 'You have spare cash and two debts: one at 7% and one at 21%. Where does extra cash save you most?',
             ['The 21% debt', ('The 7% debt', 'The higher rate costs more per dollar.'), ('It makes no difference', 'Rates differ, so costs differ.')], 0, 'Each extra dollar on the 21% debt saves 21 cents a year, versus 7 cents.', hint='Which debt charges more per dollar?'))
L.guided(tf('debt-good-bad', 'True or false: a low interest rate makes any debt a good idea.', False, 'A cheap rate still adds cost, and borrowing for something that fades just spreads the bill over time.', d=2, hint='Think about purpose, not just price.'))
L.independent(num('cost-of-debt', 'A $10,000 loan at 7%. Interest for one year, ignoring compounding?', '10000 * 0.07', '$10,000 × 7% = $700.', prefix='$'))
L.independent(num('cost-of-debt', 'Leo has $5,000 in savings at 4% and owes $5,000 on a card at 20%. How many more dollars a year does the card cost than the savings earn?', '5000 * (0.2 - 0.04)', '$1,000 of interest owed minus $200 earned = $800 a year.', prefix='$', d=2))
L.independent(num('debt-good-bad', 'Repayments are $1,200 a month and take-home pay is $4,000. What percentage of pay goes on repayments?', '1200 / 4000 * 100', '$1,200 ÷ $4,000 = 30%. Lenders and budgets both watch this share.', suffix='%', d=2))
L.apply('Rate your debts', 'List any debts you or your family have: card, loan, HECS or buy-now-pay-later. Next to each write the rate and what it paid for.', 'Mark the **most expensive** one.')
L.recap('Judge debt by its cost, purpose and affordability.', 'Borrowing that builds value can pay off; borrowing for things used up rarely does.', 'Spare cash usually saves most on the highest-rate debt.')
L.review(num('cost-of-debt', 'Interest in a year on $2,000 at 18%, ignoring compounding?', '2000 * 0.18', '$2,000 × 18% = $360.', prefix='$', d=1))
L.review(mcq('debt-purpose', 'Which borrowing is most likely to build future income?', ['A course that raises your pay', ('A festival ticket', 'It is used up in a weekend.'), ('A new phone case', 'It fades quickly.')], 0, 'Education that lifts pay can repay itself.'))
L.review(tf('debt-good-bad', 'True or false: you should judge a debt by cost, purpose and affordability.', True, 'All three matter. Cheap but unaffordable, or affordable but wasteful, can both go badly.'))
L.review(num('cost-of-debt', 'A card at 24% and savings at 4%. How many percentage points more does the debt cost?', '24 - 4', '24 − 4 = 20 percentage points.', suffix=' points', d=1))
print(L.write())
