import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('CFA Institute: Capital structure', 'https://www.cfainstitute.org/'), ('ASIC: Company finance', 'https://asic.gov.au/')]
register_concepts({'leverage-risk': 'How leverage changes risk', 'leverage-return': 'Leverage and return on equity', 'interest-cover': 'Interest cover'})
register_terms({'capital structure': 'The mix of debt and equity a company uses to fund itself.',
                'interest cover': 'EBIT divided by interest expense: how many times profit covers interest payments. A low number means little room for error.',
                'financial leverage': 'Using borrowed money to boost returns on equity. It raises both gains and losses.'})

L = Lesson('11.6', 'Capital structure', 'Explain how leverage changes risk and return for shareholders', sources=SRC)
L.hook(mcq('leverage-risk', 'Guess: a company borrows more to expand. If profits fall, what happens to risk for shareholders?', ['It rises, since interest must still be paid', ('It falls', 'Fixed interest adds risk.')], 0, '[[Financial leverage]] magnifies bad years too.'))
L.tryit(tf('leverage-return', 'True or false: borrowing can lift return on equity when the business earns more than the interest rate.', True, 'That is the upside of leverage.'))
L.core('The mix', 'The [[capital structure]] is the mix of debt and equity. More debt means cheaper funding and tax savings on interest. But debt must be serviced in good and bad years, so it raises the risk of distress.',
       v_compare(('More debt', ['Cheaper funding', 'Higher risk']), ('More equity', ['Safer', 'Dearer, dilutes'])))
L.core('Magnifying returns', 'Say a business earns 10% on its assets. Funded all by equity, shareholders earn 10%. If half is borrowed at 5%, shareholders earn more: the extra return above the interest rate goes to them. In a bad year it works against them.',
       v_stat('Return above interest', 'goes to shareholders'))
L.core('Coverage', '[[Interest cover]] = EBIT ÷ interest. A figure of 8 means profit covers interest eight times: comfortable. A figure near 1 leaves no room. Lenders and investors watch it. Cyclical businesses need more room than steady ones.',
       v_steps('EBIT', '÷ interest', '= cover'))
L.example('Worked example: two funding mixes', 'Assets **$1,000,000** earn **10%** ($100,000). A: all equity. B: **$500,000** debt at **5%** ($25,000 interest), the rest equity. Compare ROE (ignore tax).',
          v_steps('A: $100,000 ÷ $1,000,000 = **10%**', 'B: ($100,000 − $25,000) ÷ $500,000 = **15%**', 'Leverage lifted ROE, but a bad year hurts B more'))
L.guided(num('leverage-return', 'Assets $800,000 earn 9% ($72,000). All equity. ROE?', '72000 / 800000 * 100', '$72,000 ÷ $800,000 = 9%.', suffix='%', hint='Profit ÷ equity.'))
L.guided(num('leverage-return', 'Same assets, but $400,000 is debt at 4% ($16,000). ROE on the other $400,000?', '(72000 - 16000) / 400000 * 100', '$56,000 ÷ $400,000 = 14%.', suffix='%', hint='Profit after interest ÷ equity.'))
L.guided(num('interest-cover', 'EBIT $240,000, interest $60,000. Interest cover?', '240000 / 60000', '$240,000 ÷ $60,000 = 4.', hint='EBIT ÷ interest.'))
L.guided(mcq('leverage-risk', 'In a bad year EBIT falls to near interest. What does that mean?', ['Little room for error', ('Safe', 'Cover near 1 is thin.')], 0, 'Low cover signals risk.', hint='Cover near 1?'))
L.independent(num('leverage-return', 'Assets $600,000 earn 8% ($48,000), all equity. ROE?', '48000 / 600000 * 100', '$48,000 ÷ $600,000 = 8%.', suffix='%', d=2))
L.independent(num('leverage-return', '$300,000 is debt at 5% ($15,000). ROE on the $300,000 of equity?', '(48000 - 15000) / 300000 * 100', '$33,000 ÷ $300,000 = 11%.', suffix='%', d=2))
L.independent(num('interest-cover', 'EBIT $90,000, interest $45,000. Interest cover?', '90000 / 45000', '$90,000 ÷ $45,000 = 2.', d=2))
L.independent(sort('leverage-risk', 'More or less risk for shareholders?', ['More risk', 'Less risk'], [('Much more debt', 0), ('Interest cover near 1', 0), ('More equity funding', 1), ('High interest cover', 1)], 'Debt and thin cover add risk.', d=2))
L.apply('Check the cover', 'Find EBIT and interest expense in a real company\'s report. Work out interest cover.', 'Write it and say if it looks comfortable.')
L.recap('Debt is cheaper but adds risk.', 'Leverage magnifies returns up and down.', 'Interest cover shows the safety margin.')
L.review(num('interest-cover', 'EBIT $200,000, interest $50,000. Cover?', '200000 / 50000', '$200,000 ÷ $50,000 = 4.', d=1))
L.review(tf('leverage-risk', 'True or false: leverage only magnifies gains.', False, 'It magnifies losses too.'))
L.review(blank('leverage-return', 'Using borrowed money to boost equity returns is ___.', ['leverage', 'diversification'], 0, 'Leverage means borrowing to invest.'))
L.review(mcq('interest-cover', 'Low interest cover means…', ['Little room if profits fall', ('Lots of safety', 'No.'), ('No debt', 'No.')], 0, 'Profit barely covers interest.'))
print(L.write())
