import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASX: Learn about shares', 'https://www.asx.com.au/investors/learn-about-our-investment-solutions'), ('ASIC Moneysmart: Shares', 'https://moneysmart.gov.au/')]
register_concepts({'asx-basics': 'How the ASX works', 'broker-brokerage': 'Brokers and brokerage fees', 'settlement': 'Settlement and CHESS ownership'})
register_terms({'asx': 'The Australian Securities Exchange: the main market where Australian shares and ETFs are bought and sold.',
                'broker': 'A licensed firm or app that places your buy and sell orders on the market for you.',
                'brokerage': 'The fee a broker charges for each trade.',
                'settlement': 'The step where money and shares actually change hands after a trade. On the ASX this takes a set number of business days.'})

L = Lesson('7.2', 'How the ASX works', 'Place a trade in your head: broker, order, brokerage and settlement', sources=SRC)
L.hook(mcq('asx-basics', 'Guess: how do you buy a share on the [[ASX]]?', ['Through a [[broker]] that places the order for you', ('Directly from the ASX website', 'Individuals trade through brokers.'), ('At a bank branch only', 'Brokers are separate firms or apps.')], 0, 'You need a broker (a licensed firm or app) to reach the market.', d=1))
L.tryit(tf('broker-brokerage', 'True or false: a broker usually charges [[brokerage]] on each trade.', True, 'Most brokers charge a fee per trade, either flat or a percentage.'))
L.core('The market and the middleman', 'The [[ASX]] is the exchange where shares trade. You cannot trade on it yourself. You open an account with a [[broker]], then place orders through their app. Pick a licensed broker, and check how they hold your shares.',
       v_steps('You → broker app', 'Broker → ASX market', 'Matched with a seller', 'Shares land in your account'))
L.core('Market and limit orders', 'A **market order** buys now at the best available price. A **limit order** sets the most you will pay, and only fills if the price reaches it. Limit orders protect you from nasty surprises on thinly traded shares.',
       v_compare(('Market order', ['Fills straight away', 'Price not guaranteed']), ('Limit order', ['You set the price', 'May not fill'])))
L.core('Fees and settlement', 'Each trade has [[brokerage]]. A $10 fee on a $200 trade costs 5% before the share moves, so small trades hurt. After a trade, [[settlement]] takes {{asxSettlementDays}}. Until then the trade is agreed but not final.',
       v_stat('Fee ÷ trade size', 'small trades lose more to fees'))
L.example('Worked example: Mia\'s first trade', 'Mia, a uni student, buys **$1,000** of shares. Her broker charges **$10** brokerage. What share of her money goes to the fee, and how much is actually invested?',
          v_steps('Fee share: $10 ÷ $1,000 = **1%**', 'Invested: $1,000 − $10 = **$990**', 'She needs the price to rise 1% just to break even'))
L.guided(num('broker-brokerage', 'A $10 fee on a $500 trade: what percentage is the fee?', '10 / 500 * 100', '$10 ÷ $500 = 2%.', suffix='%', hint='Fee divided by trade size.'))
L.guided(num('asx-basics', 'You buy 150 shares at $4.20 each. Cost before brokerage?', '150 * 4.2', '150 × $4.20 = $630.', prefix='$', d=2, hint='Shares × price.'))
L.guided(mcq('asx-basics', 'You want to pay no more than $3.50. Which order do you use?', ['Limit order', ('Market order', 'A market order takes the best available price, even if it is higher.')], 0, 'A limit order caps the price you will pay.', hint='Which one lets you set the price?'))
L.guided(tf('settlement', 'True or false: after you place a trade, the shares and money change hands instantly.', False, 'Settlement takes a couple of business days.', hint='Think of the settlement step.'))
L.independent(num('broker-brokerage', 'Brokerage is $15 on a $3,000 trade. Fee as a percentage?', '15 / 3000 * 100', '$15 ÷ $3,000 = 0.5%.', suffix='%', tol=0.01, d=2))
L.independent(num('asx-basics', 'You buy 80 shares at $12.50 plus $10 brokerage. Total cost?', '80 * 12.5 + 10', '80 × $12.50 = $1,000, plus $10 = $1,010.', prefix='$', d=2))
L.independent(blank('settlement', 'A trade is agreed first. Then comes ___, when money and shares change hands.', ['settlement', 'dividends'], 0, 'Settlement completes the trade.'))
L.apply('Compare two brokers', 'Look up the brokerage for two Australian brokers on their websites. Work out the fee as a percentage of a **$500** trade.', 'Write which is cheaper at $500.')
L.recap('You trade through a broker, not the ASX itself.', 'Limit orders let you cap the price.', 'Fees hurt small trades most.')
L.review(num('broker-brokerage', 'A $9 fee on a $900 trade is what percentage?', '9 / 900 * 100', '$9 ÷ $900 = 1%.', suffix='%', d=1))
L.review(tf('asx-basics', 'True or false: a limit order guarantees your trade will fill.', False, 'It only fills if the price reaches your limit.'))
L.review(mcq('settlement', 'Settlement is…', ['When money and shares change hands', ('When you open an account', 'That comes earlier.'), ('A dividend', 'Unrelated.')], 0, 'It completes the trade.'))
L.review(blank('asx-basics', 'You reach the ASX through a ___.', ['broker', 'dividend'], 0, 'Brokers place orders for you.'))
print(L.write())
