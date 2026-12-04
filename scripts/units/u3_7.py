import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
register_concepts({'debt-avalanche': 'Avalanche method', 'debt-snowball': 'Snowball method', 'debt-extra-payment': 'Where extra payment goes'})
register_terms({'avalanche method': 'Pay minimums on every debt, then put all extra money on the debt with the highest interest rate. It saves the most interest.',
                'snowball method': 'Pay minimums on every debt, then put all extra money on the smallest balance first. It builds momentum with quick wins.'})

L = Lesson('3.7', 'Paying off debt', 'Compare the avalanche and snowball methods on a worked example',
           sources=[('ASIC Moneysmart: Paying off debt', 'https://moneysmart.gov.au/'), ('National Debt Helpline', 'https://ndh.org.au/')])
L.hook(mcq('debt-avalanche', 'You owe **$4,000 at 22%** and **$600 at 12%**, and can put **$300 extra** a month on one of them. To pay the least interest overall, which first?',
           ['The 22% debt', ('The $600 debt, because it is smaller', 'Smaller is quicker, but it costs more in total interest.'), ('Split it evenly', 'Concentrating the extra on the dearest debt saves the most.')], 0,
           'Each dollar on the 22% debt saves 22 cents a year, versus 12 on the other. That is the [[avalanche method]].'))
L.tryit(tf('debt-snowball', 'True or false: the [[snowball method]] always pays the least total interest.', False,
           'Snowball targets the smallest balance first for motivation. Avalanche, which targets the highest rate, saves more interest.'))
L.core('Avalanche: highest rate first', 'Pay the **minimum** on every debt so none falls behind. Put all extra money on the debt with the highest interest rate, then the next highest. It costs the least interest, though the first win can take a while.',
       v_steps('1. Minimums on all debts', '2. Extra to the **highest rate**', '3. Move on when cleared'))
L.core('Snowball: smallest balance first', 'Same start: minimums on everything. Then put extra money on the **smallest balance**, whatever its rate. Clearing a debt quickly feels good, and that motivation keeps many people going. It usually costs a little more interest than avalanche.',
       v_steps('1. Minimums on all debts', '2. Extra to the **smallest balance**', '3. Move on when cleared'))
L.core('Roll the payments forward', 'When a debt is cleared, its payment does not go back to your spending. Add it to the next target. The payments **roll forward**, so each step clears faster. Pick the method you will actually keep doing: a plan you finish beats a perfect plan you drop.',
       v_stat('Roll freed payments forward', 'the best method is the one you stick to'))
L.example('Worked example: Priya\'s three debts', 'Priya, a single parent, owes a **$4,000 card at 22%**, a **$600 pay-later plan at 12%** and a **$2,500 loan at 9%**. She has **$300** extra a month.',
          v_compare(('Avalanche', ['$300 to the 22% card', 'Saves most interest']), ('Snowball', ['$300 to the $600 plan', 'First win in 2 months'])))
L.guided(num('debt-avalanche', 'What is the monthly interest on the $4,000 card at 22% a year? Round to the nearest dollar.', '4000 * 0.22 / 12', '$4,000 × 22% ÷ 12 ≈ $73.', prefix='$', tol=1, hint='Yearly interest ÷ 12.'))
L.guided(mcq('debt-avalanche', 'Which debt does Priya hit first under the avalanche method?', ['The $4,000 card at 22%', ('The $600 plan', 'That is the snowball target.'), ('The $2,500 loan', 'It has the lowest rate.')], 0, 'Avalanche targets the highest rate.', hint='Highest rate wins.'))
L.guided(mcq('debt-snowball', 'Which debt does she hit first under the snowball method?', ['The $600 plan', ('The $4,000 card', 'That is the avalanche target.'), ('The $2,500 loan', 'It is not the smallest.')], 0, 'Snowball targets the smallest balance.', hint='Smallest balance wins.'))
L.guided(order('debt-extra-payment', 'Put the steps of either method in order.', ['Pay minimums on every debt', 'Choose the target debt', 'Put all extra money on it', 'Roll its payment onto the next debt'], 'Minimums first, then the target takes the extra, and freed payments roll forward.', hint='Start by keeping every account current.'))
L.independent(num('debt-avalanche', 'Putting $1,200 extra a year on the 22% debt instead of the 12% debt saves about how many dollars a year in interest?', '1200 * (0.22 - 0.12)', '$1,200 × 10% = $120 a year saved.', prefix='$', d=2))
L.independent(num('debt-snowball', 'Ignoring interest, how many months to clear the $600 plan with $300 extra a month?', '600 / 300', '$600 ÷ $300 = 2 months.', suffix=' months', d=2))
L.independent(num('debt-extra-payment', 'Once the plan is cleared, its $30 minimum rolls onto the next debt along with the $300. How much goes to that debt each month?', '300 + 30', '$300 + $30 = $330 a month.', prefix='$', d=2))
L.apply('Choose your method', 'List your debts with balance, rate and minimum. Pick avalanche or snowball, whichever you will stick to.', 'Write your **first target** debt.')
L.recap('Pay minimums on all debts, then target one with the extra.', 'Avalanche (highest rate) saves most; snowball (smallest) motivates.', 'Roll cleared payments onto the next debt.')
L.review(num('debt-avalanche', 'Monthly interest on $1,800 at 18% a year?', '1800 * 0.18 / 12', '$1,800 × 18% ÷ 12 = $27.', prefix='$', d=1))
L.review(mcq('debt-snowball', 'Snowball starts with…', ['The smallest balance', ('The highest rate', 'That is avalanche.'), ('The oldest debt', 'Age does not matter.')], 0, 'Smallest balance first for quick wins.'))
L.review(tf('debt-extra-payment', 'True or false: you should skip minimums on the other debts while attacking one.', False, 'Missing minimums means fees, damage to your credit report and more cost. Keep every account current.'))
L.review(blank('debt-avalanche', 'The avalanche method targets the highest interest ___.', ['rate', 'balance'], 0, 'Highest rate saves the most interest.'))
print(L.write())
