import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
register_concepts({'credit-report': 'Credit reports', 'credit-score-drivers': 'What moves a credit score', 'credit-utilisation': 'Using your limit'})
register_terms({'credit score': 'A number from a credit reporting body that estimates how reliably you repay debts. Lenders use it with your credit report.',
                'credit report': 'A record of your credit accounts, repayments, applications and defaults, held by credit reporting bodies such as Equifax and Experian.'})

L = Lesson('3.5', 'Credit scores and reports', 'Read an Australian credit report and list what raises or lowers your score',
           sources=[('ASIC Moneysmart: Credit scores and reports', 'https://moneysmart.gov.au/'), ('Office of the Australian Information Commissioner: Credit reporting', 'https://www.oaic.gov.au/')])
L.hook(mcq('credit-score-drivers', 'Which habit does the most damage to a [[credit score]] over time?',
           ['Often missing repayments or defaulting on a debt', ('Having a bank account', 'Normal accounts do not hurt your score.'), ('Checking your own score', 'Checking your own report is safe and does not count against you.')], 0,
           'Late and missed payments, and defaults, are the biggest negatives. Lenders care most whether you repay as agreed.'))
L.tryit(tf('credit-report', 'True or false: you can ask for a free copy of your [[credit report]] from the credit reporting bodies.', True,
           'In Australia you have a right to a free report, which is the best way to spot mistakes or fraud early.'))
L.core('What a credit report holds', 'A credit report lists your credit accounts (cards, loans, pay-later plans in some cases), your recent repayment history, the credit applications you made, and any defaults or court actions. Lenders read it to decide whether to lend to you, and on what terms.',
       v_steps('Accounts and limits', 'Repayment history', 'Applications (enquiries)', 'Defaults and court judgments'))
L.core('What raises or lowers a score', 'Paying on time, keeping balances well under limits and applying for credit only when needed all help. Late payments, defaults, maxed-out cards and many applications in a short time hurt. Each application leaves a mark, so shopping around by applying everywhere costs you.',
       v_compare(('Helps', ['On-time repayments', 'Low balances']), ('Hurts', ['Missed payments', 'Many applications'])))
L.core('Check it and fix errors', 'Mistakes happen: a wrong default, an account that isn\'t yours, or identity theft. Request your report from each credit reporting body, check every line, and ask the lender or the body to correct errors. Fixing a wrong default can unlock better rates.',
       v_steps('Request your report', 'Check each line', 'Dispute errors in writing'))
L.example('Worked example: Kai\'s limit', 'Kai, a young professional, has a card with a **$5,000** limit and a balance of **$1,500**. He also has 22 of his last 24 repayments on time.',
          v_steps('Using $1,500 ÷ $5,000 = **30%** of his limit', 'On time: 22 ÷ 24 = **91.7%**', 'Aim: lower balance, fix the two late ones'))
L.guided(num('credit-utilisation', 'A card has a $5,000 limit and a $1,500 balance. What percentage of the limit is used?', '1500 / 5000 * 100', '$1,500 ÷ $5,000 = 30%.', suffix='%', hint='Balance ÷ limit × 100.'))
L.guided(sort('credit-score-drivers', 'Sort each habit by its effect on a credit score.', ('Helps', 'Hurts'),
              [('Paying every bill on time', 0), ('Keeping card balances low', 0), ('Missing repayments', 1), ('Applying for many cards at once', 1), ('Letting a debt go to default', 1)],
              'Reliability and low use help your score. Missed payments, defaults and many applications hurt it.', hint='Does a lender see this as reliable or risky?'))
L.guided(mcq('credit-report', 'You find a default on your report that you don\'t recognise. What first?', ['Ask the lender or credit reporting body to investigate and correct it', ('Ignore it, it will vanish', 'Errors can linger and hurt your applications.'), ('Pay it without checking', 'You could be paying a debt that is not yours.')], 0,
             'Dispute errors early and in writing so they can be corrected.', hint='Check it is really yours first.'))
L.guided(tf('credit-score-drivers', 'True or false: applying for lots of credit in a short time can lower your score.', True, 'Each application is recorded. Many in a short time can signal financial stress to lenders.', hint='Think of what many applications look like to a lender.'))
L.independent(num('credit-report', 'Kai made 22 of his last 24 repayments on time. What percentage were on time, to one decimal?', '22 / 24 * 100', '22 ÷ 24 = 91.7%.', suffix='%', tol=0.1, d=2))
L.independent(num('credit-utilisation', 'A $4,000 limit has a $2,800 balance. What percentage of the limit is used?', '2800 / 4000 * 100', '$2,800 ÷ $4,000 = 70%, a high share lenders may read as stress.', suffix='%', d=2))
L.independent(num('credit-utilisation', 'To get that card down to 30% of a $4,000 limit, how much must be repaid?', '2800 - 4000 * 0.3', '30% of $4,000 = $1,200, so repay $2,800 − $1,200 = $1,600.', prefix='$', d=3))
L.apply('Get your report', 'Look up how to request your free credit report from each credit reporting body. Request one and read every section.', 'Note any **error** or surprise.')
L.recap('A credit report records your accounts, repayments and applications.', 'On-time payments help; missed ones and many applications hurt.', 'Check your report and fix errors early.')
L.review(num('credit-utilisation', '$600 balance on a $2,000 limit is what percent used?', '600 / 2000 * 100', '$600 ÷ $2,000 = 30%.', suffix='%', d=1))
L.review(tf('credit-report', 'True or false: checking your own credit report counts against you.', False, 'Checking your own report is safe. It does not harm your score.'))
L.review(mcq('credit-score-drivers', 'What helps a score most?', ['Paying on time, every time', ('Maxing out cards', 'High use signals stress.'), ('Opening many accounts quickly', 'Many applications hurt.')], 0, 'Reliable repayment is what lenders want to see.'))
L.review(blank('credit-report', 'A credit ___ lists your accounts, repayments and defaults.', ['report', 'budget'], 0, 'The credit report is the record lenders read.'))
print(L.write())
