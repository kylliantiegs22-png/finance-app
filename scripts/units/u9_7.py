import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('RBA: Exchange rates', 'https://www.rba.gov.au/statistics/frequency/exchange-rates.html'), ('RBA: Education', 'https://www.rba.gov.au/education/')]
register_concepts({'exchange-rate': 'Exchange rates', 'aud-drivers': 'What moves the AUD', 'fx-effects': 'Effects of the dollar on you'})
register_terms({'exchange rate': 'The price of one currency in another, such as how many US dollars one Australian dollar buys.',
                'aud': 'The Australian dollar. Its value against other currencies moves with trade, interest rates and global risk appetite.',
                'terms of trade': 'The price of what a country exports compared with what it imports. Higher export prices lift it.'})

L = Lesson('9.7', 'The Australian dollar', 'Explain what moves the AUD and how it affects imports and global shares', sources=SRC)
L.hook(mcq('exchange-rate', 'Guess: if the [[AUD]] falls against the US dollar, what happens to an imported US gadget priced in USD?', ['It costs more in Australian dollars', ('It costs less', 'A weaker dollar makes imports dearer.'), ('No change', 'The price you pay in AUD changes.')], 0, 'A weaker AUD makes imports dearer.'))
L.tryit(tf('exchange-rate', 'True or false: an [[exchange rate]] is the price of one currency in another.', True, 'For example, how many USD one AUD buys.'))
L.core('What it is', 'The [[AUD]] is priced against other currencies, such as 0.65 USD per AUD. When the AUD rises, Australian buyers get more foreign goods for each dollar. When it falls, imports cost more and exports earn more AUD.',
       v_compare(('AUD rises', ['Imports cheaper', 'Exports less competitive']), ('AUD falls', ['Imports dearer', 'Exports more competitive'])))
L.core('What moves it', 'Commodity prices and the [[terms of trade]], interest rate gaps with other countries, and global mood. When investors worry, they often sell the AUD and buy "safe" currencies, so the AUD tends to fall in global scares.',
       v_steps('Export prices up → AUD up', 'Higher local rates → AUD up', 'Global fear → AUD down'))
L.core('Your shares and travel', 'If you hold global shares in an unhedged fund, a falling AUD lifts your AUD value. A rising AUD does the opposite. Overseas trips and online shopping cost more when the AUD is weak. You cannot predict it reliably.',
       v_stat('AUD down: imports and travel up', 'overseas assets worth more in AUD'))
L.example('Worked example: Zara\'s US shares', 'Zara holds **US$5,000** of shares. The AUD is **0.65 USD**. What is that in AUD, and what if the AUD drops to **0.60 USD**?',
          v_steps('AUD value = US$5,000 ÷ 0.65 ≈ **A$7,692**', 'At 0.60: US$5,000 ÷ 0.60 ≈ **A$8,333**', 'A weaker AUD lifted her holding by about **A$641**'))
L.guided(num('exchange-rate', 'A US$100 jacket when 1 AUD buys 0.65 USD. Cost in AUD (nearest dollar)?', '100 / 0.65', '$100 ÷ 0.65 ≈ A$154.', prefix='A$', tol=1, hint='Divide USD by the rate.'))
L.guided(num('exchange-rate', 'The AUD falls to 0.60 USD. Same jacket in AUD (nearest dollar)?', '100 / 0.60', '$100 ÷ 0.60 ≈ A$167.', prefix='A$', tol=1, hint='Divide by 0.60.'))
L.guided(mcq('aud-drivers', 'Iron ore prices surge. What tends to happen to the AUD?', ['It tends to rise', ('It tends to fall', 'Higher export income lifts demand for AUD.')], 0, 'Higher commodity prices tend to lift the AUD.', hint='Who earns more export income?'))
L.guided(tf('fx-effects', 'True or false: a weaker AUD makes overseas holidays cheaper.', False, 'It makes them dearer.', hint='Your dollars buy less.'))
L.independent(num('exchange-rate', 'A US$250 purchase at 0.62 USD per AUD. Cost in AUD (nearest dollar)?', '250 / 0.62', '$250 ÷ 0.62 ≈ A$403.', prefix='A$', tol=1, d=2))
L.independent(num('fx-effects', 'Rate goes from 0.70 to 0.65. A US$3,500 holding: how many AUD more is it worth (nearest dollar)?', '3500 / 0.65 - 3500 / 0.70', '$5,385 − $5,000 = $385.', prefix='A$', tol=2, d=3))
L.independent(sort('aud-drivers', 'AUD tends to rise or fall?', ['AUD tends to rise', 'AUD tends to fall'], [('Commodity prices jump', 0), ('Local interest rates rise relative to others', 0), ('Global panic', 1), ('Commodity prices slump', 1)], 'Commodities and rate gaps drive the AUD.', d=2))
L.apply('Watch the rate', 'Find today\'s AUD/USD rate. Convert a US$100 item.', 'Write the AUD cost.')
L.recap('A weaker AUD makes imports and travel dearer.', 'Commodities, rate gaps and global mood move the AUD.', 'Unhedged overseas assets gain when the AUD falls.')
L.review(num('exchange-rate', 'US$130 at 0.65 USD per AUD. Cost in AUD?', '130 / 0.65', '$130 ÷ 0.65 = A$200.', prefix='A$', d=1))
L.review(tf('aud-drivers', 'True or false: global scares often weaken the AUD.', True, 'Investors favour safe-haven currencies.'))
L.review(blank('exchange-rate', 'An ___ rate is the price of one currency in another.', ['exchange', 'interest'], 0, 'Exchange rate.'))
L.review(mcq('fx-effects', 'A weaker AUD means exports earn…', ['More AUD', ('Less AUD', 'The reverse.'), ('No change', 'Revenue changes.')], 0, 'Foreign income converts to more AUD.'))
print(L.write())
