import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASIC Moneysmart: Investment risk', 'https://moneysmart.gov.au/'), ('Khan Academy: Stocks and bonds', 'https://www.khanacademy.org/economics-finance-domain/core-finance')]
register_concepts({'volatility': 'Volatility', 'drawdown': 'Drawdown', 'sequencing-risk': 'Sequencing risk'})
register_terms({'volatility': 'How much and how fast an investment\'s value moves up and down. Bigger swings mean higher volatility.',
                'drawdown': 'The fall from a peak value to a later low, usually as a percentage of the peak.',
                'sequencing risk': 'The danger that poor returns arrive just as you start taking money out, so losses bite harder and recovery is slower.'})

L = Lesson('6.3', 'Measuring risk', 'Explain volatility, drawdown and sequencing risk in plain terms', sources=SRC)
L.hook(slider('drawdown', 'Guess: an investment peaks at **$100,000** then falls to **$70,000**. What is the [[drawdown]]?', 0, 60, 5, '(100000 - 70000) / 100000 * 100', 5,
              '30%. Drawdown is the fall from the peak, measured against the peak.', suffix='%'))
L.tryit(tf('volatility', 'True or false: higher [[volatility]] means an investment moves up and down by larger amounts.', True,
           'Volatility is about the size of the swings, not the direction. It is the most common way to describe risk.'))
L.core('Volatility: the size of the swings', 'Volatility describes how widely returns bounce around their average. Cash barely moves. Shares can gain 20% one year and lose 15% the next. Higher volatility is not bad on its own: it is the price of higher expected returns, and why time horizon matters.',
       v_compare(('Low volatility', ['Small swings', 'Cash, short-term bonds']), ('High volatility', ['Large swings', 'Shares'])))
L.core('Drawdown: how far it fell', '[[drawdown]] is the fall from a peak to a low, divided by the peak. A fall of 30% needs a **43%** rise to get back. Drawdowns show what a bad stretch feels like, so ask whether you could sit through one without selling.',
       v_steps('(Peak − low) ÷ peak', '$100,000 → $70,000 = **30%** drawdown', 'Recovery needs 30 ÷ 70 = **43%**'))
L.core('Sequencing risk', '[[sequencing risk]] bites when you withdraw money. Two people can have the same average return, but if poor years come **first** while you are taking income, the balance shrinks faster and recovers less. It matters most near and in retirement.',
       v_stat('Same average, different ending', 'the order of returns matters when you withdraw'))
L.example('Worked example: Kai\'s retirement', 'Kai has **$500,000** and withdraws **$30,000** at the start of each year. Two years of returns: −20% and +10%. Order changes everything.',
          v_steps('Bad year first: ends **$380,600**', 'Good year first: ends **$389,600**', 'Same returns, **$9,000** difference'))
L.guided(num('drawdown', 'A fund falls from $50,000 to $40,000. What is the drawdown?', '(50000 - 40000) / 50000 * 100', '$10,000 ÷ $50,000 = 20%.', suffix='%', hint='Fall ÷ peak.'))
L.guided(num('drawdown', 'What percentage rise is needed to get back from a 20% fall? (Nearest whole number.)', '(1 / 0.8 - 1) * 100', '$40,000 must grow $10,000, which is 25%.', suffix='%', tol=1, d=2, hint='Gain measured from the lower value.'))
L.guided(mcq('sequencing-risk', 'When does sequencing risk matter most?', ['When you are withdrawing from your investments', ('When you are only adding money', 'Bad early years can even help you buy more cheaply.'), ('Never', 'It is a real risk for retirees.')], 0, 'Withdrawals during a downturn lock in losses.', hint='Who takes money out?'))
L.guided(sort('volatility', 'Sort by expected volatility.', ('Lower volatility', 'Higher volatility'), [('Savings account', 0), ('Short-term deposit', 0), ('Share-market fund', 1), ('A single company\'s shares', 1)], 'Cash-like assets move little. Shares move a lot, and one company moves more than a spread of companies.', hint='Which ones swing more?'))
L.independent(num('drawdown', 'A portfolio peaks at $240,000 and drops to $180,000. Drawdown?', '(240000 - 180000) / 240000 * 100', '$60,000 ÷ $240,000 = 25%.', suffix='%', d=2))
L.independent(num('drawdown', 'From the $180,000 low, what percentage gain returns it to $240,000, to the nearest whole number?', '(240000 / 180000 - 1) * 100', '$60,000 ÷ $180,000 = 33%.', suffix='%', tol=1, d=3))
L.independent(num('sequencing-risk', 'Kai\'s bad-year-first ending is $380,600 and good-year-first is $389,600. What is the difference?', '389600 - 380600', '$389,600 − $380,600 = $9,000.', prefix='$', d=2))
L.apply('Imagine a fall', 'Take your investments or super balance. Picture it 30% lower. Write down what you would do, and what you would not do.', 'Write your **rule** for a market fall.')
L.recap('Volatility is the size of the swings.', 'Drawdown is the fall from a peak, and recovery needs a bigger gain.', 'Sequencing risk bites when you withdraw during bad years.')
L.review(num('drawdown', 'Peak $10,000, low $8,500. Drawdown?', '(10000 - 8500) / 10000 * 100', '$1,500 ÷ $10,000 = 15%.', suffix='%', d=1))
L.review(tf('sequencing-risk', 'True or false: with withdrawals, the order of returns can change your final balance even if the average is the same.', True, 'Early losses reduce the base that later gains work on.'))
L.review(blank('volatility', 'Higher volatility means ___ swings.', ['larger', 'smaller'], 0, 'Volatility measures the size of the swings.'))
L.review(mcq('drawdown', 'Drawdown is measured from…', ['The peak', ('The start date', 'It uses the highest value.'), ('Zero', 'It compares to the peak.')], 0, 'The fall is measured against the peak value.'))
print(L.write())
