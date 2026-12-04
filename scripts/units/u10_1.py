import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('AASB: Australian Accounting Standards', 'https://www.aasb.gov.au/'), ('ASIC: Company financial reports', 'https://asic.gov.au/')]
register_concepts({'accounting-users': 'Who uses accounts', 'accounting-standards': 'What standards do', 'audit': 'What an audit does'})
register_terms({'accounting standards': 'Rules that say how companies must record and report their finances, so reports are comparable. In Australia they are set by the AASB.',
                'audit': 'An independent check by a registered auditor on whether a company\'s accounts give a true and fair view.',
                'financial statements': 'The main reports a company publishes: income statement, balance sheet and cash flow statement.'})

L = Lesson('10.1', 'Why accounting exists', 'Explain who uses accounts and what standards and audits do', sources=SRC)
L.hook(mcq('accounting-users', 'Guess: who reads a company\'s [[financial statements]]?', ['Investors, lenders, managers and regulators', ('Only the accountant', 'Many people rely on them.'), ('Only the tax office', 'Plenty of others read them too.')], 0, 'Lots of people use the same numbers to make decisions.'))
L.tryit(tf('accounting-standards', 'True or false: [[accounting standards]] make different companies\' reports comparable.', True, 'Common rules mean the same event is reported the same way.'))
L.core('The scoreboard', 'Accounts are a company\'s scoreboard. They record what it owns, owes, earns and spends. Managers use them to run the business, lenders to decide whether to lend, and investors to value shares. Without them everyone would be guessing.',
       v_steps('Record transactions', 'Summarise in statements', 'Others make decisions'))
L.core('Standards and audits', '[[Accounting standards]] set the rules for recording and reporting, so two companies are comparable. In Australia the AASB sets them. Large companies also get an [[audit]]: an independent opinion on whether the accounts give a true and fair view.',
       v_compare(('Standards', ['Set the rules', 'AASB']), ('Audit', ['Independent check', 'Opinion in report'])))
L.core('Three statements', 'The [[financial statements]] come in three main reports. The **income statement** shows profit over a period. The **balance sheet** shows what is owned and owed at a date. The **cash flow statement** shows real money moving. Unit 10 covers each.',
       v_stat('Profit, position, cash', 'three views of one business'))
L.example('Worked example: Lena\'s cafe loan', 'Lena asks a bank for a **$50,000** loan to grow her cafe. What will the bank ask for, and why?',
          v_steps('Recent **financial statements**: do profits cover repayments?', 'The **balance sheet**: what does she already owe?', 'Cash flow: is there cash when the instalments fall due?'))
L.guided(num('accounting-users', 'A cafe earns $180,000 and spends $150,000 over a year. Profit?', '180000 - 150000', '$180,000 − $150,000 = $30,000.', prefix='$', hint='Earn minus spend.'))
L.guided(num('accounting-users', 'Profit of $30,000 on $180,000 of revenue. Profit as a percentage of revenue?', '30000 / 180000 * 100', '$30,000 ÷ $180,000 ≈ 16.7%.', suffix='%', tol=0.1, hint='Profit ÷ revenue.'))
L.guided(mcq('audit', 'What does an audit give readers?', ['An independent opinion that the accounts are fair', ('A guarantee of future profit', 'Audits do not predict.')], 0, 'It is an opinion on the accounts, not a forecast.', hint='What is the auditor checking?'))
L.guided(tf('accounting-standards', 'True or false: each company can choose its own accounting rules.', False, 'Standards apply to all, so numbers can be compared.', hint='Think comparable.'))
L.independent(num('accounting-users', 'Revenue $520,000, costs $470,000. Profit?', '520000 - 470000', '$520,000 − $470,000 = $50,000.', prefix='$', d=2))
L.independent(num('accounting-users', 'Profit $50,000 on $520,000 revenue. Margin (1 decimal place)?', '50000 / 520000 * 100', '$50,000 ÷ $520,000 ≈ 9.6%.', suffix='%', tol=0.1, d=2))
L.independent(match('accounting-users', 'Match each user to what they want.', [('Lender', 'Can they repay?'), ('Investor', 'Is it worth owning?'), ('Manager', 'How to run the business'), ('Regulator', 'Are the rules followed?')], 'Each reader asks a different question.', d=1))
L.apply('Find a report', 'Pick an ASX company and find its latest annual report on its website.', 'Write the auditor\'s conclusion in one line.')
L.recap('Accounts are the scoreboard many people rely on.', 'Standards make companies comparable.', 'An audit is an independent opinion.')
L.review(num('accounting-users', 'Revenue $90,000, costs $75,000. Profit?', '90000 - 75000', '$90,000 − $75,000 = $15,000.', prefix='$', d=1))
L.review(tf('audit', 'True or false: an audit guarantees a company will stay profitable.', False, 'It only checks the accounts.'))
L.review(blank('accounting-standards', 'Rules that make reports comparable are accounting ___.', ['standards', 'dividends'], 0, 'Standards.'))
L.review(mcq('accounting-users', 'The income statement shows…', ['Profit over a period', ('Cash at a date', 'That is the balance sheet or cash flow.'), ('Share price', 'No.')], 0, 'Revenue less expenses.'))
print(L.write())
