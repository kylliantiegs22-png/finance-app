import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASIC Moneysmart: Investing mistakes', 'https://moneysmart.gov.au/'), ('Khan Academy: Behavioural finance', 'https://www.khanacademy.org/economics-finance-domain/core-finance')]
register_concepts({'loss-aversion': 'Loss aversion', 'recency-bias': 'Recency bias', 'overconfidence': 'Overconfidence', 'herd-behaviour': 'Herd behaviour'})
register_terms({'loss aversion': 'People feel a loss roughly twice as strongly as an equal gain, so they avoid selling losers and can hold on too long, or panic.',
                'recency bias': 'Giving too much weight to what happened recently and assuming it will continue.',
                'herd behaviour': 'Copying what everyone else does, such as buying because prices are rising or selling because others are.'})

L = Lesson('6.8', 'Behavioural biases', 'Spot loss aversion, recency bias, overconfidence and herd behaviour', sources=SRC)
L.hook(mcq('loss-aversion', 'A coin flip: heads you win **$200**, tails you lose **$100**. Most people refuse. Why is that interesting?',
           ['The average result is +$50, but a loss feels worse than a gain feels good', ('The coin is unfair', 'The coin is fair.'), ('Winning always feels the same as losing', 'People feel losses more strongly.')], 0,
           'On average you gain $50 per flip. Many still refuse because of [[loss aversion]].'))
L.tryit(tf('recency-bias', 'True or false: because shares rose strongly last year, they are guaranteed to rise again.', False,
           'That is [[recency bias]]: giving too much weight to the recent past. Past returns do not predict future ones.'))
L.core('Our brains are not built for investing', 'Four habits trip us up: [[loss aversion]], [[recency bias]], overconfidence and [[herd behaviour]]. Together they can push people to buy high and sell low, the opposite of the goal.',
       v_steps('Loss aversion → panic selling', 'Recency bias → chasing last year\'s winners', 'Overconfidence → too much on one idea', 'Herd → buying at the peak'))
L.core('What it costs', 'Selling after a fall locks in the loss and misses the recovery. Chasing a hot investment often means buying near the top. Frequent trading also adds fees and tax.',
       v_stat('Buy high, sell low', 'a common cost of emotional investing'))
L.core('Simple defences', 'Decide your plan in advance and write it down. Invest regularly rather than trying to time the market. Keep a mix you can hold through a fall. Wait a day before any big move, and ask: am I acting on a plan or on a feeling?',
       v_steps('Write the plan before the fall', 'Invest regularly', 'Pause before big moves'))
L.example('Worked example: Priya\'s panic', 'Priya invests **$10,000**. It falls 20% to **$8,000**. She panics and sells. The market then recovers 25%, which would have taken her back to $10,000.',
          v_steps('Held: $8,000 × 1.25 = **$10,000**', 'Sold at $8,000 and stayed out: **$8,000**', 'Panic cost her **$2,000**'))
L.guided(num('loss-aversion', 'The coin flip: 50% chance of +$200 and 50% chance of −$100. What is the average result per flip?', '0.5 * 200 - 0.5 * 100', '$100 − $50 = +$50 on average.', prefix='$', hint='Half the time +200, half the time −100.'))
L.guided(match('loss-aversion', 'Match each bias to what it looks like.', [('Loss aversion', 'Selling in a panic after a fall'), ('Recency bias', 'Assuming last year\'s trend will continue'), ('Overconfidence', 'Putting too much into one idea'), ('Herd behaviour', 'Buying because everyone else is')], 'Each bias is a shortcut that misleads: fear, recent memory, certainty or the crowd.', hint='Which is fear, which is the crowd?'))
L.guided(num('loss-aversion', 'Priya\'s $8,000 recovers 25%. What would it have been worth if she had held?', '8000 * 1.25', '$8,000 × 1.25 = $10,000.', prefix='$', hint='Multiply by 1.25.'))
L.guided(mcq('herd-behaviour', 'Everyone you know is buying a hot investment that has doubled this year. What is the best first step?', ['Pause, check it against your plan and risk tolerance', ('Buy straight away before it rises more', 'That is herd behaviour.'), ('Sell everything else to buy it', 'A big bet from FOMO is risky.')], 0, 'A plan protects you from the crowd\'s mood.', hint='What should drive your decision?'))
L.independent(num('loss-aversion', 'A balance falls from $50,000 to $40,000 and the holder sells. It then recovers 25%. What would it have been worth if held?', '40000 * 1.25', '$40,000 × 1.25 = $50,000. Selling gave up the recovery.', prefix='$', d=2))
L.independent(num('overconfidence', 'Someone puts 70% of $20,000 into one company\'s shares. How many dollars is that?', '20000 * 0.7', '$20,000 × 70% = $14,000, a very concentrated bet.', prefix='$', d=2))
L.independent(num('recency-bias', 'A fund returned +30% last year. Someone expects +30% next year. If it actually returns +5%, how many percentage points short are they?', '30 - 5', '30 − 5 = 25 percentage points short.', suffix=' points', d=2))
L.apply('Write your rule', 'Write one rule for what you will do if your investments fall 20%. Share it with someone you trust.', 'Put your **rule** in your phone notes.')
L.recap('Loss aversion, recency bias, overconfidence and herding trip up investors.', 'Panic selling and chasing trends lock in poor timing.', 'A written plan and regular investing are the defences.')
L.review(num('loss-aversion', 'A $20,000 balance falls 20%. What is it worth?', '20000 * 0.8', '$20,000 × 80% = $16,000.', prefix='$', d=1))
L.review(tf('herd-behaviour', 'True or false: buying because everyone is buying is a sound reason on its own.', False, 'Prices can already be high, and the crowd can turn.'))
L.review(blank('recency-bias', 'Recency bias overweights the ___ past.', ['recent', 'distant'], 0, 'It treats recent events as the trend.'))
L.review(mcq('overconfidence', 'Overconfidence can lead to…', ['Too much money in one idea', ('Better diversification', 'The opposite.'), ('Lower fees', 'Unrelated.')], 0, 'Believing you know more than you do concentrates bets.'))
print(L.write())
