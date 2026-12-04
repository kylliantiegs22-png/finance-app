import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *

register_concepts({'pct-change': 'Percentage change', 'percentage-points': 'Percentage points', 'loss-recovery': 'Recovering from a loss'})
register_terms({'percentage points': 'The plain difference between two percentages. Going from 4% to 5% is a rise of 1 percentage point.'})

L = Lesson('2.1', 'Percentages that matter', 'Calculate percentage change, percentage points and returns without a calculator mistake',
           sources=[('Khan Academy: Finance and capital markets', 'https://www.khanacademy.org/economics-finance-domain/core-finance'),
                    ('ASIC Moneysmart', 'https://moneysmart.gov.au/')])

L.hook(slider('loss-recovery', 'A share you own falls **50%**. Guess: what % gain does it then need just to get back to where it started?', 0, 200, 10,
              '(1/0.5-1)*100', 10, 'It needs a **100%** gain. Halved, it must double: $100 became $50, and $50 has to grow by $50, which is 100% of $50.', suffix='%'))
L.tryit(mcq('percentage-points', 'A savings rate goes from 4% to 5%. Which statement is exactly right?',
            ['It rose by 1 percentage point', ('It rose by 1%', 'A 1% rise on 4% would only reach 4.04%.'), ('It rose by 5%', 'Five is the new rate, not the size of the change.')], 0,
            'Going from 4% to 5% is +1 [[percentage points|percentage points]]. It is also a 25% relative rise, which sounds bigger but is the same move.'))
L.core('Percentage change in one line', 'Change ÷ starting value × 100. The **starting** value always sits underneath, not the new one. That one habit prevents most percentage mistakes in pay, prices and returns.',
       v_steps('**(new − old) ÷ old × 100**', 'Rent $450 → $495 a week', '$45 ÷ $450 = **10%** rise'))
L.core('Percent vs percentage points', 'Rates are already percentages, so a change in a rate can be said two ways. A loan rate moving from 4% to 6% is up **2 percentage points**, or up **50%** in relative terms. Banks and headlines mix these up, so check which one is being used.',
       v_compare(('Points', ['6% − 4% = 2 points', 'Plain subtraction']), ('Percent', ['2 ÷ 4 = 50%', 'Relative to the start'])))
L.core('Losses need a bigger gain', 'Because the starting value shifts after a fall, a 50% loss needs a **100%** gain to recover. Smaller falls are gentler, but the gain needed is always bigger than the fall. That is why avoiding big losses matters so much.',
       v_stat('−50% needs +100%', '$100 → $50 → $100. The gain is measured from $50, a smaller base.'))
L.example('Worked example: Priya\'s pay rise', 'Priya, a uni student, earns $28 an hour at her cafe job. It rises to $30. Her boss calls it "about 7%". Is that right?',
          v_steps('Change: $30 − $28 = **$2**', 'Divide by the old rate: $2 ÷ $28 = 0.0714', 'Times 100: **7.1%** rise. Her boss is right.'))
L.guided(num('pct-change', 'Sam\'s rent goes from $450 to $495 a week. What is the percentage rise?', '(495-450)/450*100',
             'The rise is $45, and $45 ÷ $450 = 10%.', suffix='%', hint='Subtract first, then divide by the **old** rent.'))
L.guided(blank('percentage-points', 'A rate moving from 4% to 6% is a rise of 2 ___.', ['percentage points', 'percent'], 0,
                'Plain subtraction of two rates gives percentage points. Relative to 4%, it is a 50% rise.', hint='Subtracting one rate from another gives a difference in what unit?'))
L.guided(num('pct-change', 'A share drops from $20 to $15. By what percentage did it fall?', '(20-15)/20*100',
             'The fall is $5. $5 ÷ $20 = 25%.', suffix='%', hint='Divide the $5 fall by the **starting** price.'))
L.guided(mcq('loss-recovery', 'That share is now $15. What gain gets it back to $20?',
             ['About 33%', ('25%', 'That is the fall measured from $20. The gain is measured from $15.'), ('20%', 'Try $5 ÷ $15.')], 0,
             'Gain needed = $5 ÷ $15 = 33.3%. It is larger than the 25% fall.', d=2, hint='The base is now $15, not $20.'))
L.independent(num('pct-change', 'Dani\'s super balance grows from $8,000 to $8,600 in a year. What is the percentage growth?', '(8600-8000)/8000*100',
                  'Growth is $600, and $600 ÷ $8,000 = 7.5%.', suffix='%', tol=0.1))
L.independent(num('loss-recovery', 'A fund loses 40%. What percentage gain does it need to break even? (Round to the nearest whole number.)', '(1/0.6-1)*100',
                  '$100 falls to $60. To return to $100 it must grow $40 on a base of $60, which is 66.7%.', suffix='%', tol=1, d=3))
L.independent(tf('loss-recovery', 'True or false: a 10% rise followed by a 10% fall leaves you back where you started.', False,
                 '$100 × 1.10 = $110, then × 0.90 = $99. The fall is measured from a bigger base, so you finish 1% short.', d=2))
L.apply('Try it on your life', 'Find one real change: a rent rise, a pay rise, or a price you have seen go up. Write down the old and new number.',
        'Work out its **percentage change** using the old number as the base.')
L.recap('Percentage change = change ÷ starting value × 100.', 'Rates differ in points; relative change is a percentage.', 'A fall of X% needs a bigger gain to recover.')
L.review(num('pct-change', 'A phone plan goes from $40 to $46 a month. What is the percentage rise?', '(46-40)/40*100', '$6 ÷ $40 = 15%.', suffix='%'))
L.review(blank('percentage-points', 'The cash rate moving from 3% to 3.5% is a rise of 0.5 ___.', ['percentage points', 'percent'], 0, 'Subtracting rates gives points. Relative to 3%, it is about a 16.7% rise.'))
L.review(num('loss-recovery', 'An investment falls 20%. What gain is needed to recover? (Nearest whole number.)', '(1/0.8-1)*100', '$100 → $80 needs +$20 on $80, which is 25%.', suffix='%', tol=1, d=2))
L.review(mcq('pct-change', 'Which is the base when you work out a percentage change?', ['The starting value', ('The new value', 'That would shrink the change for rises.'), ('The difference', 'The difference is the top of the fraction.')], 0, 'Always divide by the starting value.'))
print(L.write())
