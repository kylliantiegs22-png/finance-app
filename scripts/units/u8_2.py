import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('Housing Australia', 'https://www.housingaustralia.gov.au/'), ('ASIC Moneysmart: Saving for a deposit', 'https://moneysmart.gov.au/')]
register_concepts({'deposit-size': 'Deposit size and loan-to-value ratio', 'lmi': 'Lenders mortgage insurance', 'home-schemes': 'Government home buyer schemes'})
register_terms({'lvr': 'Loan-to-value ratio: the loan as a percentage of the property\'s value. A $450,000 loan on a $500,000 home is 90%.',
                'lmi': 'Lenders mortgage insurance: a one-off premium you pay when borrowing above about 80% of the value. It protects the lender, not you.',
                'first home owner grant': 'A one-off Queensland payment for eligible first home buyers of a new home.'})

L = Lesson('8.2', 'Saving a deposit', 'Explain deposit size, LMI and what government schemes do', sources=SRC)
L.hook(slider('deposit-size', 'Guess: you buy a **$600,000** home with a **$60,000** deposit. What percentage is that?', 0, 50, 5, '60000 / 600000 * 100', 2, '10%. Deposit ÷ price.', suffix='%'))
L.tryit(tf('lmi', 'True or false: [[LMI]] protects you if you cannot repay.', False, 'It protects the lender, but you pay the premium.'))
L.core('Deposit and LVR', 'Lenders compare the loan with the home\'s value: the [[LVR]]. A 20% deposit gives an 80% LVR. A smaller deposit means a higher LVR, a bigger loan, higher interest costs and a stricter lender.',
       v_split(('Deposit', 20, 120000), ('Loan', 80, 480000), title='$600,000 home, 20% deposit'))
L.core('Lenders mortgage insurance', 'Borrow above about 80% LVR and a lender will usually charge [[LMI]]. It is a one-off premium, sometimes added to the loan. It protects the lender, not you. It can cost thousands, so ask for a quote before you commit.',
       v_steps('LVR above ~80%', 'Lender asks for LMI', 'You pay the premium', 'Lender is covered'))
L.core('Government schemes and grants', 'Government schemes can help. The Australian Government\'s 5% Deposit Scheme lets eligible first home buyers buy with as little as 5% down without paying LMI. Queensland also has a [[first home owner grant]] for new homes. Eligibility, caps and prices change, so check the official sites.',
       v_stat('Schemes change', 'always check the current rules'))
L.example('Worked example: Ari\'s deposit', 'Ari, a nurse on rotating shifts, wants a **$600,000** home and saves **$1,200** a month. How big is a 20% deposit, and how long to save it?',
          v_steps('20% deposit: $600,000 × 0.20 = **$120,000**', 'Months: $120,000 ÷ $1,200 = **100 months**', '≈ **8.3 years** at that rate'))
L.guided(num('deposit-size', 'A 10% deposit on an $800,000 home. Dollars?', '800000 * 0.1', '10% of $800,000 = $80,000.', prefix='$', hint='Price × 0.10.'))
L.guided(num('deposit-size', 'Loan of $540,000 on a $600,000 home. LVR?', '540000 / 600000 * 100', '$540,000 ÷ $600,000 = 90%.', suffix='%', hint='Loan ÷ value.'))
L.guided(num('deposit-size', 'You save $800 a month toward a $64,000 deposit. Months?', '64000 / 800', '$64,000 ÷ $800 = 80 months.', hint='Target ÷ monthly saving.'))
L.guided(mcq('lmi', 'You borrow at 90% LVR. What will lenders usually ask for?', ['Lenders mortgage insurance', ('A franking credit', 'Not relevant.'), ('A refund', 'Not a thing.')], 0, 'Above about 80% LVR, LMI is likely.', hint='Think about an LVR over 80%.'))
L.independent(num('deposit-size', 'A 20% deposit on a $750,000 home. Dollars?', '750000 * 0.2', '20% of $750,000 = $150,000.', prefix='$', d=2))
L.independent(num('deposit-size', 'Deposit $90,000 on a $900,000 home. LVR?', '(900000 - 90000) / 900000 * 100', 'Loan $810,000 ÷ $900,000 = 90%.', suffix='%', d=2))
L.independent(blank('home-schemes', 'Queensland\'s grant for new homes is the first home owner ___.', ['grant', 'premium'], 0, 'It is a one-off grant for eligible buyers of a new home.'))
L.apply('Set a target', 'Pick a home price and a deposit percentage. Work out the deposit and the months to save it at your savings rate.', 'Write the months.')
L.recap('Deposit ÷ price shows your percentage.', 'LMI usually applies above 80% LVR and protects the lender.', 'Schemes exist, but rules change: check official sites.')
L.review(num('deposit-size', '5% deposit on a $500,000 home. Dollars?', '500000 * 0.05', '5% of $500,000 = $25,000.', prefix='$', d=1))
L.review(tf('lmi', 'True or false: LMI is usually charged above about 80% LVR.', True, 'That is the usual trigger.'))
L.review(blank('deposit-size', 'The loan as a percentage of the home\'s value is the ___.', ['LVR', 'MER'], 0, 'LVR is loan-to-value ratio.'))
L.review(mcq('home-schemes', 'Before relying on a scheme you should…', ['Check the current official rules', ('Assume last year\'s caps', 'They change.'), ('Ask a friend', 'Not an authority.')], 0, 'Caps and eligibility change.'))
print(L.write())
