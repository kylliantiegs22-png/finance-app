import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASIC Moneysmart: ETFs', 'https://moneysmart.gov.au/'), ('ASX: ETFs', 'https://www.asx.com.au/')]
register_concepts({'etf': 'What an ETF is', 'mer': 'Management fees and compounding drag', 'diversification': 'Diversification in a fund'})
register_terms({'etf': 'Exchange-traded fund: a basket of investments that trades on the share market like a single share.',
                'managed fund': 'A pooled fund run by a manager. You buy units at the fund\'s unit price, usually through the provider rather than on the exchange.',
                'mer': 'Management expense ratio: the yearly fee a fund charges as a percentage of what you hold.',
                'diversification': 'Spreading money across many investments so one failure hurts less.'})

L = Lesson('7.4', 'ETFs and managed funds', 'Compare funds by what they hold and what they cost each year', sources=SRC)
L.hook(slider('mer', 'Guess: you hold **$10,000** in a fund charging **1%** a year. What is the fee in dollars?', 0, 500, 10, '10000 * 0.01', 20, '$100 a year, whether the fund goes up or down.', prefix='$'))
L.tryit(tf('etf', 'True or false: an [[ETF]] holds many investments but trades like one share.', True, 'You buy the whole basket in a single trade.'))
L.core('One purchase, many holdings', 'An [[ETF]] bundles many investments, such as hundreds of companies, into one. Buy one unit and you own a sliver of all of them. That is [[diversification]]: if one company falls, the rest cushion it.',
       v_steps('Fund holds many shares', 'You buy units on the ASX', 'One trade, many holdings'))
L.core('ETF versus managed fund', 'An ETF trades on the exchange through a broker, with a live price. A [[managed fund]] is bought and sold through the provider at a unit price set once a day. Both pool money. Both charge fees. Check the minimums and exit fees.',
       v_compare(('ETF', ['Trades on the ASX', 'Live price']), ('Managed fund', ['Bought via the provider', 'Daily unit price'])))
L.core('Fees compound against you', 'The [[MER]] comes out of your balance every year. A fund that charges 1% costs five times more than one charging 0.2%. Over decades that gap can swallow thousands of dollars of growth.',
       v_stat('Fee × balance', 'paid every year, win or lose'))
L.example('Worked example: Jess picks a fund', 'Jess holds **$20,000**. Fund A charges **0.2%** and fund B charges **1.2%**. What does each cost this year, and what is the gap?',
          v_steps('A: $20,000 × 0.2% = **$40**', 'B: $20,000 × 1.2% = **$240**', 'Gap: **$200** a year, before growth'))
L.guided(num('mer', 'A fund charges 0.5% on $8,000. Yearly fee?', '8000 * 0.005', '$8,000 × 0.5% = $40.', prefix='$', hint='Multiply by 0.005.'))
L.guided(num('mer', 'Fund A costs 0.3%, fund B 1.3% on $10,000. How many dollars more does B cost a year?', '10000 * (0.013 - 0.003)', '1% of $10,000 = $100.', prefix='$', hint='Find the gap in percent first.'))
L.guided(mcq('etf', 'You want to buy units at a live price during market hours. Which fits?', ['An ETF', ('A managed fund', 'Unit price is set once a day.')], 0, 'ETFs trade on the exchange.', hint='Which trades like a share?'))
L.guided(tf('diversification', 'True or false: holding one company is more diversified than holding an ETF of 200.', False, 'More holdings means less reliance on any one.', hint='Count the holdings.'))
L.independent(num('mer', 'A fund charges 0.25% on $40,000. Yearly fee?', '40000 * 0.0025', '$40,000 × 0.25% = $100.', prefix='$', d=2))
L.independent(num('mer', 'Fees of $360 a year on a $30,000 balance. What is the MER?', '360 / 30000 * 100', '$360 ÷ $30,000 = 1.2%.', suffix='%', tol=0.01, d=2))
L.independent(match('etf', 'Match each to its feature.', [('ETF', 'Trades on the ASX'), ('Managed fund', 'Daily unit price'), ('MER', 'Yearly fee %')], 'Each term has a distinct feature.', d=1))
L.apply('Check a fund\'s fee', 'Find the product disclosure statement or fact sheet for any fund. Locate the yearly fee. Work out the dollar cost on **$10,000**.', 'Write the yearly dollar fee.')
L.recap('An ETF bundles many investments into one purchase.', 'ETFs trade live; managed funds price daily.', 'Fees come out every year, win or lose.')
L.review(num('mer', '0.4% fee on $5,000. Yearly cost?', '5000 * 0.004', '$5,000 × 0.4% = $20.', prefix='$', d=1))
L.review(tf('etf', 'True or false: an ETF can only hold one company.', False, 'ETFs usually hold many.'))
L.review(blank('diversification', 'Spreading money across many holdings is called ___.', ['diversification', 'brokerage'], 0, 'It reduces single-company risk.'))
L.review(mcq('mer', 'MER stands for…', ['Management expense ratio', ('Market entry rate', 'Not it.'), ('Minimum equity return', 'Not it.')], 0, 'The yearly fee percentage.'))
print(L.write())
