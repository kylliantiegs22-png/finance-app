import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ATO: Imputation (franking credits)', 'https://www.ato.gov.au/'), ('ASX: Dividends', 'https://www.asx.com.au/')]
register_concepts({'dividends': 'Dividends and yield', 'franking': 'Franking credits', 'gross-up': 'Grossing up a franked dividend'})
register_terms({'franking credit': 'A tax credit attached to a dividend, showing the company already paid tax on those profits. It can reduce your own tax.',
                'franked dividend': 'A dividend that comes with franking credits for tax the company already paid.',
                'dividend yield': 'Annual dividends divided by the share price, as a percentage.'})

L = Lesson('7.3', 'Dividends and franking credits', 'Work out a dividend yield and what a franking credit is worth', sources=SRC)
L.hook(slider('dividends', 'Guess: a $50 share pays **$2** in dividends a year. What is the [[dividend yield]]?', 0, 20, 1, '2 / 50 * 100', 1, '4%. Yield = yearly dividends ÷ share price.', suffix='%'))
L.tryit(tf('dividends', 'True or false: a company must pay a [[dividend]] every year.', False, 'Dividends are a choice by the board and can be cut or skipped.'))
L.core('Dividends and yield', 'A [[dividend]] is a share of profit paid to owners. [[Dividend yield]] shows it against the price: yearly dividends ÷ share price. A higher yield is not always better. A falling share price can push yield up while the business is struggling.',
       v_stat('Yield = dividends ÷ price', 'high yield can signal trouble'))
L.core('Franking credits', 'Australian companies pay {{companyTaxRate}} company tax. A [[franked dividend]] passes that tax paid to you as a [[franking credit]]. It counts toward your own tax bill, so you are not taxed twice on the same profit.',
       v_steps('Company earns profit', 'Pays company tax', 'Pays you a dividend', 'Credit offsets your tax'))
L.core('Grossing up', 'On your tax return a franked dividend is "grossed up": cash plus credit counts as income. Then the credit is subtracted from your tax. If your tax rate is lower than the company rate, you can get money back.',
       v_compare(('Cash dividend', ['What lands in your account']), ('Grossed up', ['Cash + franking credit', 'Taxed, then credit taken off'])))
L.example('Worked example: Sam\'s franked dividend', 'Sam receives a **$70** fully franked dividend. The company tax rate is **30%**. What is the franking credit, and the grossed-up amount?',
          v_steps('Grossed up = $70 ÷ (1 − 0.30) = **$100**', 'Credit = $100 − $70 = **$30**', 'Sam declares $100 and subtracts the $30 credit'))
L.guided(num('dividends', 'A $40 share pays $1.60 a year. Dividend yield?', '1.6 / 40 * 100', '$1.60 ÷ $40 = 4%.', suffix='%', hint='Dividends ÷ price.'))
L.guided(num('gross-up', 'A fully franked cash dividend is $140. Grossed-up amount at 30% company tax?', '140 / (1 - 0.3)', '$140 ÷ 0.70 = $200.', prefix='$', hint='Divide the cash by 0.70.'))
L.guided(num('franking', 'The grossed-up amount is $200 and cash was $140. Franking credit?', '200 - 140', '$200 − $140 = $60.', prefix='$', hint='Difference between the two.'))
L.guided(mcq('franking', 'What does a franking credit show?', ['The company already paid tax on the profit', ('The dividend is guaranteed', 'Dividends are never guaranteed.'), ('The share price will rise', 'It says nothing about price.')], 0, 'It avoids double taxation of company profit.', hint='Think of the 30% company tax.'))
L.independent(num('gross-up', 'Fully franked dividend of $350 cash. Grossed-up amount at 30% company tax?', '350 / (1 - 0.3)', '$350 ÷ 0.70 = $500.', prefix='$', d=2))
L.independent(num('franking', 'Franking credit on that $350 dividend?', '350 / (1 - 0.3) - 350', '$500 − $350 = $150.', prefix='$', d=2))
L.independent(num('dividends', 'Dividends of $3 a year on an $80 share. Yield?', '3 / 80 * 100', '$3 ÷ $80 = 3.75%.', suffix='%', tol=0.01, d=2))
L.apply('Read a dividend statement', 'Find a dividend statement or an example online. Check the cash amount, the franked amount and the franking credit.', 'Write the grossed-up amount.')
L.recap('Yield is yearly dividends divided by price.', 'A franking credit is tax the company already paid.', 'Gross up: cash ÷ 0.70 at the company rate shown.')
L.review(num('dividends', '$2 dividends on a $25 share. Yield?', '2 / 25 * 100', '$2 ÷ $25 = 8%.', suffix='%', d=1))
L.review(tf('dividends', 'True or false: a very high yield is always a good sign.', False, 'It can come from a collapsing price.'))
L.review(num('gross-up', '$210 cash fully franked at 30%. Grossed up?', '210 / 0.7', '$210 ÷ 0.70 = $300.', prefix='$', d=2))
L.review(mcq('franking', 'A franked dividend…', ['Comes with a tax credit', ('Is guaranteed', 'Not guaranteed.'), ('Is tax-free always', 'Still counts as income.')], 0, 'The credit offsets your tax.'))
print(L.write())
