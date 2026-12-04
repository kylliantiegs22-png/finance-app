import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
register_concepts({'card-interest-free': 'Interest-free period', 'card-minimum': 'Minimum repayments', 'card-payoff-time': 'How long a balance takes to clear'})
register_terms({'interest-free period': 'The days between a purchase and the due date when no interest is charged on card purchases, usually only if you pay the whole statement balance.',
                'minimum repayment': 'The smallest amount a card issuer lets you pay each month. Paying only this keeps you in debt for years.'})

L = Lesson('3.2', 'Credit cards', 'Explain interest-free periods, minimum repayments and how long a balance takes to clear',
           sources=[('ASIC Moneysmart: Credit cards', 'https://moneysmart.gov.au/'), ('ASIC Moneysmart: Credit card calculator', 'https://moneysmart.gov.au/')])
L.hook(slider('card-payoff-time', 'Guess: you owe **$3,000** on a card at 20% a year and pay **$60 a month**, adding nothing new. How many **years** until it is gone?', 0, 15, 1, '108 / 12', 2,
              'About 9 years, and roughly $3,500 of interest on top of the $3,000. Small repayments barely beat the interest each month.', suffix=' years'))
L.tryit(tf('card-interest-free', 'True or false: a card\'s [[interest-free period]] usually only works if you pay the whole statement balance by the due date.', True,
           'Pay in full and on time and purchases cost no interest. Carry a balance and you usually lose the interest-free days.'))
L.core('The interest-free period', 'Pay the **full** statement balance by the due date and purchases cost no interest. Pay only part and interest usually runs from the purchase date. Cash advances typically charge interest from day one.',
       v_steps('Full balance on time → **$0 interest**', 'Part payment → interest charged', 'Cash advance → interest from day one'))
L.core('Minimum repayments are a trap', 'The [[minimum repayment]] is set low so the card issuer keeps earning interest. Pay only that and a modest balance can take many years to clear, costing far more than you spent. The lower your repayment, the longer the interest runs.',
       v_compare(('$60 a month', ['About 9 years', '≈ $3,500 interest']), ('$150 a month', ['About 2 years', '≈ $680 interest'])))
L.core('How a payment is split', 'Each month interest is charged on what you owe, and your payment covers that first. Only the rest shrinks the debt. At 20%, $3,000 costs about $50 a month, so a $60 payment cuts it by just $10.',
       v_steps('$3,000 × 20% ÷ 12 = **$50** interest', '$60 payment → only **$10** off the debt'))
L.example('Worked example: Mia\'s card', 'Mia, a uni student, owes **$3,000** at 20% a year. Compare two repayment choices with no new spending.',
          v_steps('$100 a month: about **3.5 years**, ≈ $1,190 interest', '$200 a month: about **1.5 years**, ≈ $480 interest', 'Doubling the payment cut interest by over half'))
L.guided(num('card-payoff-time', 'A card at 20% a year has a $3,000 balance. About how many dollars of interest are charged in one month?', '3000 * 0.2 / 12', '$3,000 × 20% = $600 a year, ÷ 12 = $50 a month.', prefix='$', hint='Yearly interest first, then split across 12 months.'))
L.guided(num('card-minimum', 'Mia pays $100 that month. How much of it actually reduces what she owes, after the $50 of interest?', '100 - 50', '$100 − $50 = $50 goes off the balance.', prefix='$', hint='Payment minus interest charged.'))
L.guided(mcq('card-interest-free', 'Which habit keeps card purchases interest-free?', ['Paying the full statement balance by the due date', ('Paying the minimum every month', 'Carrying a balance usually costs interest.'), ('Paying whatever is easy', 'Only a full, on-time payment keeps the interest-free period.')], 0,
             'Full payment on time is the way to use a card without paying interest.', hint='What clears the whole bill?'))
L.guided(order('card-payoff-time', 'Order what happens to a card payment each month.', ['Interest is charged on the balance', 'Your payment arrives', 'Interest is covered first', 'The rest reduces the balance'], 'Interest is charged first, your payment covers it, and only what is left cuts the debt.', hint='Interest is always taken before the balance shrinks.'))
L.independent(num('card-payoff-time', 'A $2,400 balance at 15% a year. How many dollars of interest in one month?', '2400 * 0.15 / 12', '$2,400 × 15% ÷ 12 = $30.', prefix='$'))
L.independent(num('card-minimum', 'A $2,000 balance, 18% a year. One month\'s interest is $30. The minimum payment is $40. How many dollars go to the balance?', '40 - 2000 * 0.18 / 12', '$40 − $30 = $10. At that pace the debt barely moves.', prefix='$', d=2))
L.independent(num('card-payoff-time', 'Paying $100 a month instead of $60 on a $3,000 balance saves about how many dollars of interest (≈ $3,504 versus ≈ $1,193)? Nearest hundred.', '3504 - 1193', '$3,504 − $1,193 ≈ $2,311, so about $2,300 saved.', prefix='$', tol=100, d=3))
L.apply('Check your card terms', 'If you have a credit card (or a family member does), find the interest rate, the interest-free period and the minimum repayment on a recent statement.', 'Work out one **month\'s interest** on its balance.')
L.recap('Pay the full balance by the due date for interest-free use.', 'Minimum repayments keep you in debt for years.', 'Interest comes out of your payment first.')
L.review(num('card-payoff-time', 'A $1,200 balance at 24% a year. Interest in one month?', '1200 * 0.24 / 12', '$1,200 × 24% = $288 a year, ÷ 12 = $24.', prefix='$'))
L.review(tf('card-minimum', 'True or false: paying only the minimum repayment is the fastest way to clear a card.', False, 'The minimum is set low. It keeps the debt, and the interest, going for years.'))
L.review(mcq('card-interest-free', 'Interest usually starts from day one on…', ['Cash advances', ('Purchases paid in full by the due date', 'Those stay interest-free.'), ('Nothing, ever', 'Cash advances are charged from the start.')], 0, 'Cash advances typically charge interest immediately.'))
L.review(blank('card-minimum', 'Each payment first covers the ___, then reduces the balance.', ['interest', 'fees only'], 0, 'Interest is taken first, and only the rest cuts the balance.'))
print(L.write())
