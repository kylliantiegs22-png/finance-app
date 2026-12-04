import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASIC Moneysmart: Wills and super', 'https://moneysmart.gov.au/'), ('Queensland Government: Wills and estates', 'https://www.qld.gov.au/')]
register_concepts({'wills': 'What a will does', 'power-of-attorney': 'Powers of attorney', 'super-nomination': 'Super death benefit nominations'})
register_terms({'will': 'A legal document that says who gets your assets and who looks after your affairs after you die.',
                'executor': 'The person you name in your will to carry it out.',
                'power of attorney': 'A legal document that lets someone you trust make decisions for you if you cannot.',
                'binding nomination': 'A direction to your super fund to pay your super to named people. It must be valid and kept up to date.'})

L = Lesson('8.6', 'Wills and estate basics', 'Explain what a will, a power of attorney and a super nomination each do', sources=SRC)
L.hook(mcq('wills', 'Guess: if someone dies without a [[will]], who decides who gets their assets?', ['State law, by a set order', ('Their closest friend', 'The law decides.'), ('The bank', 'Not the bank.')], 0, 'Without a will, state law sets who inherits.'))
L.tryit(tf('super-nomination', 'True or false: your super automatically follows your will.', False, 'It is usually paid under your fund\'s rules and any nomination, not your will.'))
L.core('A will', 'A [[will]] says who gets what and who is your [[executor]]. Without one, state law decides, which may not match your wishes. Have one once you own anything or others rely on you.',
       v_steps('Write a will', 'Name an executor', 'Sign and witness it properly', 'Keep it safe and update it'))
L.core('Powers of attorney', 'A [[power of attorney]] lets someone you trust handle your money or health decisions if you lose capacity. A will only acts after death, so this covers life. Choose someone reliable and talk to them first.',
       v_compare(('Will', ['After death', 'Who inherits']), ('Power of attorney', ['While alive', 'Decisions if you cannot'])))
L.core('Super sits outside your will', 'Super usually does not pass through your will. Your fund pays it under its rules, often to dependants. A [[binding nomination]] tells the fund who to pay, and it can expire or need renewal. Check your fund\'s rules.',
       v_stat('Super ≠ estate', 'nominate separately'))
L.example('Worked example: Tom\'s plan', 'Tom has a **$20,000** car and savings, a **$120,000** super balance and a partner. He wants everything to go to her. What should he check?',
          v_steps('Will: names his partner and an executor', 'Super: **binding nomination** to her', 'Power of attorney: someone trusted'))
L.guided(tf('wills', 'True or false: a will should be reviewed after a marriage, separation or child.', True, 'Life changes can make an old will wrong.', hint='Think of life events.'))
L.guided(mcq('super-nomination', 'Where do you tell your fund who should get your super?', ['A nomination with the fund', ('Only in your will', 'Super often sits outside the will.')], 0, 'Nominate with the fund.', hint='Which document does the fund read?'))
L.guided(num('wills', 'Estate: $20,000 savings, $150,000 super (outside the will), $30,000 car. Assets passing under the will?', '20000 + 30000', '$20,000 + $30,000 = $50,000.', prefix='$', hint='Leave out the super.'))
L.guided(mcq('power-of-attorney', 'A power of attorney is mainly used…', ['While you are alive but cannot decide', ('After you die', 'That is a will.')], 0, 'It covers incapacity.', hint='Before or after death?'))
L.independent(num('wills', 'Assets: $400,000 home, $60,000 savings, $200,000 super (outside the will). Total passing under the will?', '400000 + 60000', '$460,000 (super excluded).', prefix='$', d=2))
L.independent(match('wills', 'Match each document to its job.', [('Will', 'Who inherits'), ('Executor', 'Carries out the will'), ('Power of attorney', 'Decisions while alive'), ('Binding nomination', 'Who gets your super')], 'Each does a different job.', d=1))
L.independent(order('wills', 'Order of steps.', ['Decide who gets what', 'Name an executor', 'Sign and witness the will', 'Review after life changes'], 'Plan, appoint, sign, review.', d=2))
L.apply('Check your paperwork', 'Check whether you have a will, a power of attorney and a super nomination.', 'Write one to organise this month.')
L.recap('A will decides who inherits.', 'A power of attorney acts while you are alive.', 'Super needs its own nomination.')
L.review(tf('wills', 'True or false: a will is only for the wealthy.', False, 'Anyone with assets or dependants benefits.'))
L.review(blank('wills', 'The person who carries out a will is the ___.', ['executor', 'broker'], 0, 'The executor carries out the will.'))
L.review(num('wills', '$80,000 savings and $40,000 car under a will. Total?', '80000 + 40000', '$80,000 + $40,000 = $120,000.', prefix='$', d=1))
L.review(mcq('super-nomination', 'A binding nomination tells…', ['Your fund who to pay your super to', ('The bank who owns the house', 'Not related.'), ('The ATO your tax rate', 'No.')], 0, 'It directs your fund.'))
print(L.write())
