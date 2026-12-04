import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASIC Moneysmart: Home loans', 'https://moneysmart.gov.au/'), ('RBA: Housing and mortgage rates', 'https://www.rba.gov.au/')]
register_concepts({'loan-types': 'Variable, fixed and split loans', 'offset': 'Offset accounts and redraw', 'repayment': 'Mortgage repayments and interest'})
register_terms({'variable rate': 'A loan rate the lender can change. It usually moves after the RBA changes the cash rate.',
                'fixed rate': 'A loan rate locked for a set period, often one to five years. Breaking it early can cost you.',
                'offset account': 'A transaction account linked to your loan. Its balance is subtracted from the loan when interest is calculated.',
                'redraw': 'Extra repayments you can withdraw again from the loan. Check the conditions and fees.'})

L = Lesson('8.3', 'Mortgages', 'Compare variable, fixed, split, offset and redraw by what each costs and allows', sources=SRC)
L.hook(mcq('loan-types', 'Guess: which type of home loan lets the lender change your rate whenever it likes?', ['Variable', ('Fixed', 'It is locked for the fixed term.')], 0, 'A [[variable rate]] can move, usually with the RBA cash rate.'))
L.tryit(tf('loan-types', 'True or false: a [[fixed rate]] stays the same for the whole loan.', False, 'It is fixed for a set term only, then reverts or you refix.'))
L.core('Variable versus fixed', 'A [[variable rate]] moves with the market and often allows extra repayments and offset accounts. A [[fixed rate]] locks your repayment for a set term, which is certain but may limit extra repayments and cost you if you break it early.',
       v_compare(('Variable', ['Rate can move', 'Flexible']), ('Fixed', ['Rate locked', 'Less flexible'])))
L.core('Split and flexible loans', 'A **split loan** puts part at a fixed rate and part at a variable rate. You get some certainty and some flexibility. There is no best choice: it depends on how much a rate rise would hurt you and how much you want to pay off early.',
       v_split(('Fixed part', 60), ('Variable part', 40), title='Example split'))
L.core('Offset and redraw', 'An [[offset account]] reduces the balance you pay interest on, while your money stays accessible. [[Redraw]] lets you take extra repayments back out. Both cut interest. Check fees, and note that the details differ by lender.',
       v_steps('Loan $500,000', 'Offset balance $50,000', 'Interest charged on $450,000'))
L.example('Worked example: Priya\'s offset', 'Priya owes **$500,000** at **6%** a year. She keeps **$50,000** in her offset. How much interest does she save each year?',
          v_steps('Without offset: $500,000 × 6% = **$30,000**', 'With offset: $450,000 × 6% = **$27,000**', 'Saves **$3,000** a year'))
L.guided(num('repayment', 'A $400,000 loan at 5.5%: interest for a year, ignoring repayments?', '400000 * 0.055', '5.5% of $400,000 = $22,000.', prefix='$', hint='Balance × rate.'))
L.guided(num('offset', '$30,000 in an offset on a $400,000 loan at 5.5%. Interest saved a year?', '30000 * 0.055', '5.5% of $30,000 = $1,650.', prefix='$', hint='Interest on the offset balance.'))
L.guided(mcq('loan-types', 'You want to pay extra without limits and may sell soon. A better fit?', ['Variable', ('Long fixed rate', 'Fixed loans often limit extra repayments and break costs apply.')], 0, 'Variable keeps options open.', hint='Which is more flexible?'))
L.guided(tf('offset', 'True or false: money in an offset account is locked away.', False, 'It stays accessible, like a normal account.', hint='Think of your everyday account.'))
L.independent(num('repayment', 'A $600,000 loan at 6.2%. Interest for a year, ignoring repayments?', '600000 * 0.062', '6.2% of $600,000 = $37,200.', prefix='$', d=2))
L.independent(num('offset', '$80,000 in an offset on a loan at 5.8%. Interest saved a year?', '80000 * 0.058', '5.8% of $80,000 = $4,640.', prefix='$', d=2))
L.independent(match('loan-types', 'Match each to its feature.', [('Variable', 'Rate can change'), ('Fixed', 'Rate locked for a term'), ('Offset', 'Reduces interest on the balance'), ('Redraw', 'Take extra repayments back out')], 'Each has a distinct role.', d=1))
L.apply('Compare two loans', 'Look at two lenders\' variable rates and fees. Work out one year of interest on **$500,000** at each.', 'Write the dollar gap.')
L.recap('Variable moves; fixed locks for a term.', 'Offset reduces interest while keeping cash accessible.', 'Compare fees, not just the rate.')
L.review(num('repayment', '$300,000 at 5%. Interest for a year?', '300000 * 0.05', '5% of $300,000 = $15,000.', prefix='$', d=1))
L.review(tf('loan-types', 'True or false: a split loan has part fixed and part variable.', True, 'That is the definition.'))
L.review(blank('offset', 'An ___ account reduces the balance interest is charged on.', ['offset', 'franking'], 0, 'It sits against the loan.'))
L.review(mcq('loan-types', 'A fixed rate means…', ['Your rate is locked for a term', ('The RBA cannot move rates', 'It does not.'), ('No fees ever', 'Fees can apply.')], 0, 'Locked for the term.'))
print(L.write())
