import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *

register_concepts({'future-value-lump': 'Future value of a lump sum', 'future-value-regular': 'Future value of regular deposits', 'time-in-market': 'Time beats size'})
register_terms({'future value': 'What money today will be worth at a later date, if it grows at a given rate.'})

L = Lesson('2.6', 'Future value', 'Project the future value of a lump sum and of regular deposits',
           sources=[('MIT OpenCourseWare 15.401 Finance Theory I', 'https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/'),
                    ('ASIC Moneysmart: Savings goals calculator', 'https://moneysmart.gov.au/')])

L.hook(slider('future-value-regular', 'Guess: you save **$100 a month** for 10 years in an account earning 5% a year, added monthly. What is it worth? You will have put in $12,000.', 10000, 20000, 500,
              '100 * ((1 + 0.05 / 12)^120 - 1) / (0.05 / 12)', 1000, 'About $15,528. Your $12,000 of deposits earned over $3,500 in interest on top.', prefix='$'))
L.tryit(mcq('future-value-lump', 'Which formula gives the [[future value]] of a single deposit?',
            ['Deposit × (1 + rate)^years', ('Deposit × rate × years', 'That is simple interest and misses interest on interest.'), ('Deposit ÷ (1 + rate)^years', 'That works backwards, and is for next lesson.')], 0,
            'Each year multiplies the balance by (1 + rate), so n years multiplies by (1 + rate)^n.'))
L.core('A lump sum, projected', 'Put in one amount today and leave it. **Future value = amount × (1 + rate)^years.** $2,000 at 5% for 40 years is $2,000 × 1.05^40, about **$14,080**. It is [[compounding]] with the time dial turned up.',
       v_steps('FV = amount × (1 + r)^n', '$2,000 × 1.05^40', '≈ **$14,080**'))
L.core('Regular deposits', 'Most people save a little each month, not once. Every deposit grows from the day it goes in, so early deposits grow longest. The total is many lump sums, each growing for its own time.',
       v_steps('Monthly rate = yearly rate ÷ 12', 'FV = deposit × ((1 + r)^n − 1) ÷ r', 'r = monthly rate, n = number of deposits'))
L.core('Time beats size', 'Doubling the time often beats doubling the deposit. $100 a month for 20 years at 5% is worth about **$41,100**, versus **$15,500** for 10 years. Twice the years gave more than twice the money, because the early deposits compound the longest.',
       v_compare(('10 years', ['$12,000 put in', '≈ $15,528']), ('20 years', ['$24,000 put in', '≈ $41,103'])))
L.example('Worked example: Jordan starts at 18', 'Jordan, 18, has $2,000 of birthday money and also saves **$50 a month**. Assume 5% a year for 40 years.',
          v_steps('Lump sum: $2,000 → **$14,080**', 'Regular: $50 a month → **$76,301** ($24,000 put in)', 'Together: about **$90,000** by age 58'))
L.guided(num('future-value-lump', 'What is $5,000 worth after 3 years at 4% a year?', '5000 * 1.04^3', '$5,000 × 1.04^3 = $5,624.32.', prefix='$', tol=0.5, hint='Multiply $5,000 by 1.04 three times.'))
L.guided(num('future-value-lump', 'Nina invests $8,000 at 6% for 5 years. What is it worth, to the nearest dollar?', '8000 * 1.06^5', '$8,000 × 1.06^5 ≈ $10,706.', prefix='$', tol=1, d=3, hint='1.06^5 is about 1.338.'))
L.guided(mcq('time-in-market', 'Which usually helps a regular saver grow more?',
             ['Starting earlier, even with a smaller amount', ('Waiting until you can save a big amount', 'Waiting gives the early deposits no time to compound.'), ('Neither makes a difference', 'Time is the biggest driver of compound growth.')], 0,
             'Early deposits compound for the most years, so starting early beats waiting for a bigger amount.', hint='Which deposits get the most compounding?'))
L.guided(blank('future-value-regular', 'For regular deposits, the yearly rate is split into a ___ rate.', ['monthly', 'tax'], 0, 'For monthly deposits we divide the yearly rate by 12 to get the monthly rate.', hint='Rate and deposits must use the same time period.'))
L.independent(num('future-value-regular', 'Kai saves $200 a month for 5 years at 5% added monthly. Future value, to the nearest dollar?', '200 * ((1 + 0.05 / 12)^60 - 1) / (0.05 / 12)', 'About $13,601, of which $12,000 was his own money.', prefix='$', tol=1, d=3))
L.independent(num('future-value-regular', 'How much interest did Kai earn on top of his deposits?', '200 * ((1 + 0.05 / 12)^60 - 1) / (0.05 / 12) - 200 * 60', '$13,601 − $12,000 ≈ $1,601 of interest.', prefix='$', tol=1, d=3))
L.independent(tf('time-in-market', 'True or false: $100 a month for 20 years grows to more than double what $100 a month for 10 years does, at the same rate.', True,
                 '$41,103 is about 2.6 times $15,528. The extra decade compounds the early deposits further.', d=2))
L.apply('Project a goal', 'Pick something you are saving for. Use a free calculator such as Moneysmart\'s savings goals tool to try a different monthly amount.', 'Note the **future value** after 5 and 10 years.')
L.recap('Lump sum: amount × (1 + rate)^years.', 'Regular deposits each grow for their own length of time.', 'Starting early beats saving more later.')
L.review(num('future-value-lump', '$1,000 at 10% for 2 years. What is it worth?', '1000 * 1.1^2', '$1,000 × 1.1 × 1.1 = $1,210.', prefix='$', tol=0.5, d=1))
L.review(num('future-value-regular', 'Rough check: $100 a month for 10 years is $12,000 of deposits. Interest earned in the 5% example is about?', '100 * ((1 + 0.05 / 12)^120 - 1) / (0.05 / 12) - 12000', 'About $3,528 of interest on top of $12,000.', prefix='$', tol=10, d=3))
L.review(tf('time-in-market', 'True or false: early deposits grow for more years than later ones.', True, 'A deposit made at the start compounds for the whole period.'))
L.review(blank('future-value-lump', 'Future value = amount × (1 + rate)^___.', ['years', 'tax'], 0, 'The exponent is the number of years the money stays invested.'))
print(L.write())
