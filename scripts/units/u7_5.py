import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASIC Moneysmart: Managed funds and ETFs', 'https://moneysmart.gov.au/'), ('S&P SPIVA Australia scorecard', 'https://www.spglobal.com/spdji/en/research-insights/spiva/')]
register_concepts({'index-fund': 'What an index fund tracks', 'active-vs-passive': 'Active versus passive investing', 'fee-drag': 'Fee drag over decades'})
register_terms({'index': 'A list of shares used to measure a market, such as the largest companies on the ASX. An index fund simply copies it.',
                'passive investing': 'Buying a fund that copies an index instead of trying to beat it.',
                'active investing': 'Picking investments to try to beat the market, usually at a higher fee.'})

L = Lesson('7.5', 'Index vs active investing', 'Explain why low fees and copying the market often beat picking winners', sources=SRC)
L.hook(mcq('active-vs-passive', 'Guess: over long periods, do most professional active fund managers beat their market [[index]] after fees?', ['No, most fall behind it', ('Yes, nearly all beat it', 'Studies keep finding the opposite.'), ('It is a coin flip every year', 'Fees tilt the odds against active.')], 0, 'Fees and the difficulty of picking winners mean most lag. Check the latest scorecard for exact numbers.'))
L.tryit(tf('index-fund', 'True or false: an index fund tries to copy a market, not beat it.', True, 'That is why it is called passive.'))
L.core('Copy the market', 'An [[index]] lists a set of shares, like the biggest companies. An index fund buys them all in the same proportion, so it earns about what the market earns, minus a small fee. This is [[passive investing]].',
       v_steps('Pick an index', 'Fund buys everything in it', 'You earn roughly the market return', 'Low fee'))
L.core('Try to beat it', '[[Active investing]] means a manager picks shares hoping to do better than the index. It needs research and trading, so fees are higher. To come out ahead, the manager must beat the market by more than the extra fee, year after year.',
       v_compare(('Passive', ['Copies an index', 'Low fee']), ('Active', ['Tries to beat it', 'Higher fee'])))
L.core('Fee drag', 'A 1% yearly fee sounds tiny. But fees come out of a balance that would otherwise keep growing. Over 30 years, the extra fee can cost tens of thousands. Fees are the one part of returns you can control.',
       v_stat('Fees compound too', 'the cost grows with your balance'))
L.example('Worked example: Alex\'s two funds', 'Alex invests **$10,000** for **30 years** at **6%** a year before fees. Fund A charges **0.2%**, fund B **1.2%**. Compare the end balances.',
          v_steps('A: net 5.8% → $10,000 × 1.058^30 ≈ **$54,300**', 'B: net 4.8% → $10,000 × 1.048^30 ≈ **$40,800**', 'Gap ≈ **$13,500** from fees alone'))
L.guided(num('fee-drag', '$10,000 at 5.8% a year for 10 years. End balance? (nearest dollar)', '10000 * 1.058^10', '$10,000 × 1.058^10 ≈ $17,573.', prefix='$', tol=5, hint='Multiply by 1.058, ten times.'))
L.guided(num('fee-drag', '$10,000 at 4.8% a year for 10 years. End balance? (nearest dollar)', '10000 * 1.048^10', '$10,000 × 1.048^10 ≈ $15,981.', prefix='$', tol=5, hint='Same, with 1.048.'))
L.guided(mcq('active-vs-passive', 'An active manager charges 1% more than an index fund. To be worth it, they must…', ['Beat the index by more than 1% a year', ('Match the index', 'Matching the index still loses 1% to fees.'), ('Trade as often as possible', 'More trades usually cost more.')], 0, 'The extra fee is a hurdle.', hint='The fee has to be earned back.'))
L.guided(tf('index-fund', 'True or false: an index fund needs a manager to pick winning shares.', False, 'It just copies the index.', hint='Think passive.'))
L.independent(num('fee-drag', '$20,000 at 5.5% a year for 20 years. End balance? (nearest dollar)', '20000 * 1.055^20', '$20,000 × 1.055^20 ≈ $58,355.', prefix='$', tol=50, d=3))
L.independent(num('fee-drag', 'Fee of 1.1% instead of 0.1% on a $50,000 balance. Extra dollars paid this year?', '50000 * 0.01', '1% of $50,000 = $500.', prefix='$', d=2))
L.independent(sort('active-vs-passive', 'Sort each description.', ['Passive', 'Active'], [('Copies an index', 0), ('Picks shares to beat the market', 1), ('Usually lower fees', 0), ('Needs ongoing research', 1)], 'Passive copies, active picks.', d=2))
L.apply('Spot the fee', 'Look up one index ETF and one active fund. Compare their yearly fees as dollars on **$10,000**.', 'Write the difference.')
L.recap('Index funds copy a market at low cost.', 'Active managers must beat the index by more than their fee.', 'Fees compound against you over decades.')
L.review(num('fee-drag', '1% of a $30,000 balance is how much a year?', '30000 * 0.01', '1% of $30,000 = $300.', prefix='$', d=1))
L.review(tf('active-vs-passive', 'True or false: higher fees guarantee better returns.', False, 'Fees do not buy performance.'))
L.review(blank('index-fund', 'An index fund copies an ___.', ['index', 'insurer'], 0, 'It copies a market list.'))
L.review(mcq('active-vs-passive', 'Active investing means…', ['Picking investments to try to beat the market', ('Copying an index', 'That is passive.'), ('Holding cash', 'Not investing.')], 0, 'It aims to beat the benchmark.'))
print(L.write())
