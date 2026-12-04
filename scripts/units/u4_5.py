import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
register_concepts({'tax-return-purpose': 'What a tax return does', 'refund-or-bill': 'Refund or tax bill', 'lodging-steps': 'Steps to lodge'})
register_terms({'tax return': 'A yearly form that adds up your income and deductions, works out your tax and compares it with tax already withheld.',
                'pre-fill': 'Information from employers, banks and others that the ATO places in your return for you to check.'})

L = Lesson('4.5', 'Lodging a tax return', 'Walk through myTax, pre-fill, the 31 October deadline and refunds vs debts',
           sources=[('ATO: Lodge your tax return', 'https://www.ato.gov.au/'), ('ASIC Moneysmart: Tax', 'https://moneysmart.gov.au/')])
L.hook(mcq('tax-return-purpose', 'Tax is withheld from your pay all year. What does your [[tax return]] do at the end?',
           ['Squares up what you owe against what was withheld', ('Charges tax again from scratch', 'The tax withheld counts towards your bill.'), ('Does nothing if you have one job', 'Most people still need to lodge.')], 0,
           'Withholding is an estimate. The return works out the real tax and settles the difference, as a refund or a bill.'))
L.tryit(tf('refund-or-bill', 'True or false: a big tax refund means you were given a bonus.', False,
           'A refund is your own money coming back because more tax was withheld than you owed. It is not extra income.'))
L.core('Tax paid vs tax owed', 'Through the year your employer withholds tax for you. At year end your return works out the tax you **really owe** from your income and deductions. Withheld more than owed? You get a **refund**. Withheld less? You get a **tax bill**.',
       v_steps('Tax owed − tax withheld', 'Negative = **refund**', 'Positive = **bill to pay**'))
L.core('How to lodge', 'Most people lodge through myTax in myGov. The ATO [[pre-fill]]s much of your return with income from employers and banks. Check each line, add your deductions with records, and lodge. If you lodge yourself, the usual deadline is **{{taxReturnDeadline}}**.',
       v_steps('Open myTax in myGov', 'Check the pre-filled details', 'Add deductions you can prove', 'Lodge by {{taxReturnDeadline}}'))
L.core('Check before you lodge', 'Pre-fill is usually right, but not always complete. Wait until your employer has finalised your income statement, and check interest, dividends and side income. Late lodging can bring penalties, and a refund cannot arrive until you lodge.',
       v_stat('{{taxReturnDeadline}}', 'usual deadline if you lodge your own return'))
L.example('Worked example: Noah\'s return', 'Noah, a retail worker, had **$9,000** of tax withheld during the year. His return works out that he really owes **$8,200**.',
          v_steps('Withheld: **$9,000**', 'Owed: **$8,200**', 'Refund: $9,000 − $8,200 = **$800**'))
L.guided(num('refund-or-bill', 'Tax owed $8,200, tax withheld $9,000. What is the refund?', '9000 - 8200', '$9,000 − $8,200 = $800 back to Noah.', prefix='$', hint='Withheld minus owed.'))
L.guided(num('refund-or-bill', 'Ana owes $6,500 but only $5,900 was withheld. How much is her bill?', '6500 - 5900', '$6,500 − $5,900 = $600 to pay.', prefix='$', hint='Owed minus withheld.'))
L.guided(order('lodging-steps', 'Put the steps of lodging online in order.', ['Open myTax in myGov', 'Check the pre-filled details', 'Add deductions with records', 'Lodge and keep a copy'], 'Start in myTax, check pre-fill, add what you can prove, then lodge and keep a copy.', hint='Check first, lodge last.'))
L.guided(mcq('lodging-steps', 'What is the usual deadline if you lodge your own return?', ['{{taxReturnDeadline}}', ('1 January', 'That is not the usual date.'), ('15 July', 'Too early; employers are still finalising.')], 0, 'Lodge your own return by {{taxReturnDeadline}}, unless you use a registered agent.', hint='The date is in this lesson.'))
L.independent(num('refund-or-bill', 'Tax withheld $4,100, tax owed $3,650. Refund?', '4100 - 3650', '$4,100 − $3,650 = $450.', prefix='$'))
L.independent(num('refund-or-bill', 'A part-time worker had $1,200 withheld but owes $1,500. What is the bill?', '1500 - 1200', '$1,500 − $1,200 = $300.', prefix='$', d=2))
L.independent(num('refund-or-bill', 'Noah\'s $800 refund as a percentage of the $9,000 withheld, to one decimal?', '800 / 9000 * 100', '$800 ÷ $9,000 = 8.9%. Too much was taken during the year.', suffix='%', tol=0.1, d=3))
L.apply('Pick a lodging week', 'Choose a date soon after 30 June to start your return. Put a reminder in your phone, and note what you need: income statements and receipts.', 'Set the **reminder** now.')
L.recap('A return squares up tax owed against tax withheld.', 'Withheld more than owed means a refund; less means a bill.', 'Lodge by {{taxReturnDeadline}} if you do it yourself.')
L.review(num('refund-or-bill', 'Withheld $2,000, owed $1,700. Refund?', '2000 - 1700', '$2,000 − $1,700 = $300 back.', prefix='$', d=1))
L.review(tf('tax-return-purpose', 'True or false: a refund is extra income you earned.', False, 'It is your own over-withheld tax coming back.'))
L.review(blank('lodging-steps', 'The ATO fills part of your return in using ___.', ['pre-fill', 'guesses'], 0, 'Pre-fill pulls in data from employers and banks.'))
L.review(mcq('refund-or-bill', 'If less tax was withheld than you owe, you get…', ['A tax bill', ('A refund', 'That is when too much was withheld.'), ('Nothing', 'You owe the difference.')], 0, 'The shortfall is a bill.'))
print(L.write())
