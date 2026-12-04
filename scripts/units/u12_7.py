import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('CFA Institute: Performance evaluation', 'https://www.cfainstitute.org/'), ('ASIC Moneysmart: Rebalancing', 'https://moneysmart.gov.au/')]
register_concepts({'rebalancing': 'Rebalancing', 'benchmark': 'Judging against a benchmark', 'sharpe': 'Sharpe ratio'})
register_terms({'rebalancing': 'Selling some of what has grown and buying what has lagged, to bring a portfolio back to its target mix.',
                'benchmark': 'A fair yardstick to compare your return with, such as an index with a similar mix of assets.',
                'sharpe ratio': 'Return above the risk-free rate divided by volatility. It shows how much extra return you earned per unit of risk.'})

L = Lesson('12.7', 'Rebalancing and performance', 'Rebalance a portfolio and judge returns against a benchmark and the Sharpe ratio', sources=SRC)
L.hook(mcq('rebalancing', 'Guess: shares have soared and now make up far more of your portfolio than planned. What does [[rebalancing]] suggest?', ['Sell some shares and buy what lagged', ('Buy more shares', 'That adds to the overweight.')], 0, 'Return to the target mix.'))
L.tryit(tf('benchmark', 'True or false: a fair comparison for a 60/40 portfolio is a 60/40 benchmark, not the share market alone.', True, 'Compare like with like.'))
L.core('Drift and rebalancing', 'Over time, winners grow and your mix drifts from the target, adding risk. [[Rebalancing]] sells some of the winners and buys the laggards, back to the plan. Do it on a schedule, and watch costs and tax.',
       v_steps('Set the target mix', 'Mix drifts as prices move', 'Sell winners, buy laggards', 'Back on target'))
L.core('Judge fairly', 'Compare returns to a [[benchmark]] with a similar mix and risk. A balanced fund that lags a pure share index in a boom has not failed. Look at several years, after fees, and ask whether risk matched the return.',
       v_compare(('Fair', ['Similar mix', 'After fees', 'Several years']), ('Unfair', ['Wrong index', 'One year', 'Ignoring risk'])))
L.core('Sharpe ratio', 'The [[Sharpe ratio]] = (portfolio return − risk-free rate) ÷ volatility. It shows return earned per unit of risk. A higher Sharpe is better for the same goal. Use the same period and the same risk-free rate when comparing.',
       v_stat('(Return − risk-free) ÷ volatility', 'higher is better'))
L.example('Worked example: Rhea\'s portfolio', 'Target **60/40**. Shares grow so she holds **$72,000** shares and **$40,000** bonds. Total? Shares now? Sales to rebalance?',
          v_steps('Total: $112,000; shares = 72 ÷ 112 ≈ **64.3%**', 'Target shares: 0.6 × 112,000 = **$67,200**', 'Sell **$4,800** of shares, buy bonds'))
L.guided(num('rebalancing', '$80,000 in shares and $20,000 in bonds, target 70/30. Target shares in dollars?', '(80000 + 20000) * 0.7', '$100,000 × 0.70 = $70,000.', prefix='$', hint='Total × target weight.'))
L.guided(num('rebalancing', 'To get shares to $70,000 from $80,000, how many dollars of shares to sell?', '80000 - 70000', '$80,000 − $70,000 = $10,000.', prefix='$', hint='Current minus target.'))
L.guided(num('sharpe', 'Return 9%, risk-free 3%, volatility 12%. Sharpe ratio?', '(9 - 3) / 12', '6 ÷ 12 = 0.5.', tol=0.01, hint='(Return − risk-free) ÷ volatility.'))
L.guided(mcq('benchmark', 'A cautious 30/70 fund trails the share market in a boom. Fair comparison?', ['Compare with a 30/70 benchmark', ('Compare with shares only', 'It holds mostly bonds.')], 0, 'Match the mix.', hint='Like with like.'))
L.independent(num('rebalancing', '$150,000 portfolio, target 60% shares. Target dollars in shares?', '150000 * 0.6', '60% of $150,000 = $90,000.', prefix='$', d=2))
L.independent(num('sharpe', 'Return 11%, risk-free 3%, volatility 16%. Sharpe ratio?', '(11 - 3) / 16', '8 ÷ 16 = 0.5.', tol=0.01, d=2))
L.independent(num('sharpe', 'Return 8%, risk-free 3%, volatility 10%. Sharpe ratio?', '(8 - 3) / 10', '5 ÷ 10 = 0.5.', tol=0.01, d=2))
L.independent(sort('benchmark', 'Fair or unfair comparison?', ['Fair', 'Unfair'], [('A balanced fund against a balanced index', 0), ('Five years, after fees', 0), ('A bond fund against the share market', 1), ('One strong year only', 1)], 'Match mix and period.', d=1))
L.apply('Check your drift', 'Write your target mix and your actual mix today.', 'Write the dollars you would sell or buy.')
L.recap('Rebalance back to the target mix.', 'Use a fair benchmark and a long period.', 'Sharpe: return above risk-free per unit of risk.')
L.review(num('sharpe', 'Return 7%, risk-free 3%, volatility 8%. Sharpe?', '(7 - 3) / 8', '4 ÷ 8 = 0.5.', tol=0.01, d=1))
L.review(tf('rebalancing', 'True or false: rebalancing sells some of what has grown.', True, 'It returns to the target mix.'))
L.review(blank('sharpe', 'The Sharpe ratio divides excess return by ___.', ['volatility', 'tax'], 0, 'Volatility is the risk measure.'))
L.review(mcq('benchmark', 'A good benchmark has…', ['A similar mix and risk', ('The highest return', 'That is cherry-picking.'), ('Unrelated assets', 'Not fair.')], 0, 'Like with like.'))
print(L.write())
