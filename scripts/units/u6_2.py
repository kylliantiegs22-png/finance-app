import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASX: Learn about investing', 'https://www.asx.com.au/'), ('ASIC Moneysmart: Investment types', 'https://moneysmart.gov.au/')]
register_concepts({'asset-classes': 'The four main asset classes', 'total-return': 'Total return', 'income-vs-growth': 'Income and growth'})
register_terms({'bond': 'A loan you make to a government or company. It pays regular interest and returns your money on a set date.',
                'total return': 'Everything an investment gives you in a period: income such as dividends or interest, plus any change in its price.'})

L = Lesson('6.2', 'Asset classes', 'Describe cash, bonds, property and shares by risk, return and income', sources=SRC)
L.hook(mcq('asset-classes', 'Which main asset class has, over long periods, usually offered the **highest** growth and the **biggest** ups and downs?',
           ['Shares', ('Cash', 'Cash is the steadiest and lowest-return.'), ('Bonds', 'Bonds sit between cash and shares.')], 0,
           'Shares have usually grown most over the long run, and swung most along the way. Risk and return travel together.'))
L.tryit(tf('income-vs-growth', 'True or false: an investment can pay you in two ways, income and growth in value.', True,
           'Income comes as interest, dividends or rent. Growth is the price rising. Together they make the [[total return]].'))
L.core('Four main building blocks', 'Most investments fall into four groups, from steadiest to most volatile. A [[bond]] is a loan that pays interest. Shares are part-ownership of companies.',
       v_steps('**Cash:** lowest risk, lowest return', '**Bonds:** interest income, medium risk', '**Property:** rent + growth, hard to sell', '**Shares:** biggest swings, highest expected return'))
L.core('Income and growth', 'Each asset pays you in two ways. **Income** is cash paid out: interest, rent, dividends. **Growth** is the rise in price. Cash and bonds lean on income; shares and property combine both. [[total return]] adds the two together.',
       v_steps('Income: interest, rent, dividends', 'Growth: price goes up (or down)', 'Total return = income + growth'))
L.core('No free lunch', 'Higher expected return comes with bigger swings and a greater chance of loss. Cash rarely falls, but rarely beats inflation. Shares have grown more, but can drop sharply. Most people hold a **mix** matched to their goal and time horizon.',
       v_stat('Higher return ≈ higher risk', 'the core trade-off across asset classes'))
L.example('Worked example: Priya\'s share', 'Priya buys a share at **$10.00**. A year later it is **$10.60** and it paid **$0.40** in dividends. What is her total return?',
          v_steps('Growth: $10.60 − $10.00 = **$0.60**', 'Income: **$0.40** dividends', 'Total: $1.00 ÷ $10.00 = **10%**'))
L.guided(num('total-return', 'A share bought at $10.00 is now $10.60 and paid $0.40 in dividends. Total gain in dollars?', '10.6 - 10 + 0.4', '$0.60 growth + $0.40 income = $1.00.', prefix='$', hint='Add growth and dividends.'))
L.guided(num('total-return', 'What is that as a percentage of the $10.00 cost?', '(10.6 - 10 + 0.4) / 10 * 100', '$1.00 ÷ $10.00 = 10%.', suffix='%', hint='Gain ÷ cost × 100.'))
L.guided(match('asset-classes', 'Match each asset class to its key feature.', [('Cash', 'Stable, low return'), ('Bond', 'Fixed interest payments'), ('Property', 'Rent plus growth'), ('Shares', 'Part-ownership of companies')], 'Each class has a different mix of income, growth and risk.', hint='Think what each one pays.'))
L.guided(sort('income-vs-growth', 'Sort each by how it pays you.', ('Income', 'Growth'), [('Interest on a term deposit', 0), ('Rent from a property', 0), ('A share price rising', 1), ('A dividend', 0), ('A home rising in value', 1)], 'Income is paid out as cash; growth is a rise in value you realise when you sell.', hint='Is it paid to you, or a price change?'))
L.independent(num('income-vs-growth', 'A $400,000 rental property earns $18,000 rent a year. What is the rent as a percentage of the price?', '18000 / 400000 * 100', '$18,000 ÷ $400,000 = 4.5%.', suffix='%', d=2))
L.independent(num('total-return', 'Bought at $25. Now $26.50, with $1.00 in dividends. Total return, in percent?', '(26.5 - 25 + 1) / 25 * 100', '$2.50 ÷ $25 = 10%.', suffix='%', d=2))
L.independent(num('total-return', 'A bond bought at $100 pays $4 interest, but the price falls to $98. Total return in dollars?', '4 + (98 - 100)', '$4 income − $2 price fall = $2.', prefix='$', d=2))
L.apply('Map your assets', 'List the money you have: cash, super, any shares or property. Beside each write its asset class.', 'Note your **biggest** class.')
L.recap('Cash, bonds, property and shares differ in risk and return.', 'Returns come as income plus growth.', 'Most people hold a mix.')
L.review(num('total-return', 'Bought $50, now $52, dividend $1. Total gain?', '52 - 50 + 1', '$2 growth + $1 income = $3.', prefix='$', d=1))
L.review(tf('asset-classes', 'True or false: shares usually have the lowest risk of the main asset classes.', False, 'Shares have the biggest swings of the four.'))
L.review(blank('asset-classes', 'A ___ is a loan to a government or company.', ['bond', 'share'], 0, 'Bonds pay interest and return your money at a set date.'))
L.review(mcq('income-vs-growth', 'Rent from a property is…', ['Income', ('Growth', 'Growth is a price rise.'), ('A fee', 'It is paid to you.')], 0, 'Rent is income.'))
print(L.write())
