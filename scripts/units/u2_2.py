import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *

register_concepts({'simple-interest': 'Simple interest', 'compound-interest': 'Compound interest', 'compound-gap': 'Why compounding pulls ahead'})
register_terms({'principal': 'The amount you start with, before any interest is added.'})

L = Lesson('2.2', 'Simple vs compound interest', 'Compute both for the same deposit and explain why the gap grows',
           sources=[('Khan Academy: Interest and debt', 'https://www.khanacademy.org/economics-finance-domain/core-finance'),
                    ('MIT OpenCourseWare 15.401 Finance Theory I', 'https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/')])

L.hook(slider('compound-interest', 'Guess: **$1,000** earns 5% a year, with the interest added back in each year. What is it worth after **30 years**?', 1000, 8000, 250,
              '1000 * 1.05^30', 500, 'About $4,322. Simple interest would only reach $2,500. The extra $1,822 is interest earning interest.', prefix='$'))
L.tryit(tf('simple-interest', 'True or false: simple interest is only ever worked out on the amount you first put in.', True,
           'Simple interest uses the original [[principal]] every year, so it adds the same dollar amount each time.'))
L.core('Simple interest: same dollars each year', 'Simple interest is **principal × rate × years**. It never builds on itself. $1,000 at 5% earns $50 in year one, and $50 in year ten. Some short loans and term deposits work this way.',
       v_steps('$1,000 × 5% = **$50** a year', 'After 10 years: $1,000 + $500 = **$1,500**'))
L.core('Compound interest: interest on interest', 'Each year the interest joins the balance, and next year\'s interest is worked out on the bigger total. Multiply by **(1 + rate)** once for every year. This is the [[compounding]] engine behind savings, super and many debts.',
       v_steps('Year 1: $1,000 × 1.05 = **$1,050**', 'Year 2: $1,050 × 1.05 = **$1,102.50**', 'Balance = $1,000 × 1.05^years'))
L.core('The gap keeps widening', 'Early on, the two look almost the same. Later the gap explodes, because compound growth speeds up while simple growth stays flat. Time does the heavy lifting, which is why starting early matters more than the exact rate.',
       v_compare(('10 years', ['Simple: $1,500', 'Compound: $1,629']), ('30 years', ['Simple: $2,500', 'Compound: $4,322'])))
L.example('Worked example: Tom\'s apprentice savings', 'Tom, an apprentice electrician, parks **$5,000** for 10 years at 4%. Compare how the two methods treat the same money.',
          v_steps('Simple: $5,000 × 4% × 10 = $2,000 interest, so **$7,000**', 'Compound: $5,000 × 1.04^10 = **$7,401**', 'Compounding adds **$401** extra'))
L.guided(num('simple-interest', 'How much simple interest does $2,000 earn at 3% a year over 5 years?', '2000 * 0.03 * 5', '$2,000 × 3% = $60 a year, and 5 years is $300.', prefix='$',
             hint='Work out one year\'s interest, then multiply by 5.'))
L.guided(num('compound-interest', 'What is $2,000 worth after 2 years at 3% compounding annually?', '2000 * 1.03^2', '$2,000 × 1.03 = $2,060, then × 1.03 = $2,121.80.', prefix='$', tol=0.05,
             hint='Multiply by 1.03 twice.'))
L.guided(mcq('compound-gap', 'Why does the compound balance pull ahead of the simple one?',
             ['Interest is added to the balance, so it earns interest too', ('The bank pays a higher rate on compound accounts', 'Same rate in both cases. The method differs.'), ('Compound deposits get a bonus', 'There is no bonus. It is the maths of reinvesting interest.')], 0,
             'The only difference is that compound interest is reinvested, so next year\'s interest is on a bigger base.', hint='Same rate, same deposit. What is different about year 2?'))
L.guided(order('compound-interest', 'Put the steps for a 3-year compound balance in order.', ['Start with the deposit', 'Multiply by 1 + the rate', 'Repeat for each extra year', 'Read off the final balance'],
               'You grow the balance one year at a time, each time on the new total.', hint='Start with what you have, then grow it year by year.'))
L.independent(num('simple-interest', 'Jess puts $10,000 in a 20-year product paying 5% simple interest. How much interest in total?', '10000 * 0.05 * 20', '$10,000 × 5% = $500 a year, over 20 years is $10,000.', prefix='$'))
L.independent(num('compound-interest', 'Same $10,000 at 5% compounding for 20 years. What is it worth, to the nearest dollar?', '10000 * 1.05^20', '$10,000 × 1.05^20 ≈ $26,533, so $16,533 of it is interest.', prefix='$', tol=1, d=3))
L.independent(num('compound-gap', 'How much more interest does compounding earn than simple interest in that 20-year case?', '10000 * 1.05^20 - 10000 * (1 + 0.05 * 20)', 'Compound interest ≈ $16,533 versus $10,000 simple, a difference of about $6,533.', prefix='$', tol=1, d=3))
L.apply('Spot the method', 'Next time you see "interest" on a savings account, loan or product disclosure, look for whether it is **added back** to the balance and how often.', 'Find one product and note if it compounds.')
L.recap('Simple interest: principal × rate × years, flat each year.', 'Compound interest adds interest to the balance, so it earns interest.', 'The gap between them widens the longer the money stays.')
L.review(num('simple-interest', 'How much simple interest does $4,000 earn at 2.5% a year over 4 years?', '4000 * 0.025 * 4', '$4,000 × 2.5% = $100 a year, so $400 over 4 years.', prefix='$'))
L.review(num('compound-interest', '$500 earns 10% compounding yearly. What is it worth after 2 years?', '500 * 1.1^2', '$500 × 1.1 = $550, then × 1.1 = $605.', prefix='$', tol=0.05))
L.review(tf('compound-gap', 'True or false: the longer money stays invested, the bigger the gap between compound and simple interest.', True, 'Compound growth accelerates while simple growth stays flat, so the gap widens.'))
L.review(mcq('compound-interest', 'In compound interest, the interest is worked out on…', ['The balance including past interest', ('Only the original deposit', 'That describes simple interest.'), ('Only the latest year\'s deposit', 'Past balances all count.')], 0, 'Each year\'s interest is calculated on the growing balance.'))
print(L.write())
