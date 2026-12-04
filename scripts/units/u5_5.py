import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SG = F['sgRate']; CC = F['concessionalCap']; NC = F['nonConcessionalCap']
SUP = [('ATO: Key superannuation rates and thresholds', 'https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/super-guarantee'), ('ASIC Moneysmart: Super contributions', 'https://moneysmart.gov.au/')]
register_concepts({'concessional-contribs': 'Concessional contributions', 'non-concessional-contribs': 'Non-concessional contributions', 'contribution-caps': 'Contribution caps', 'cap-room': 'Room under the cap'})
register_terms({'concessional contribution': 'A before-tax super contribution, such as employer super or salary sacrifice. It is taxed in the fund, and counts towards the concessional cap.',
                'non-concessional contribution': 'An after-tax super contribution from your own money. It is not taxed again going in, and counts towards a separate cap.',
                'contributions cap': 'The most you can put into super each year with its tax benefits. Going over means extra tax.'})

L = Lesson('5.5', 'Contributions and caps', 'Tell concessional from non-concessional contributions and know the caps exist', sources=SUP)
L.hook(slider('contribution-caps', 'Guess: the yearly cap on **concessional** (before-tax) super contributions is closest to…', 10000, 60000, 2500, f'{CC}', 5000,
              '{{concessionalCap}}. Employer super counts towards it, so the cap is shared between you and your employer.', prefix='$'))
L.tryit(tf('concessional-contribs', 'True or false: your employer\'s super guarantee payments count towards the [[concessional cap|contributions cap]].', True,
           'Employer payments are concessional contributions, so they use up part of your yearly cap.'))
L.core('Two kinds of contribution', 'A [[concessional contribution]] goes in **before tax**: employer super and salary sacrifice. A [[non-concessional contribution]] is made from **after-tax** money you already own. They have different taxes and different yearly caps.',
       v_compare(('Concessional', ['Before tax', 'Employer, salary sacrifice']), ('Non-concessional', ['After tax', 'Your own savings'])))
L.core('The yearly caps', 'Each year the concessional cap is {{concessionalCap}} and the non-concessional cap is {{nonConcessionalCap}} (2026-27). Both include everything put in for you. Cross a cap and you can face extra tax. The caps change from time to time, so check the ATO each 1 July.',
       v_steps('Concessional cap: **{{concessionalCap}}**', 'Non-concessional cap: **{{nonConcessionalCap}}**', 'Check the ATO each 1 July'))
L.core('Counting your room', 'Room under the concessional cap is the cap minus what your employer already pays (and any other before-tax amounts). Only add extra if you have room. On a high salary the employer\'s {{sgRate}} can use up most of it.',
       v_steps('Cap − employer super = room', 'Extra before-tax amounts go in the room', 'Stay under the cap'))
L.example('Worked example: Ravi\'s room', 'Ravi, a young professional, earns **$100,000**. His employer pays {{sgRate}}, which is **$12,000**. How much room is left under the concessional cap?',
          v_steps('Employer super: $100,000 × 12% = **$12,000**', 'Cap: **{{concessionalCap}}**', 'Room: {{concessionalCap}} − $12,000 = **$20,500**'))
L.guided(num('cap-room', 'Ravi\'s employer pays $12,000. Room under the concessional cap?', f'{CC} - 12000', '{{concessionalCap}} − $12,000 = $20,500.', prefix='$', hint='Cap minus employer super.'))
L.guided(num('concessional-contribs', 'Employer super on a $100,000 salary at the guarantee rate?', f'100000 * {SG} / 100', '$100,000 × 12% = $12,000.', prefix='$', hint='12% of $100,000.'))
L.guided(sort('concessional-contribs', 'Sort each contribution type.', ('Concessional (before tax)', 'Non-concessional (after tax)'),
              [('Employer super guarantee', 0), ('Salary sacrifice', 0), ('Transfer from your savings', 1), ('Personal contribution you do not claim', 1)],
              'Before-tax amounts go via your employer or are claimed as a deduction. Money from your own bank account that you do not claim is after-tax.', hint='Was tax already paid on the money?'))
L.guided(mcq('contribution-caps', 'What happens if you go over a cap?', ['You may pay extra tax', ('Nothing happens', 'Caps exist to limit tax benefits.'), ('The extra is returned with a bonus', 'There is no bonus.')], 0, 'Excess contributions can attract extra tax.', hint='Why do caps exist?'))
L.guided(tf('non-concessional-contribs', 'True or false: a non-concessional contribution is made from money that has already been taxed.', True, 'It comes from your after-tax savings, so it is not taxed again going in.', hint='Think after-tax money.'))
L.independent(num('cap-room', 'A worker earns $60,000 and the employer pays 12%. Room under the concessional cap?', f'{CC} - 60000 * {SG} / 100', '{{concessionalCap}} − $7,200 = $25,300.', prefix='$', d=2))
L.independent(num('cap-room', 'A worker already put $45,000 of after-tax savings in this year. Room left under the non-concessional cap?', f'{NC} - 45000', '{{nonConcessionalCap}} − $45,000 = $85,000.', prefix='$', d=2))
L.independent(num('cap-room', 'Employer super is $12,000 and a worker salary-sacrifices $25,000. By how much is the cap exceeded?', f'12000 + 25000 - {CC}', '$37,000 − {{concessionalCap}} = $4,500 over the cap.', prefix='$', d=3))
L.apply('Check your room', 'Add up what has gone into your super this year from all sources. Check your fund or ATO account online and compare it with the cap.', 'Write your **room** under the cap.')
L.recap('Concessional is before tax; non-concessional is after tax.', 'Each has a yearly cap: {{concessionalCap}} and {{nonConcessionalCap}} in 2026-27.', 'Employer super counts towards the concessional cap.')
L.review(num('cap-room', 'Cap {{concessionalCap}}, employer super $9,000. Room?', f'{CC} - 9000', '{{concessionalCap}} − $9,000 = $23,500.', prefix='$', d=1))
L.review(tf('concessional-contribs', 'True or false: salary sacrifice is a concessional contribution.', True, 'It is paid from before-tax pay.'))
L.review(blank('non-concessional-contribs', 'After-tax contributions are called non-___.', ['concessional', 'preserved'], 0, 'Non-concessional contributions are made from after-tax money.'))
L.review(mcq('contribution-caps', 'Caps limit…', ['How much goes in with tax benefits each year', ('Your salary', 'They do not limit pay.'), ('Fund fees', 'Different thing.')], 0, 'Caps limit tax-favoured contributions.'))
print(L.write())
