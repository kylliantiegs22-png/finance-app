import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASIC Moneysmart: Diversification', 'https://moneysmart.gov.au/'), ('MIT OpenCourseWare 15.401 Finance Theory I', 'https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/')]
register_concepts({'diversification': 'Diversification', 'portfolio-return': 'Return of a mix', 'concentration-risk': 'Concentration risk'})
register_terms({'diversification': 'Spreading money across different investments so that one bad result does not sink the whole portfolio.',
                'portfolio': 'Your whole collection of investments, treated as one.'})

L = Lesson('6.4', 'Diversification', 'Show how combining assets lowers risk without equally lowering return', sources=SRC)
L.hook(slider('concentration-risk', 'Guess: you split **$10,000** equally across **10 companies**. One falls 50%. What percentage of your whole [[portfolio]] is lost?', 0, 30, 1, '50 / 10', 1,
              '5%. A single failure hurts far less when your money is spread. All in one company, the same fall would cost 50%.', suffix='%'))
L.tryit(tf('diversification', 'True or false: [[diversification]] removes all investment risk.', False,
           'It reduces the risk that one bad result sinks you, but markets as a whole can still fall.'))
L.core('Don\'t rely on one thing', 'Different investments rise and fall at different times. Holding several means one stumbling does not drag everything down. The aim is a smoother ride, with similar average returns, which makes it easier to stay invested through bad years.',
       v_compare(('One holding', ['One failure hurts a lot']), ('Many holdings', ['One failure is a small part'])))
L.core('How the maths helps', 'A portfolio\'s return is the weighted average of its holdings, but its swings are usually **smaller**, because holdings do not all fall together. That is the benefit: lower risk without a matching drop in return.',
       v_steps('Return = weighted average of returns', 'Swings partly cancel out', 'Lower risk, similar return'))
L.core('Spread in several ways', 'Spread across asset classes (shares, bonds, property, cash), across many companies, across industries and across countries. A broad fund does much of this in one purchase. Diversification cannot protect against a market-wide crash.',
       v_steps('Across asset classes', 'Across companies and industries', 'Across countries'))
L.example('Worked example: Aaliyah\'s mix', 'Aaliyah splits money half-half between Fund A and Fund B. Year 1: A +20%, B −5%. Year 2: A −10%, B +12%. Her mix swings far less than A on its own.',
          v_steps('Year 1: (20 + −5) ÷ 2 = **+7.5%**', 'Year 2: (−10 + 12) ÷ 2 = **+1%**', 'A alone swung +20% to −10%'))
L.guided(num('portfolio-return', 'Half in A (+20%) and half in B (−5%). Portfolio return?', '(20 + (-5)) / 2', '(20 − 5) ÷ 2 = +7.5%.', suffix='%', hint='Average the two, since each is half.'))
L.guided(num('portfolio-return', 'Year 2: A −10%, B +12%, half each. Portfolio return?', '(-10 + 12) / 2', '(−10 + 12) ÷ 2 = +1%.', suffix='%', hint='Average the two.'))
L.guided(mcq('diversification', 'What does diversification NOT protect against?', ['A fall across the whole market', ('One company failing', 'That is exactly what it helps with.'), ('One industry struggling', 'Spread across industries helps.')], 0, 'When everything falls together, diversification cannot save you.', hint='Think of a broad crash.'))
L.guided(sort('diversification', 'Sort each as spreading risk or concentrating it.', ('Spreads risk', 'Concentrates risk'), [('A broad index fund', 0), ('Shares in many industries', 0), ('All savings in one company', 1), ('Only one country\'s stocks', 1)], 'Spreading across many holdings reduces single-name risk. Putting it all in one place concentrates it.', hint='How many eggs, how many baskets?'))
L.independent(num('portfolio-return', '60% in A (+10%) and 40% in B (+5%). Portfolio return?', '0.6 * 10 + 0.4 * 5', '0.6 × 10 + 0.4 × 5 = 8%.', suffix='%', d=2))
L.independent(num('concentration-risk', 'You hold $20,000 split equally across 8 companies. One falls 40%. How many dollars do you lose?', '20000 / 8 * 0.4', '$2,500 per company × 40% = $1,000.', prefix='$', d=2))
L.independent(num('concentration-risk', 'That $1,000 loss is what percentage of the $20,000?', '1000 / 20000 * 100', '$1,000 ÷ $20,000 = 5%.', suffix='%', d=2))
L.apply('Check concentration', 'Look at what you hold. Is any single company, or one industry, a large share of your investments?', 'Write the **biggest** holding and its share.')
L.recap('Spreading money across holdings reduces one-off damage.', 'Mix return is the weighted average; swings are usually smaller.', 'Diversification cannot stop a market-wide fall.')
L.review(num('portfolio-return', '50% in A (+8%) and 50% in B (+4%). Portfolio return?', '0.5 * 8 + 0.5 * 4', '0.5 × 8 + 0.5 × 4 = 6%.', suffix='%', d=1))
L.review(tf('concentration-risk', 'True or false: putting everything in one company is the most concentrated approach.', True, 'One failure then hits your whole portfolio.'))
L.review(blank('diversification', 'Spreading your money around is called ___.', ['diversification', 'compounding'], 0, 'Diversification spreads risk.'))
L.review(mcq('diversification', 'A broad fund helps because it…', ['Holds many investments at once', ('Guarantees profit', 'No guarantees.'), ('Avoids all fees', 'Fees still apply.')], 0, 'It spreads your money across many holdings.'))
print(L.write())
