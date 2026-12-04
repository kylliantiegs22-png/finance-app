import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASIC Moneysmart: Pay off debt or invest', 'https://moneysmart.gov.au/'), ('ASIC Moneysmart: Paying off debt', 'https://moneysmart.gov.au/')]
register_concepts({'debt-vs-invest': 'Debt or invest', 'guaranteed-return': 'Paying debt is a guaranteed return', 'after-tax-return': 'Returns after tax', 'money-order': 'An order for spare cash'})
register_terms({'guaranteed return': 'The saving you lock in by repaying a debt: it equals the interest rate on that debt, with no market risk.'})

L = Lesson('6.7', 'Investing vs paying debt', 'Compare an investment\'s expected return with a debt\'s guaranteed cost', sources=SRC)
L.hook(slider('guaranteed-return', 'Guess: you put **$10,000** of spare cash on a card charging **20%** a year. About how much interest do you avoid in a year?', 0, 4000, 250, '10000 * 0.2', 400,
              'About $2,000, and it is certain. Repaying debt gives a [[guaranteed return]] equal to the interest rate. An investment\'s return is only expected.', prefix='$'))
L.tryit(tf('debt-vs-invest', 'True or false: an investment expected to earn 7% always beats paying off a 20% debt.', False,
           'The debt costs 20% for certain. The investment\'s 7% is only an expectation and could be negative.'))
L.core('A guaranteed saving', 'Repaying a debt saves you its interest rate, for certain. If you owe at 20%, every dollar repaid is a 20% return with no market risk. An investment\'s expected return is uncertain, and you may also owe tax on gains. For high-rate debt, paying it off is usually the stronger move.',
       v_compare(('Pay a 20% debt', ['Saves 20%, certain']), ('Invest at 7%', ['Expected, not certain', 'May be taxed'])))
L.core('When it is closer', 'A cheap debt, such as a low-rate home loan, is a closer call. If the debt costs 6% and a diversified investment is expected to earn more, you accept risk to try for the gap. Many people split: some extra on the debt, some invested. It depends on your comfort.',
       v_stat('6% certain vs ~7% expected', 'close: risk and comfort decide'))
L.core('A sensible order', 'A common order for spare cash: build an **emergency fund**, clear **high-rate debt**, then invest for the long term, with an eye on tax and any employer benefits. Adjust it for your own situation, since this is general education, not advice.',
       v_steps('1. Emergency fund', '2. High-rate debt', '3. Invest for long-term goals'))
L.example('Worked example: Leo\'s $5,000', 'Leo has **$5,000** spare. His card costs 20%. An investment might earn 7% before tax, and his marginal rate is 30%. Compare a year of each.',
          v_steps('Pay card: saves **$1,000** (certain)', 'Invest: $5,000 × 7% = $350 expected', 'After 30% tax: **$245**, and not certain'))
L.guided(num('guaranteed-return', 'Repaying $5,000 of a 20% debt saves how much interest in a year?', '5000 * 0.2', '$5,000 × 20% = $1,000.', prefix='$', hint='20% of $5,000.'))
L.guided(num('debt-vs-invest', 'A 7% investment of $5,000 earns how much before tax, in an average year?', '5000 * 0.07', '$5,000 × 7% = $350.', prefix='$', hint='7% of $5,000.'))
L.guided(num('after-tax-return', 'After 30% tax on that $350, how much is left?', '350 * 0.7', '$350 × 70% = $245.', prefix='$', hint='Keep 70%.'))
L.guided(order('money-order', 'Put a common order for spare cash in sequence.', ['Build an emergency fund', 'Clear high-rate debt', 'Invest for long-term goals'], 'Safety first, then costly debt, then investing.', hint='What protects you first?'))
L.independent(num('guaranteed-return', 'Repaying $8,000 at 18% saves how many dollars a year?', '8000 * 0.18', '$8,000 × 18% = $1,440.', prefix='$'))
L.independent(num('after-tax-return', 'A 6% investment taxed at 30%: what is the after-tax return, in percent?', '6 * 0.7', '6% × 70% = 4.2%.', suffix='%', tol=0.05, d=2))
L.independent(num('debt-vs-invest', 'A home loan costs 6%. A taxable investment is expected to earn 7% before 30% tax. After tax, how many points does the investment earn above the loan\'s 6%?', '7 * 0.7 - 6', '7% × 70% = 4.9%, which is 1.1 points below 6%.', suffix=' points', tol=0.05, d=3))
L.apply('Rank your options', 'List your debts with their rates, and any investment you are considering with its expected return. Mark any debt costing more than you could reasonably earn.', 'Circle your **highest-rate** debt.')
L.recap('Repaying debt is a guaranteed return equal to its rate.', 'Investment returns are expected, taxable and uncertain.', 'Emergency fund, then costly debt, then invest.')
L.review(num('guaranteed-return', '$3,000 repaid on a 15% debt saves how much a year?', '3000 * 0.15', '$3,000 × 15% = $450.', prefix='$', d=1))
L.review(tf('debt-vs-invest', 'True or false: an investment return is certain, like repaying a debt.', False, 'Investment returns are expected, not guaranteed.'))
L.review(blank('money-order', 'First build an ___ fund.', ['emergency', 'holiday'], 0, 'Safety first.'))
L.review(mcq('after-tax-return', 'Investment gains may be…', ['Taxed', ('Always tax-free', 'Usually taxed.'), ('Refunded', 'Not refunded.')], 0, 'Tax reduces what you keep.'))
print(L.write())
