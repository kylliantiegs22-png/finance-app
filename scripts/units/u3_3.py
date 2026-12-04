import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
register_concepts({'bnpl-how': 'How pay-later plans work', 'bnpl-fees': 'Pay-later fees and late costs', 'bnpl-stacking': 'Stacking several plans'})

L = Lesson('3.3', 'Buy now pay later', 'Describe how BNPL works, its fees and its regulation as credit',
           sources=[('ASIC Moneysmart: Buy now pay later', 'https://moneysmart.gov.au/'), ('ASIC: Buy now pay later', 'https://asic.gov.au/')])
L.hook(slider('bnpl-fees', 'A $200 purchase is split into four $50 payments. You are late once and charged a **$10** fee. Guess: what extra % of the $200 did you pay?', 0, 10, 1, '10 / 200 * 100', 1,
              '5%. A single late fee is a real cost, even on a plan advertised as "interest-free".', suffix='%'))
L.tryit(tf('bnpl-how', 'True or false: "interest-free" means a [[buy now pay later]] plan can never cost you more than the item\'s price.', False,
           'Plans can charge late fees and other fees. No interest does not mean no cost.'))
L.core('How it works', 'A [[buy now pay later]] plan splits a purchase into instalments, often four, paid fortnightly. You get the item now. The provider mostly earns from the shop, and from late fees, not interest.',
       v_steps('$240 jacket, 4 instalments', '**$60** now, then three more every fortnight', 'Late fee if a payment is missed'))
L.core('The costs and the risk', 'Small payments feel painless, so it is easy to spend more than you planned. Late fees add up, and using several plans at once can crowd out rent and bills. The risk is not one plan, it is **stacking** many.',
       v_compare(('Looks good', ['Item now', 'No interest']), ('Watch for', ['Late fees', 'Many plans at once'])))
L.core('Now treated as credit', 'Pay-later plans are now regulated as credit in Australia, with licensing and responsible lending checks for providers, instead of sitting outside credit law. Regulation helps, but it does not remove your job: every instalment is still a debt you have promised to repay.',
       v_stat('Regulated as credit', 'a debt is a debt, whatever the label'))
L.example('Worked example: Zoe\'s jacket', 'Zoe, a uni student, buys a **$240** jacket in four fortnightly instalments. She misses one and pays a **$10** fee. Then she opens two more plans for other items.',
          v_steps('$240 ÷ 4 = **$60** each fortnight', 'Fee $10 ÷ $240 = **4.2%** extra', 'Three plans at $60 = **$180** every fortnight'))
L.guided(num('bnpl-how', 'A $240 jacket is split into four equal payments. How much is each?', '240 / 4', '$240 ÷ 4 = $60.', prefix='$', hint='Divide the price by the number of payments.'))
L.guided(num('bnpl-fees', 'Zoe pays a $10 late fee on that $240 purchase. What percentage of the price is that, to one decimal?', '10 / 240 * 100', '$10 ÷ $240 = 4.17%, so about 4.2%.', suffix='%', tol=0.1, d=2, hint='Fee ÷ price × 100.'))
L.guided(num('bnpl-stacking', 'Zoe has three plans that each take $60 a fortnight. What is the total due each fortnight?', '60 * 3', '3 × $60 = $180 a fortnight, before rent and bills.', prefix='$', hint='Add the three instalments.'))
L.guided(sort('bnpl-how', 'Sort each into a plus or a risk of pay-later plans.', ('Plus', 'Risk'),
              [('Item now, pay over weeks', 0), ('Usually no interest', 0), ('Late fees if you slip', 1), ('Easy to overspend', 1), ('Many plans at once', 1)],
              'Spreading payments helps cash flow, but fees and over-spending are the real risks.', hint='Does it help you, or can it hurt you?'))
L.independent(num('bnpl-how', 'A $150 order is split into four equal instalments. How much each?', '150 / 4', '$150 ÷ 4 = $37.50.', prefix='$'))
L.independent(num('bnpl-fees', 'On that $150 order, two missed payments each draw a $10 fee. What percentage of the $150 is the total fees, to one decimal?', '20 / 150 * 100', '$20 ÷ $150 = 13.3%. That is a high price for a short delay.', suffix='%', tol=0.1, d=3))
L.independent(num('bnpl-stacking', 'Three plans take $45 a fortnight each from take-home pay of $1,500 a fortnight. What percentage of pay is that?', '45 * 3 / 1500 * 100', '$135 ÷ $1,500 = 9%.', suffix='%', d=2))
L.apply('Count your plans', 'Check your banking app and email receipts for any pay-later plans. Write down each plan, its next payment and the date.', 'Add up what is **due this month**.')
L.recap('Pay-later splits a price into instalments, often fortnightly.', 'Late fees and stacking plans are the real cost.', 'It is regulated as credit, but it is still debt.')
L.review(num('bnpl-how', 'A $360 purchase split into four equal payments. Each payment?', '360 / 4', '$360 ÷ 4 = $90.', prefix='$', d=1))
L.review(tf('bnpl-stacking', 'True or false: several small plans at once can crowd out rent and bills.', True, 'Each instalment is a fixed claim on your pay. Stacking many can leave too little for essentials.'))
L.review(mcq('bnpl-fees', 'How do many pay-later providers make money besides the shop\'s fee?', ['Late fees', ('Annual rates over 100%', 'That is not how most plans work.'), ('Taxing your wages', 'Providers cannot do that.')], 0, 'Missed payments trigger fees.'))
L.review(num('bnpl-fees', 'A $12 late fee on an $80 order is what percentage of the order?', '12 / 80 * 100', '$12 ÷ $80 = 15%.', suffix='%'))
print(L.write())
