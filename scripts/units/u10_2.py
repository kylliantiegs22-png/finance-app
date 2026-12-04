import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('AASB: Conceptual Framework', 'https://www.aasb.gov.au/'), ('CPA Australia: Accounting basics', 'https://www.cpaaustralia.com.au/')]
register_concepts({'acct-equation': 'Assets = liabilities + equity', 'transactions': 'Recording transactions', 'balance-check': 'Keeping the equation balanced'})
register_terms({'asset': 'Something a business owns that has value, such as cash, stock, equipment or money customers owe.',
                'liability': 'Something a business owes, such as loans, bills to pay or tax owing.',
                'equity': 'What is left for owners after liabilities are taken from assets.'})

L = Lesson('10.2', 'The accounting equation', 'Apply assets = liabilities + equity to simple transactions', sources=SRC)
L.hook(slider('acct-equation', 'Guess: a business has **$80,000** of assets and **$50,000** of liabilities. What is the owners\' equity?', 0, 100000, 5000, '80000 - 50000', 5000, '$30,000: assets minus liabilities.', prefix='$'))
L.tryit(tf('acct-equation', 'True or false: assets always equal liabilities plus equity.', True, 'Every dollar owned is funded by borrowing or by owners.'))
L.core('The equation', 'Assets = liabilities + equity. An [[asset]] is something the business owns. A [[liability]] is something it owes. [[Equity]] is what is left for the owners. The two sides always balance, because every asset is funded by debt or by owners.',
       v_steps('Assets: what it owns', '= Liabilities: what it owes', '+ Equity: what the owners hold'))
L.core('Every transaction balances', 'Each transaction changes the equation but keeps it balanced. Borrow $10,000 cash: assets up $10,000, liabilities up $10,000. Owners put in $5,000: assets up, equity up. Buy equipment with cash: one asset swaps for another.',
       v_compare(('Borrow $10,000', ['Assets +$10,000', 'Liabilities +$10,000']), ('Owner adds $5,000', ['Assets +$5,000', 'Equity +$5,000'])))
L.core('Profit grows equity', 'Earning a profit adds to equity, while a loss reduces it. If the business keeps $20,000 profit, equity rises by $20,000 and assets (often cash) rise too. Dividends paid out reduce equity.',
       v_stat('Profit ↑ equity', 'losses and dividends reduce it'))
L.example('Worked example: Mo\'s mower business', 'Mo starts with **$5,000** of his own cash. He borrows **$3,000**, then buys a **$4,000** mower with cash. What are his assets, liabilities and equity?',
          v_steps('Start: assets **$5,000** = equity **$5,000**', 'Borrow $3,000: assets **$8,000** = liabilities $3,000 + equity $5,000', 'Buy mower: cash −$4,000, equipment +$4,000 → assets still **$8,000**'))
L.guided(num('acct-equation', 'Assets $120,000, liabilities $70,000. Equity?', '120000 - 70000', '$120,000 − $70,000 = $50,000.', prefix='$', hint='Assets minus liabilities.'))
L.guided(num('acct-equation', 'Liabilities $40,000, equity $65,000. Total assets?', '40000 + 65000', '$40,000 + $65,000 = $105,000.', prefix='$', hint='Add them.'))
L.guided(num('transactions', 'A business with $60,000 of assets borrows $15,000 cash. New total assets?', '60000 + 15000', '$60,000 + $15,000 = $75,000.', prefix='$', hint='Cash comes in.'))
L.guided(mcq('transactions', 'A business buys $2,000 of equipment with cash. What happens to total assets?', ['No change: one asset swaps for another', ('They rise by $2,000', 'Cash falls by the same amount.')], 0, 'Equipment up, cash down.', hint='What did it pay with?'))
L.independent(num('acct-equation', 'Assets $250,000, liabilities $180,000. Equity?', '250000 - 180000', '$250,000 − $180,000 = $70,000.', prefix='$', d=2))
L.independent(num('transactions', 'Equity $30,000 and a $12,000 profit is kept. New equity?', '30000 + 12000', '$30,000 + $12,000 = $42,000.', prefix='$', d=2))
L.independent(sort('acct-equation', 'Asset, liability or equity?', ['Owned / owed', 'Owners\' share'], [('Cash in the bank', 0), ('Bank loan', 0), ('Owner contributions', 1), ('Retained profit', 1)], 'Assets and liabilities are owned/owed. Equity is owners\' share.', d=1))
L.apply('Do your own', 'List what you own and owe. Subtract.', 'Write your personal equity.')
L.recap('Assets = liabilities + equity.', 'Every transaction keeps both sides in balance.', 'Profit raises equity; losses lower it.')
L.review(num('acct-equation', 'Assets $90,000, liabilities $55,000. Equity?', '90000 - 55000', '$90,000 − $55,000 = $35,000.', prefix='$', d=1))
L.review(tf('acct-equation', 'True or false: a loan received is a liability.', True, 'It must be repaid.'))
L.review(blank('acct-equation', 'What is left for owners is called ___.', ['equity', 'revenue'], 0, 'Equity is what is left for the owners.'))
L.review(mcq('transactions', 'A profit kept in the business…', ['Raises equity', ('Lowers equity', 'It adds to it.'), ('Does not change', 'It does.')], 0, 'Profit adds to equity.'))
print(L.write())
