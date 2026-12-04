import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('Australian Treasury: Budget basics', 'https://treasury.gov.au/'), ('RBA: Education', 'https://www.rba.gov.au/education/')]
register_concepts({'fiscal-policy': 'Fiscal policy and the budget', 'deficit-surplus': 'Deficits, surpluses and debt', 'fiscal-vs-monetary': 'Fiscal versus monetary policy'})
register_terms({'fiscal policy': 'Government decisions about taxing and spending, set in the budget by the Treasurer and Parliament.',
                'budget deficit': 'When a government spends more than it collects in a year. The gap is funded by borrowing.',
                'budget surplus': 'When a government collects more than it spends in a year.',
                'government debt': 'The total amount a government owes from past borrowing. Deficits add to it.'})

L = Lesson('9.5', 'Government budgets', 'Tell fiscal from monetary policy and read a deficit figure', sources=SRC)
L.hook(mcq('fiscal-vs-monetary', 'Guess: which body sets interest rates, and which sets taxes and spending?', ['RBA sets rates; government sets tax and spending', ('Government sets rates; RBA sets tax', 'The other way round.'), ('The ATO sets both', 'No.')], 0, 'Monetary policy sits with the RBA. [[Fiscal policy]] sits with government.'))
L.tryit(tf('deficit-surplus', 'True or false: a [[budget deficit]] means spending exceeded revenue.', True, 'The gap is funded by borrowing.'))
L.core('Two levers', '[[Fiscal policy]] is taxing and spending, decided by government. Monetary policy is interest rates, decided by the RBA. Both steer the economy: government can spend more to lift it, the RBA can cut rates.',
       v_compare(('Fiscal', ['Taxes and spending', 'Government']), ('Monetary', ['Interest rates', 'RBA'])))
L.core('Deficits and surpluses', 'Each budget has revenue (taxes) and spending. Revenue minus spending is the balance. A negative balance is a [[budget deficit]]. A positive balance is a [[budget surplus]]. Yearly deficits add up as [[government debt]].',
       v_steps('Revenue − spending', 'Negative → deficit', 'Positive → surplus', 'Deficits add to debt'))
L.core('Reading a deficit', 'A deficit figure alone means little. Compare it with the size of the economy: deficit ÷ GDP. A $30b deficit in a $2,000b economy is 1.5% of GDP. Also ask why: recession, one-off spending or a lasting gap.',
       v_stat('Deficit ÷ GDP', 'the useful ratio'))
L.example('Worked example: the budget bottom line', 'Revenue is **$700b**, spending **$740b**. GDP is **$2,500b**. What is the balance and the share of GDP?',
          v_steps('Balance: $700b − $740b = **−$40b** (deficit)', 'Share: $40b ÷ $2,500b = **1.6%**', 'Debt rises by about $40b'))
L.guided(num('deficit-surplus', 'Revenue $650b, spending $620b. Balance in billions? (negative = deficit)', '650 - 620', '$650b − $620b = +$30b surplus.', prefix='$', suffix='b', hint='Revenue minus spending.'))
L.guided(num('deficit-surplus', 'Deficit $45b in a $2,250b economy. Percent of GDP?', '45 / 2250 * 100', '$45b ÷ $2,250b = 2%.', suffix='%', hint='Deficit ÷ GDP.'))
L.guided(mcq('fiscal-vs-monetary', 'The government cuts income tax to lift spending. That is…', ['Fiscal policy', ('Monetary policy', 'That is interest rates.')], 0, 'Tax and spending is fiscal.', hint='Taxes or interest rates?'))
L.guided(tf('deficit-surplus', 'True or false: a deficit and debt are the same thing.', False, 'A deficit is one year\'s gap. Debt is the total owed.', hint='Flow versus stock.'))
L.independent(num('deficit-surplus', 'Revenue $710b, spending $758b. Deficit in billions?', '758 - 710', '$758b − $710b = $48b deficit.', prefix='$', suffix='b', d=2))
L.independent(num('deficit-surplus', 'Deficit $36b, GDP $2,400b. Percent of GDP?', '36 / 2400 * 100', '$36b ÷ $2,400b = 1.5%.', suffix='%', d=2))
L.independent(match('fiscal-vs-monetary', 'Match each term to its meaning.', [('Tax rates', 'Fiscal policy'), ('Cash rate', 'Monetary policy'), ('Budget deficit', 'Spending above revenue'), ('Government debt', 'Total owed from past borrowing')], 'Tax is fiscal, the cash rate is monetary, and deficit and debt differ.', d=2))
L.apply('Read a budget', 'Open the latest Budget overview from Treasury. Find the balance and GDP.', 'Write the balance as a share of GDP.')
L.recap('Fiscal is tax and spending. Monetary is rates.', 'A deficit is one year\'s gap; debt is the total.', 'Compare a deficit with GDP.')
L.review(num('deficit-surplus', 'Revenue $600b, spending $630b. Deficit?', '630 - 600', '$630b − $600b = $30b.', prefix='$', suffix='b', d=1))
L.review(tf('fiscal-vs-monetary', 'True or false: the RBA sets tax rates.', False, 'The government sets taxes.'))
L.review(blank('deficit-surplus', 'Spending more than revenue is a ___.', ['deficit', 'surplus'], 0, 'A deficit.'))
L.review(mcq('deficit-surplus', 'Debt grows when…', ['Deficits add to what is owed', ('Surpluses add debt', 'Surpluses reduce it.'), ('GDP rises', 'Not directly.')], 0, 'Deficits are funded by borrowing.'))
print(L.write())
