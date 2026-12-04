import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *

register_concepts({'rule-of-72': 'The Rule of 72', 'rule-of-72-rate': 'Rate needed to double', 'rule-of-72-debt': 'Doubling works on debt too'})

L = Lesson('2.3', 'The Rule of 72', 'Estimate doubling time for any rate',
           sources=[('Khan Academy: Interest and debt', 'https://www.khanacademy.org/economics-finance-domain/core-finance'),
                    ('MIT OpenCourseWare 15.401 Finance Theory I', 'https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/')])

L.hook(slider('rule-of-72', 'Money earns **6%** a year with interest added back in. Guess: about how many years until it **doubles**?', 0, 30, 1, '72 / 6', 2,
              'About 12 years. The Rule of 72 says divide 72 by the rate: 72 ÷ 6 = 12. The exact answer is 11.9 years.', suffix=' years'))
L.tryit(mcq('rule-of-72', 'Using 72 ÷ rate, roughly how long does money take to double at 9% a year?',
            ['About 8 years', ('About 6 years', '72 ÷ 9 is 8, not 6.'), ('About 12 years', 'That is the answer for 6%.')], 0, '72 ÷ 9 = 8 years.'))
L.core('The shortcut', 'Divide **72** by the yearly rate (as a plain number) to estimate the years to double. At 8%, 72 ÷ 8 = **9 years**. It is a mental shortcut for [[compounding]], so you can judge a return in seconds without a calculator.',
       v_steps('Years to double ≈ **72 ÷ rate**', '4% → 18 years', '8% → 9 years', '12% → 6 years'))
L.core('Run it backwards', 'Need your money to double in a set time? Divide 72 by the years to find the rate it takes. Doubling in 6 years needs about **12%** a year. That is a high bar, which tells you whether a goal is realistic before you chase it.',
       v_stat('72 ÷ years = rate', 'Double in 6 years → about 12% a year'))
L.core('It works on debt too', 'The same maths grows what you **owe**. A credit card at 24% a year doubles an unpaid balance in about 3 years. Compounding is a friend to savers and an enemy to borrowers, and the rule shows both sides.',
       v_compare(('Savings 6%', ['Doubles in ~12 years']), ('Card debt 24%', ['Doubles in ~3 years'])))
L.example('Worked example: Aisha\'s super', 'Aisha, a 27-year-old nurse, has **$40,000** in [[super]]. Assume it earns about 7% a year. How does it grow if she leaves it alone?',
          v_steps('72 ÷ 7 ≈ **10 years** to double', '$40,000 → $80,000 by age 37', '→ $160,000 by 47 → $320,000 by 57'))
L.guided(num('rule-of-72', 'Estimate the years to double at 8% a year.', '72 / 8', '72 ÷ 8 = 9 years.', suffix=' years', hint='Divide 72 by the rate.'))
L.guided(num('rule-of-72-rate', 'About what yearly rate doubles your money in 6 years?', '72 / 6', '72 ÷ 6 = 12% a year.', suffix='%', hint='Divide 72 by the years this time.'))
L.guided(blank('rule-of-72', 'The Rule of 72 estimates years to double by dividing 72 by the ___.', ['yearly rate', 'starting balance'], 0, 'Only the rate matters. Starting with more money doesn\'t change how long it takes to double.',
               hint='Does the starting amount change the time to double?'))
L.guided(mcq('rule-of-72', 'Which doubles money faster?', ['6% a year', ('3% a year', '72 ÷ 3 = 24 years, twice as long as 6%.'), ('They take the same time', 'A higher rate shortens the doubling time.')], 0,
             '6% doubles in about 12 years; 3% takes about 24.', hint='Divide 72 by each rate and compare.'))
L.independent(num('rule-of-72', 'At 4% a year, about how many years until money doubles?', '72 / 4', '72 ÷ 4 = 18 years.', suffix=' years'))
L.independent(num('rule-of-72', 'Using the rule, about what is $10,000 worth after 24 years at 6% a year?', '10000 * 2^(24 / (72 / 6))', 'Doubling takes 12 years, so 24 years is two doublings: $10,000 → $20,000 → $40,000.', prefix='$', tol=1000, d=3))
L.independent(num('rule-of-72-debt', 'An unpaid card balance grows at 24% a year. About how many years until it doubles?', '72 / 24', '72 ÷ 24 = 3 years. Debt compounds just like savings.', suffix=' years', d=2))
L.apply('Run the rule on your life', 'Pick any rate you know: a savings account, a card, or the return on your super. Divide 72 by it.', 'Write down the years it takes to **double**.')
L.recap('Years to double ≈ 72 ÷ the yearly rate.', 'Divide 72 by the years to find the rate needed.', 'It works on debt as well as savings.')
L.review(num('rule-of-72', 'About how many years to double at 12% a year?', '72 / 12', '72 ÷ 12 = 6 years.', suffix=' years', d=1))
L.review(num('rule-of-72-rate', 'About what rate doubles money in 9 years?', '72 / 9', '72 ÷ 9 = 8% a year.', suffix='%'))
L.review(num('rule-of-72-debt', 'A loan at 18% unpaid doubles in about how many years?', '72 / 18', '72 ÷ 18 = 4 years.', suffix=' years'))
L.review(tf('rule-of-72', 'True or false: starting with more money makes it double sooner at the same rate.', False, 'The time to double depends only on the rate, not the size of the balance.', d=2))
print(L.write())
