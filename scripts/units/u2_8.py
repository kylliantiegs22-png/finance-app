import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *

register_concepts({'risk-return': 'Risk and return', 'risk-time-horizon': 'Time horizon and risk', 'expected-return': 'Expected return'})
register_terms({'risk': 'The chance that what actually happens differs from what you expected, including the chance of losing money.',
                'expected return': 'The average return you might reasonably hope for over time. It is not a promise.'})

L = Lesson('2.8', 'Risk and return, first look', 'Explain why higher expected return comes with higher risk, using savings vs shares',
           sources=[('APRA: Financial Claims Scheme', 'https://www.apra.gov.au/financial-claims-scheme-banks-building-societies-and-credit-unions'),
                    ('ASIC Moneysmart: Investment risk', 'https://moneysmart.gov.au/')])

L.hook(mcq('risk-return', 'Over many years, which has usually paid the **higher** average return: a bank savings account or a spread of company shares?',
           ['Shares, but with big ups and downs on the way', ('Savings accounts, because they are safer', 'Safety is the reason savings pay less.'), ('They pay about the same', 'If so, nobody would take the extra risk.')], 0,
           'Shares have usually paid more over long periods, as payment for putting up with the swings. That trade is the heart of investing.'))
L.tryit(tf('risk-return', 'True or false: investments that offer higher expected returns usually come with a bigger chance of losing money.', True,
           'Nobody pays extra for safe money. Higher expected return is the reward for accepting more [[risk]].'))
L.core('Risk is a range, not a bad word', '[[Risk]] means your result could land above or below what you hoped. An [[expected return]] is only an average. A savings account gives a narrow range of results. Shares give a wide one: sometimes much higher, sometimes a loss.',
       v_compare(('Savings account', ['Narrow range', 'Small, steady return']), ('Shares', ['Wide range', 'Higher average, big swings'])))
L.core('Why savings feel safe', 'Savings in an Australian bank, building society or credit union are protected by the Financial Claims Scheme, up to {{fcsLimit}} per account holder per institution. That backing is why savings pay less: you give up return for certainty. Shares have no such guarantee.',
       v_stat('{{fcsLimit}}', 'protected per account holder, per bank, building society or credit union'))
L.core('Time horizon changes the answer', 'How soon you need the money matters. A bad year in shares can take years to recover. Money needed in six months belongs somewhere stable. Money untouched for 30 years can ride the swings.',
       v_steps('Need it in under 2 years → keep it **stable**', 'Need it in 10+ years → can accept **swings**'))
L.example('Worked example: Hannah\'s two goals', 'Hannah, a nurse, has two goals: a **holiday in 6 months** and **retirement in 35 years**. Same person, different risk.',
          v_compare(('Holiday, 6 months', ['Can\'t wait out a crash', 'Savings account']), ('Retirement, 35 years', ['Time to recover', 'Can hold growth assets'])))
L.guided(sort('risk-return', 'Sort each into lower or higher risk of losing money.', ('Lower risk', 'Higher risk'),
              [('Savings account', 0), ('Term deposit', 0), ('Everyday bank account', 0), ('Shares in one company', 1), ('Share-market fund', 1)],
              'Bank deposits have small, predictable results and the guarantee. Shares and share funds can fall sharply in a year.', hint='Which ones have a guarantee and fixed interest?'))
L.guided(mcq('risk-time-horizon', 'Dev needs $8,000 for a car in 6 months. What suits that money best?',
             ['A savings account', ('A share fund', 'A fall in the next 6 months could leave him short.'), ('One company\'s shares', 'Even riskier, and he can\'t wait out a drop.')], 0,
             'Short time horizon means avoiding swings, so cash is the sensible home.', hint='Could he afford a 20% drop right before he buys?'))
L.guided(tf('expected-return', 'True or false: an expected return of 7% means you will earn 7% every year.', False,
            'Expected return is an average over time. Individual years can be far above or below it, including negative.', hint='Think of an average, not a promise.'))
L.guided(blank('risk-return', 'Higher expected return usually comes with higher ___.', ['risk', 'guarantees'], 0, 'Risk is the price of a higher expected return.', hint='What do investors accept to earn more?'))
L.independent(num('risk-return', 'Priya has $300,000 in one bank in her own name. The guarantee is {{fcsLimit}} per account holder per bank. How many dollars are protected?', '250000', 'The scheme covers up to $250,000, so $50,000 of her $300,000 sits above it.', prefix='$', d=2))
L.independent(num('expected-return', 'A fund returns +12% in year 1 then −8% in year 2. What is $10,000 worth after the two years?', '10000 * 1.12 * 0.92', '$10,000 × 1.12 = $11,200, then × 0.92 = $10,304.', prefix='$', tol=1, d=2))
L.independent(num('risk-time-horizon', 'Suppose shares average 7% and savings pay 3.5%. $10,000 for 20 years: how many dollars more could shares be worth, if they hit their average? (Nearest dollar. These rates are only for illustration.)', '10000 * 1.07^20 - 10000 * 1.035^20', 'About $38,697 versus $19,898. The gap is around $18,799, but shares are not guaranteed to reach it.', prefix='$', tol=5, d=3))
L.apply('Match money to time', 'List your next three money goals and the date you need each one. Short-term goals should avoid swings.', 'Mark each as **under 2 years** or **10+ years**.')
L.recap('Higher expected return is the pay for taking more risk.', 'Savings are protected by the FCS but pay less; shares can swing.', 'The sooner you need money, the less risk suits it.')
L.review(tf('risk-return', 'True or false: risk only means the chance of losing money.', False, 'Risk is how far results can differ from expectations, in either direction. Loss is the part that hurts.', d=2))
L.review(mcq('risk-time-horizon', 'Money you need in 6 months should mostly be…', ['Stable and easy to get', ('In one company\'s shares', 'Too exposed to short-term falls.'), ('Locked away for 10 years', 'You couldn\'t reach it.')], 0, 'Short horizons need stability.'))
L.review(num('expected-return', 'A fund returns +10% then −10%. What is $1,000 worth after two years?', '1000 * 1.1 * 0.9', '$1,000 × 1.1 × 0.9 = $990. Equal ups and downs still leave you behind.', prefix='$', tol=0.5, d=2))
L.review(blank('risk-return', 'Savings accounts pay less than shares because they carry less ___.', ['risk', 'tax'], 0, 'Lower risk, lower expected return.'))
print(L.write())
