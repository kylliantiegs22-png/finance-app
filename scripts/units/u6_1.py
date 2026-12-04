import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASIC Moneysmart: Investing basics', 'https://moneysmart.gov.au/'), ('RBA: About monetary policy', 'https://www.rba.gov.au/monetary-policy/about.html')]
register_concepts({'cash-erosion': 'Inflation erodes idle cash', 'invest-purpose': 'What investing aims to do', 'real-growth': 'Growth after inflation'})
register_terms({'investing': 'Putting money into assets such as shares, property or bonds in the hope they grow in value or pay income over time. Returns are not guaranteed.'})

L = Lesson('6.1', 'Why invest', 'Show how inflation erodes cash and what long-run investing aims to do', sources=SRC)
L.hook(slider('cash-erosion', 'Guess: $10,000 sits in a 0% account for 20 years while prices rise 3% a year. What can it buy, in today\'s dollars?', 3000, 10000, 500, '10000 / 1.03^20', 700,
              'About $5,537. Prices compounding at 3% roughly halve the buying power of idle cash in 20 years.', prefix='$'))
L.tryit(tf('invest-purpose', 'True or false: [[investing]] guarantees you will beat inflation.', False,
           'Investments can fall as well as rise. Over long periods growth assets have often outpaced inflation, but nothing is guaranteed.'))
L.core('Cash loses ground', 'Prices tend to rise every year, so cash earning nothing buys less over time. Keep an emergency fund in cash for safety, but money you will not need for years faces a quiet cost: inflation. Over decades the gap becomes large.',
       v_stat('$10,000 → $5,537', 'buying power of idle cash after 20 years at 3% inflation'))
L.core('What investing aims to do', '[[Investing]] aims to grow your money faster than prices rise, so your buying power increases, and sometimes to pay income. The reward comes with **risk**: values can fall, sometimes for years. That is why time horizon and spreading money out matter.',
       v_compare(('Aim', ['Beat inflation', 'Grow buying power']), ('Cost', ['Risk of loss', 'No guarantees'])))
L.core('Real growth is what counts', 'A return only helps if it beats inflation. 6% growth with 3% inflation is about 3% in real terms. Compounding that real growth over decades is how people build wealth, and why starting early matters more than picking winners.',
       v_steps('6% nominal − 3% inflation', '≈ **3% real** growth', 'Compounding does the rest'))
L.example('Worked example: Mei at 25', 'Mei, a young professional, has **$10,000** she will not need for 20 years. Compare cash earning 0% with an investment earning 6% (an example, not a promise), with inflation at 3%.',
          v_steps('Cash: buys **$5,537** worth', 'Invested: $10,000 × 1.06^20 = $32,071', 'In today\'s dollars: $32,071 ÷ 1.03^20 = **$17,757**'))
L.guided(num('cash-erosion', 'What is $10,000 at 0% worth in today\'s dollars after 20 years of 3% inflation?', '10000 / 1.03^20', '$10,000 ÷ 1.03^20 ≈ $5,537.', prefix='$', tol=1, d=2, hint='Divide by 1.03 for each year.'))
L.guided(num('real-growth', 'An investment earns 6% and inflation is 3%. Quick estimate of the real return?', '6 - 3', '6% − 3% ≈ 3% in real terms.', suffix='%', hint='Subtract inflation.'))
L.guided(mcq('invest-purpose', 'Why invest money you will not need for 20 years rather than leave it in a 0% account?', ['To try to grow its buying power', ('Because it is risk-free', 'Investing has risk.'), ('Because cash is illegal to hold', 'Cash is fine for short-term needs.')], 0, 'Investing aims for growth above inflation, accepting risk.', hint='What does inflation do to idle cash?'))
L.guided(tf('cash-erosion', 'True or false: cash is the right place for your emergency fund.', True, 'Short-term, must-have money belongs where it is safe and quick to reach.', hint='Think about when you need it.'))
L.independent(num('cash-erosion', '$20,000 at 0% with 2% inflation for 10 years. Buying power in today\'s dollars, to the nearest dollar?', '20000 / 1.02^10', '$20,000 ÷ 1.02^10 ≈ $16,407.', prefix='$', tol=1, d=3))
L.independent(num('real-growth', 'Exact real return on 7% growth with 3% inflation, to one decimal?', '(1.07 / 1.03 - 1) * 100', '1.07 ÷ 1.03 = 1.0388, so about 3.9%.', suffix='%', tol=0.1, d=3))
L.independent(num('invest-purpose', 'Mei\'s example: $32,071 nominal, $5,537 for cash. How many more today\'s-dollars does the investment give? Use $17,757 vs $5,537.', '17757 - 5537', '$17,757 − $5,537 = $12,220.', prefix='$', d=2))
L.apply('Name your horizon', 'Write one money goal that is more than 10 years away. Decide how much of it you could invest, and what would worry you.', 'Write **one worry** about investing.')
L.recap('Idle cash loses buying power as prices rise.', 'Investing aims to beat inflation, with risk.', 'Real return is what counts.')
L.review(num('cash-erosion', '$1,000 at 0% with 3% inflation for 10 years: buying power to the nearest dollar?', '1000 / 1.03^10', '$1,000 ÷ 1.03^10 ≈ $744.', prefix='$', tol=1, d=2))
L.review(tf('invest-purpose', 'True or false: investing means your balance can fall.', True, 'Values change, and losses are possible.'))
L.review(blank('real-growth', 'Real return is nominal return minus ___.', ['inflation', 'fees only'], 0, 'Inflation takes away buying power.'))
L.review(mcq('cash-erosion', 'Cash is best kept for…', ['Short-term needs and emergencies', ('Money for 30 years', 'Inflation erodes it over decades.'), ('Beating inflation', 'It rarely does.')], 0, 'Cash is safe and accessible, but loses buying power.'))
print(L.write())
