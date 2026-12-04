import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
register_concepts({'debt-early-action': 'Acting early on debt trouble', 'debt-hardship': 'Hardship arrangements', 'debt-free-help': 'Free financial counselling'})
register_terms({'hardship arrangement': 'An agreement with your lender to pause, reduce or stretch repayments for a while because you cannot meet them. Ask early.',
                'financial counsellor': 'A free, independent professional who helps you work out a plan when debts are out of control. The National Debt Helpline connects you to one.'})

L = Lesson('3.8', 'When debt goes wrong', 'Know hardship options and where to get free help (National Debt Helpline)',
           sources=[('National Debt Helpline', 'https://ndh.org.au/'), ('ASIC Moneysmart: Struggling with debt', 'https://moneysmart.gov.au/')])
L.hook(mcq('debt-early-action', 'You can see you will miss next month\'s loan repayment. What is the **best first step**?',
           ['Contact the lender before the due date and explain', ('Wait and see if it sorts itself out', 'Missed payments add fees and damage your credit report.'), ('Ignore their letters', 'Silence usually makes things worse.')], 0,
           'Lenders have hardship options, but they work best when you ask before you fall behind.'))
L.tryit(tf('debt-free-help', 'True or false: the National Debt Helpline gives free, confidential help from a [[financial counsellor]].', True,
           'Call {{ndhPhone}}. The service is free and confidential, and you do not need to be in crisis to use it.'))
L.core('Warning signs', 'Watch for: using a card to pay bills, borrowing to cover other debts, skipping meals or bills to make payments, ignoring letters, or lying awake about money. Spotting these early means more options and less damage. Everyone has a bad stretch sometimes.',
       v_steps('Paying bills with credit', 'Borrowing to cover other debts', 'Dodging calls and letters'))
L.core('Ask for hardship help', 'Lenders can offer a [[hardship arrangement]]: lower payments, a pause, or a longer term. It is not free, because interest may keep building, but it can stop a crisis. Explain your situation, keep records, and get the new terms in writing.',
       v_steps('Contact the lender early', 'Explain what changed', 'Agree new terms **in writing**'))
L.core('Free, independent help', 'Call the National Debt Helpline on {{ndhPhone}}: free and confidential. A counsellor can look at all your debts, talk to lenders for you, and help you plan. Be wary of anyone who charges upfront fees to "fix" your debts. Free help exists.',
       v_stat('{{ndhPhone}}', 'National Debt Helpline: free and confidential'))
L.example('Worked example: Sam\'s hardship request', 'Sam lost shifts and can\'t afford his **$400** monthly car loan. He asks his lender for hardship help and agrees **$250** a month for 6 months.',
          v_steps('Saves $400 − $250 = **$150** a month', 'Over 6 months: **$900** of breathing room', 'Debt lasts longer, so interest may rise'))
L.guided(num('debt-hardship', 'Sam\'s repayment drops from $400 to $250 a month. How much does he free up each month?', '400 - 250', '$400 − $250 = $150.', prefix='$', hint='Old payment minus new payment.'))
L.guided(num('debt-hardship', 'Over 6 months, how much cash does that free up in total?', '150 * 6', '$150 × 6 = $900.', prefix='$', hint='Monthly saving × months.'))
L.guided(mcq('debt-free-help', 'A firm offers to "erase your debts" for a big upfront fee. What is the safest response?', ['Call the free National Debt Helpline first', ('Pay the fee quickly', 'Upfront fees are a warning sign.'), ('Give them your online banking login', 'Never share logins.')], 0, 'Free, independent help exists, so you never need to pay upfront for it.', hint='Where is free help?'))
L.guided(sort('debt-early-action', 'Sort each into a good first move or a risky one when you are behind.', ('Good move', 'Risky move'),
              [('Call the lender early', 0), ('Ring the free helpline', 0), ('Write a priority list of bills', 0), ('Ignore their letters', 1), ('Borrow from a payday lender', 1)],
              'Early contact and free advice protect you. Ignoring letters or borrowing at high cost deepens trouble.', hint='Which choices open options, and which close them?'))
L.independent(num('debt-hardship', 'A lender cuts Jess\'s $520 repayment to $300 for 4 months. How much does she free up in total?', '(520 - 300) * 4', '$220 a month × 4 = $880.', prefix='$', d=2))
L.independent(num('debt-early-action', 'Jess\'s income is $3,100 a month and essentials (rent, food, bills) take $2,400. How much is left for debts?', '3100 - 2400', '$3,100 − $2,400 = $700 to share between debts.', prefix='$', d=2))
L.independent(num('debt-early-action', 'Her debt repayments add up to $950 a month. By how much is she short of the $700 available?', '950 - 700', '$950 − $700 = $250 short, which is why she should call her lenders now.', prefix='$', d=2))
L.apply('Know the number', 'Save the National Debt Helpline number in your phone today, even if you never need it. Tell a friend or family member it exists.', 'Add **{{ndhPhone}}** to your contacts.')
L.recap('Act early: call lenders before you miss a payment.', 'Hardship arrangements can pause or reduce repayments.', 'Free, confidential help: National Debt Helpline.')
L.review(num('debt-hardship', 'A lender cuts $300 repayments to $200 for 6 months. Total freed?', '(300 - 200) * 6', '$100 × 6 = $600.', prefix='$', d=1))
L.review(tf('debt-early-action', 'True or false: ignoring lender letters tends to make debt trouble smaller.', False, 'Silence adds fees and removes options. Early contact keeps choices open.'))
L.review(mcq('debt-free-help', 'Who offers free, confidential counselling for debt problems?', ['The National Debt Helpline', ('A payday lender', 'They charge high fees.'), ('A random online ad', 'Upfront fees are a warning sign.')], 0, 'The helpline is free and confidential.'))
L.review(blank('debt-hardship', 'Get any new repayment terms in ___.', ['writing', 'secret'], 0, 'Written terms protect you if there is a dispute.'))
print(L.write())
