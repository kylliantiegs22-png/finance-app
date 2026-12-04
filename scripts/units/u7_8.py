import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASIC Moneysmart: Investing basics', 'https://moneysmart.gov.au/'), ('ASIC: Financial advice', 'https://asic.gov.au/')]
register_concepts({'invest-plan': 'Building a first investing plan', 'invest-horizon': 'Time horizon and risk', 'invest-order': 'Order of money priorities'})
register_terms({'time horizon': 'How long until you need the money. Longer horizons can ride out market dips.',
                'asset allocation': 'How your money is split across types of investments, such as shares, bonds and cash.',
                'dollar-cost averaging': 'Investing a fixed amount on a regular schedule, so you buy more units when prices are low and fewer when high.'})

L = Lesson('7.8', 'Your first investment plan', 'Order your money priorities and write a simple plan with a time horizon and a regular amount', sources=SRC)
L.hook(mcq('invest-order', 'Guess: before investing, what should come first?', ['An emergency buffer and high-interest debts cleared', ('The hottest tip', 'Tips are not a plan.'), ('Borrowing to invest', 'Leverage adds risk before you are ready.')], 0, 'Buffer first, expensive debt next, then invest.'))
L.tryit(tf('invest-horizon', 'True or false: money you need within a year belongs in shares.', False, 'Shares can fall hard in a year. Short-term money belongs somewhere steadier.'))
L.core('Order matters', 'Before investing, build a small buffer for emergencies and clear expensive debt like credit cards. Their interest usually beats any likely investment return. Then invest what you will not need for years.',
       v_steps('1. Emergency buffer', '2. Clear expensive debt', '3. Invest for the long term'))
L.core('Time horizon and mix', 'Your [[time horizon]] sets how much risk fits. Money needed in two years should stay safe. Money for 20 years can sit mostly in shares, with bonds or cash as a cushion. That split is your [[asset allocation]].',
       v_compare(('Short horizon', ['Steadier assets', 'Less swing']), ('Long horizon', ['More shares', 'Ride out dips'])))
L.core('Regular and boring', '[[Dollar-cost averaging]] means investing the same amount on a schedule, say monthly. You buy more units when prices are low and fewer when high, and you stop trying to time the market. Keep fees low and diversified.',
       v_stat('Same amount, every month', 'removes timing guesswork'))
L.example('Worked example: Zoe\'s plan', 'Zoe has a **$3,000** buffer, no card debt, and can invest **$200** a month for **10 years**. Assume **6%** a year. What might she have?',
          v_steps('Monthly rate: 6% ÷ 12 = **0.5%**', 'Months: 10 × 12 = **120**', 'Total ≈ **$32,800** from $24,000 paid in. Not guaranteed.'))
L.guided(num('invest-plan', 'You invest $150 a month for 5 years. Total contributed?', '150 * 12 * 5', '$150 × 60 months = $9,000.', prefix='$', hint='Months × amount.'))
L.guided(num('invest-plan', '$200 a month for 10 years at 6% (0.5% a month) grows to about $32,776. How much of that is growth, not contributions?', '32776 - 200 * 120', '$32,776 − $24,000 = $8,776.', prefix='$', tol=5, hint='Subtract what you paid in.'))
L.guided(mcq('invest-horizon', 'You need a house deposit in 18 months. Where should it mostly sit?', ['A steady, low-risk place', ('All in shares', 'Too much risk for 18 months.')], 0, 'Short horizon, low risk.', hint='How long can you wait out a drop?'))
L.guided(tf('invest-order', 'True or false: paying off a 20% credit card usually beats a likely investment return.', True, 'A guaranteed 20% saving beats an uncertain gain.', hint='Compare the rates.'))
L.independent(num('invest-plan', '$300 a month for 8 years. Total contributed?', '300 * 12 * 8', '$300 × 96 months = $28,800.', prefix='$', d=2))
L.independent(num('invest-order', 'Monthly expenses of $2,500. A 3-month buffer is how much?', '2500 * 3', '3 × $2,500 = $7,500.', prefix='$', d=2))
L.independent(order('invest-order', 'Put in a sensible order.', ['Build an emergency buffer', 'Clear expensive debt', 'Invest regularly for the long term'], 'Safety first, then growth.', d=2))
L.apply('Write your plan', 'Write three lines: your buffer goal, your monthly amount, and your time horizon. Keep it simple.', 'Save it where you will see it.')
L.recap('Buffer and expensive debt come before investing.', 'Time horizon decides how much risk fits.', 'Invest a fixed amount regularly, with low fees.')
L.review(num('invest-plan', '$100 a month for 2 years. Total contributed?', '100 * 24', '$100 × 24 = $2,400.', prefix='$', d=1))
L.review(tf('invest-horizon', 'True or false: a longer time horizon can usually take more share exposure.', True, 'There is time to recover from dips.'))
L.review(blank('invest-order', 'Clear ___ debt before investing.', ['expensive', 'cheap'], 0, 'High interest beats likely returns.'))
L.review(mcq('invest-plan', 'Dollar-cost averaging means…', ['Investing a fixed amount on a schedule', ('Waiting for a crash', 'That is timing.'), ('Buying once a decade', 'Not regular.')], 0, 'Regular amounts remove timing guesses.'))
print(L.write())
