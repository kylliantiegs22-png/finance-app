import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('RBA: Education', 'https://www.rba.gov.au/education/'), ('RBA: Statistical tables', 'https://www.rba.gov.au/statistics/')]
register_concepts({'bond-yield': 'Bond yield and price', 'rates-and-prices': 'Rates and asset prices', 'yield-curve': 'The yield curve', 'macro-markets': 'How macro news moves markets'})
register_terms({'yield curve': 'A line showing bond yields across different maturities. A normal curve slopes up; an inverted curve slopes down and has often signalled slowdowns.',
                'discount rate': 'The rate used to turn future money into today\'s value. Higher rates make future cash flows worth less today.',
                'bond yield': 'The annual return you would earn on a bond at its current price. It moves opposite to the bond price.'})

L = Lesson('9.8', 'How macro moves markets', 'Link rates, inflation and growth to share and bond prices, including the yield curve', sources=SRC)
L.hook(mcq('rates-and-prices', 'Guess: rates rise sharply. What tends to happen to bond prices?', ['They fall', ('They rise', 'Existing bonds pay less than new ones, so they lose value.')], 0, 'Existing bonds become less attractive.'))
L.tryit(tf('rates-and-prices', 'True or false: higher interest rates tend to lower the value of future company profits today.', True, 'A higher [[discount rate]] shrinks present values.'))
L.core('Rates and prices', 'Higher rates make borrowing dearer, savings more attractive and future profits worth less today (a higher [[discount rate]]). Share and bond prices often dip when rates rise. When rates fall, they tend to rise. It is a tendency, not a rule.',
       v_compare(('Rates up', ['Bond prices down', 'Shares often dip']), ('Rates down', ['Bond prices up', 'Shares often rise'])))
L.core('Inflation and growth', 'Surprise inflation pushes rate fears and can hurt both shares and bonds. Strong growth helps profits but may bring higher rates. Weak growth hurts profits but may bring cuts. Markets react to surprises versus expectations, not to good or bad news alone.',
       v_steps('Data surprises', 'Rate expectations shift', 'Prices adjust fast'))
L.core('The yield curve', 'The [[yield curve]] plots [[bond yield]] against maturity. Normally it slopes up: longer loans pay more. When short rates exceed long rates the curve "inverts", a pattern that has often come before slowdowns. It is a clue, not a forecast.',
       v_stat('Inverted curve', 'short yields above long yields'))
L.example('Worked example: Leo\'s bond', 'Leo holds a **$1,000** bond paying **4%** ($40 a year). New bonds now pay **5%**. If buyers want a 5% yield, what is the bond worth roughly?',
          v_steps('$40 ÷ 5% = **$800**', 'The price fell to about $800', 'Yield rose to 5%, price fell 20%'))
L.guided(num('bond-yield', 'A bond pays $60 a year. The market yield is 4%. Fair price (nearest dollar)?', '60 / 0.04', '$60 ÷ 0.04 = $1,500.', prefix='$', hint='Coupon ÷ yield.'))
L.guided(num('bond-yield', 'Same bond, market yield rises to 6%. New fair price?', '60 / 0.06', '$60 ÷ 0.06 = $1,000.', prefix='$', hint='Same method, higher yield.'))
L.guided(mcq('yield-curve', 'Short-term yields are above long-term yields. The curve is…', ['Inverted', ('Normal', 'Normal slopes upward.')], 0, 'That shape is called inverted.', hint='Which is higher?'))
L.guided(tf('macro-markets', 'True or false: markets react to the news itself, not to how it compares with expectations.', False, 'Surprises versus expectations move prices.', hint='Expected news is already priced in.'))
L.independent(num('bond-yield', 'A bond pays $30 a year. Market yield 3%. Fair price?', '30 / 0.03', '$30 ÷ 0.03 = $1,000.', prefix='$', d=2))
L.independent(num('bond-yield', 'Same bond when yield rises to 5%. New fair price?', '30 / 0.05', '$30 ÷ 0.05 = $600.', prefix='$', d=2))
L.independent(sort('rates-and-prices', 'Tends to lift or lower bond prices?', ['Lifts bond prices', 'Lowers bond prices'], [('Rate cuts', 0), ('Falling inflation', 0), ('Rate rises', 1), ('Surprise inflation', 1)], 'Bond prices move opposite to yields.', d=2))
L.apply('Watch a headline', 'Find a news item about a rate decision or CPI release. Note what the market expected.', 'Write whether it was a surprise.')
L.recap('Higher rates tend to lower share and bond prices.', 'Markets react to surprises.', 'An inverted curve is a warning clue.')
L.review(num('bond-yield', '$50 coupon, market yield 5%. Fair price?', '50 / 0.05', '$50 ÷ 0.05 = $1,000.', prefix='$', d=1))
L.review(tf('yield-curve', 'True or false: an inverted curve has often come before slowdowns.', True, 'A clue, not a forecast.'))
L.review(blank('rates-and-prices', 'When rates rise, bond prices tend to ___.', ['fall', 'rise'], 0, 'Bond prices fall.'))
L.review(mcq('macro-markets', 'Which moves prices most?', ['News that differs from expectations', ('Expected news', 'Already priced in.'), ('Old news', 'No.')], 0, 'Surprises matter.'))
print(L.write())
