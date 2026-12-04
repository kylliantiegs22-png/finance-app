import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *

register_concepts({'time-value': 'Time value of money', 'present-value': 'Present value', 'discount-rate': 'Discount rate'})
register_terms({'present value': 'What an amount promised in the future is worth today, once you discount it for the time you have to wait.',
                'discount rate': 'The yearly rate used to shrink a future amount back to today. It reflects what you could earn elsewhere, plus risk.'})

L = Lesson('2.7', 'Present value', 'Discount a future amount to today and explain the time value of money',
           sources=[('MIT OpenCourseWare 15.401 Finance Theory I', 'https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/'),
                    ('Khan Academy: Interest and debt', 'https://www.khanacademy.org/economics-finance-domain/core-finance')])

L.hook(slider('present-value', 'Guess: how much do you need to invest **today** at 5% a year to have **$10,000** in 10 years?', 4000, 10000, 250, '10000 / 1.05^10', 500,
              'About $6,139. Because money grows, you don\'t need all $10,000 up front. That working-backwards idea is [[present value]].', prefix='$'))
L.tryit(tf('time-value', 'True or false: $1,000 today is worth more than $1,000 promised in a year.', True,
           'Today\'s $1,000 can earn interest or be spent now, and prices may rise. That edge is the time value of money.'))
L.core('Why now beats later', 'A dollar today is worth more than a dollar later, for three reasons: you can invest it, inflation shrinks later dollars, and a promise might not be kept. This is the **time value of money**, one of the biggest ideas in finance.',
       v_compare(('Today', ['Can earn interest', 'Can be spent now']), ('Later', ['Prices may rise', 'Promise could fail'])))
L.core('Discounting: future value backwards', '**Present value = future amount ÷ (1 + rate)^years.** Dividing by the growth factor shrinks a future sum to its value today. The rate used is the [[discount rate]]. A higher rate means a lower present value.',
       v_steps('PV = FV ÷ (1 + r)^n', '$10,000 ÷ 1.05^10', '≈ **$6,139** today'))
L.core('Comparing money across time', 'To choose between $X now and $Y later, bring both to the same date. Convert the later amount to today\'s dollars and compare. This turns a gut feel into a number, and it is how loans, offers and investments are judged.',
       v_stat('Same date, then compare', 'Discount the later amount to today'))
L.example('Worked example: Zoe\'s offer', 'Zoe, a young professional, is offered **$5,000 now** or **$5,800 in 3 years**. She could earn 5% elsewhere. Which is worth more today?',
          v_steps('$5,800 ÷ 1.05^3 = **$5,010** today', 'vs $5,000 now: almost a tie', 'Slight edge to waiting, if the promise is safe'))
L.guided(num('present-value', 'What is $2,000 in 2 years worth today at a 4% discount rate?', '2000 / 1.04^2', '$2,000 ÷ 1.04^2 ≈ $1,849.', prefix='$', tol=0.5, hint='Divide $2,000 by 1.04 twice.'))
L.guided(num('present-value', 'What is $10,000 in 5 years worth today at 6%?', '10000 / 1.06^5', '$10,000 ÷ 1.06^5 ≈ $7,473.', prefix='$', tol=1, d=3, hint='1.06^5 is about 1.338.'))
L.guided(mcq('discount-rate', 'What happens to present value when the discount rate goes up?',
             ['It falls', ('It rises', 'A higher rate shrinks the future amount more.'), ('It stays the same', 'The rate drives the whole calculation.')], 0,
             'A bigger divisor gives a smaller present value.', hint='A bigger number under the line makes the answer…?'))
L.guided(match('time-value', 'Match each term to its meaning.', [('Present value', 'Worth today'), ('Future value', 'Worth later'), ('Discount rate', 'Rate used to shrink later money')],
               'Future value grows money forward. Present value discounts it back. The discount rate does the shrinking.', hint='Which way is the money moving through time?'))
L.independent(num('present-value', 'Present value of $15,000 in 3 years at 5%, to the nearest dollar?', '15000 / 1.05^3', '$15,000 ÷ 1.05^3 ≈ $12,958.', prefix='$', tol=1, d=3))
L.independent(num('time-value', 'Ravi can take $9,000 now or $10,000 in 2 years, with a 5% discount rate. How many dollars is the later offer worth **above** $9,000, in today\'s money?', '10000 / 1.05^2 - 9000', '$10,000 ÷ 1.05^2 ≈ $9,070, so the later offer is worth about $70 more today.', prefix='$', tol=1, d=3))
L.independent(num('present-value', 'What is $1,000 in 7 years worth today at a 10% discount rate, to the nearest dollar?', '1000 / 1.1^7', '$1,000 ÷ 1.1^7 ≈ $513.', prefix='$', tol=1, d=3))
L.apply('Name your discount rate', 'Think of a guaranteed rate you could earn on spare cash. That is a fair starting discount rate for any "pay me later" offer you meet.', 'Use it to compare one **now vs later** offer.')
L.recap('Money today is worth more than the same money later.', 'Present value = future amount ÷ (1 + rate)^years.', 'A higher discount rate means a lower present value.')
L.review(num('present-value', 'PV of $1,100 in 1 year at 10%?', '1100 / 1.1', '$1,100 ÷ 1.1 = $1,000.', prefix='$', tol=0.5, d=1))
L.review(mcq('time-value', 'Which is not a reason money now beats money later?', ['The later amount is always bigger', ('You can invest it', 'That is a reason money now beats later.'), ('Inflation shrinks later dollars', 'That is a reason too.')], 0, 'The time value of money is about earning, inflation and risk, not the size of the later amount.', d=2))
L.review(num('present-value', 'PV of $5,000 in 4 years at 5%, to the nearest dollar?', '5000 / 1.05^4', '$5,000 ÷ 1.05^4 ≈ $4,114.', prefix='$', tol=1, d=3))
L.review(blank('discount-rate', 'Higher discount rate means ___ present value.', ['lower', 'higher'], 0, 'You divide by a bigger number, so the answer shrinks.'))
print(L.write())
