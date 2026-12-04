import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *

register_concepts({'nominal-vs-effective': 'Nominal vs effective rate', 'compounding-frequency': 'Compounding frequency', 'comparison-rate': 'Comparison rate'})
register_terms({'nominal rate': 'The headline interest rate a product advertises, before the effect of how often interest is added is counted.',
                'effective annual rate': 'The rate you actually earn or pay over a year once compounding is counted. It is at least the nominal rate.',
                'comparison rate': 'A single rate on a loan that folds in most fees and charges as well as interest, so loans can be compared fairly.'})

L = Lesson('2.5', 'Interest rate labels', 'Tell apart nominal, effective annual and comparison rates, and compounding frequency',
           sources=[('ASIC Moneysmart: Comparison rates', 'https://moneysmart.gov.au/'),
                    ('Khan Academy: Interest and debt', 'https://www.khanacademy.org/economics-finance-domain/core-finance')])

L.hook(slider('nominal-vs-effective', 'A rate of **6%** a year is added **monthly** (0.5% each month). Guess: what does it really grow by over the year?', 5.5, 7, 0.1, '(1 + 0.06 / 12)^12 * 100 - 100', 0.15,
              'About 6.17%. Each month\'s interest earns interest the next month, so the real yearly rate beats the 6% headline.', suffix='%'))
L.tryit(mcq('compounding-frequency', 'Two accounts both quote 5% a year. One adds interest daily, one adds it yearly. Which grows more?',
            ['The daily one', ('The yearly one', 'Waiting a year means no interest on interest during it.'), ('They are identical', 'More frequent adding means a higher effective rate.')], 0,
            'Daily adding gives interest more chances to earn interest, so the effective rate is a little higher.'))
L.core('Nominal rate and frequency', 'The [[nominal rate]] is the headline number. **How often** interest is added to the balance (yearly, monthly, daily) is the compounding frequency. Same headline, more frequent adding, slightly more money. It matters most on debts, which often compound daily or monthly.',
       v_compare(('6% a year', ['Added once: 6.00%']), ('6% monthly', ['Added 12 times: 6.17%']), ('6% daily', ['Added 365 times: 6.18%'])))
L.core('Effective annual rate', 'The [[effective annual rate]] is what you truly earn or pay over one year. Formula: **(1 + rate ÷ n)^n − 1**, where n is how many times a year interest is added. It lets you compare accounts that compound on different schedules.',
       v_steps('6% added monthly, so n = 12', '(1 + 0.06 ÷ 12)^12 − 1', '= 1.005^12 − 1 = **6.17%**'))
L.core('Comparison rates on loans', 'A loan\'s interest rate leaves out fees. The [[comparison rate]] adds most of them in, so one number covers the real cost. Lenders must show it. A low headline rate with high fees can lose to a slightly higher rate with none. It doesn\'t cover every possible cost, so still read the fine print.',
       v_stat('Compare loans by comparison rate', 'not the headline rate alone'))
L.example('Worked example: Leo\'s car loan', 'Leo, a 22-year-old, is offered two loans. These rates are only examples. Which is really cheaper?',
          v_compare(('Loan A', ['Rate 7.5% + $395 fees', 'Comparison rate 8.1%']), ('Loan B', ['Rate 7.9%, no fees', 'Comparison rate 7.9%'])))
L.guided(num('nominal-vs-effective', 'A card charges 12% a year added monthly. What is the effective annual rate, to one decimal?', '(1 + 0.12 / 12)^12 * 100 - 100', '1.01^12 = 1.1268, so about 12.7%.', suffix='%', tol=0.1, d=3,
             hint='Use (1 + 0.12 ÷ 12)^12 − 1. Monthly rate 1%.'))
L.guided(mcq('comparison-rate', 'Which single number is best for comparing two loans that have different fees?',
             ['The comparison rate', ('The headline interest rate', 'It ignores fees, so it can mislead.'), ('The loan amount', 'Both loans can be the same size.')], 0,
             'The comparison rate folds most fees into one figure, so loans can be compared fairly.', hint='Which rate includes fees?'))
L.guided(match('nominal-vs-effective', 'Match each label to what it tells you.', [('Nominal rate', 'The advertised headline'), ('Effective annual rate', 'What you really get in a year'), ('Comparison rate', 'Interest plus most fees')],
               'Each label answers a different question: what is advertised, what it really grows, and what a loan really costs.', hint='Think: headline, after compounding, after fees.'))
L.guided(tf('compounding-frequency', 'True or false: a card quoting 20% added daily costs you more than 20% over a year.', True,
            'Daily adding gives an effective rate of about 22%. The headline understates the cost.', d=2, hint='More frequent adding raises the effective rate.'))
L.independent(num('nominal-vs-effective', 'A savings account pays 8% a year, added quarterly (n = 4). Effective annual rate to one decimal?', '(1 + 0.08 / 4)^4 * 100 - 100', '1.02^4 = 1.0824, so about 8.2%.', suffix='%', tol=0.1, d=3))
L.independent(num('compounding-frequency', 'Sam deposits $5,000 at 6% a year added monthly. What is the balance after one year, to the nearest dollar?', '5000 * (1 + 0.06 / 12)^12', '$5,000 × 1.005^12 ≈ $5,308.', prefix='$', tol=1, d=3))
L.independent(num('compounding-frequency', 'How much more does monthly adding earn Sam in that year than adding the 6% once at year-end?', '5000 * (1 + 0.06 / 12)^12 - 5000 * 1.06', '$5,308.39 versus $5,300: monthly adding earns about $8 more.', prefix='$', tol=0.5, d=3))
L.apply('Read the labels', 'Next time you see a rate on a card, loan or savings account, find three things: the headline rate, how often interest is added, and any comparison rate.', 'Note **all three** for one product.')
L.recap('Nominal rate is the headline; effective rate counts compounding.', 'More frequent adding means a higher effective rate.', 'Use comparison rates to compare loans, because they include most fees.')
L.review(num('nominal-vs-effective', 'A product quotes 10% added half-yearly. Effective annual rate?', '(1 + 0.1 / 2)^2 * 100 - 100', '1.05^2 = 1.1025, so 10.25%.', suffix='%', tol=0.05, d=2))
L.review(mcq('comparison-rate', 'What does a comparison rate add to the interest rate?', ['Most fees and charges', ('Inflation', 'Inflation is not part of loan pricing here.'), ('Tax', 'Tax is not included.')], 0, 'It folds most fees into one comparable rate.'))
L.review(tf('compounding-frequency', 'True or false: effective annual rate is never lower than the nominal rate.', True, 'Counting interest on interest can only raise the rate, or leave it equal when added yearly.'))
L.review(blank('nominal-vs-effective', 'The rate that includes compounding is the ___ annual rate.', ['effective', 'nominal'], 0, 'Effective annual rate counts how often interest is added.'))
print(L.write())
