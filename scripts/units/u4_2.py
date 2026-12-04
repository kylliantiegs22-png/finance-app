import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
register_concepts({'payslip-lines': 'Reading a payslip', 'payg-withholding': 'Tax withheld from pay', 'tfn': 'Tax file number', 'super-on-payslip': 'Super on your payslip'})
register_terms({'payg withholding': 'Tax your employer takes out of each pay and sends to the ATO for you, based on your earnings and tax declaration.',
                'tfn': 'Tax file number: your personal ATO number. Give it to your employer and bank so you are not taxed at the highest rate.',
                'gross pay': 'Your pay before tax and other deductions come out.'})
SLIP = lambda: v_payslip('Bayside Primary School', 'Monthly pay · 2026-27',
                         [('Salary', 5000, 'earn'), ('Tax withheld (PAYG)', 802, 'deduct', 'payslip60kTaxMonthly'), ('Employer super (to fund)', 600, 'info', 'payslip60kSuperMonthly')], 4198)

L = Lesson('4.2', 'Your payslip', 'Read gross pay, PAYG withholding, super and net pay; know what a TFN does',
           sources=[('ATO: Tax rates – Australian residents', 'https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents'), ('ATO: Super guarantee', 'https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/super-guarantee')])
L.hook(slider('payslip-lines', 'Guess: a teacher on **$60,000** is paid **$5,000** a month before tax. After tax, roughly how much lands in the bank?', 3500, 5000, 100, f"5000 - {F['payslip60kTaxMonthly']}", 200,
              'About $4,198. Tax of around {{payslip60kTaxMonthly}} is taken out first. What reaches the bank is [[take-home pay]].', prefix='$'))
L.tryit(tf('tfn', 'True or false: if you don\'t give your employer your [[TFN]], tax is taken from your pay at a much higher rate.', True,
           'Without a TFN your employer must withhold at the top rate. Give it on day one and it only takes a minute.'))
L.core('Reading the lines', '[[Gross pay]] is what you earn before anything comes out. [[PAYG withholding]] is tax your employer sends to the ATO for you. What is left is **net pay**. Super is paid on top, to your fund.',
       v_steps('Gross pay: **$5,000**', 'Tax withheld: **− {{payslip60kTaxMonthly}}**', 'Net pay: **$4,198**', 'Super: $600, paid on top to your fund'))
L.core('Your TFN and tax declaration', 'Your tax file number tells the ATO which records to match. Give it to your employer, and fill in the tax-free threshold question **once**: claiming it on two jobs at the same time can leave you with a tax bill later. Keep your TFN private, like a bank PIN.',
       v_stat('Keep your TFN private', 'give it to your employer, bank and the ATO only'))
L.core('Check it every pay', 'Mistakes happen. Check your hours, gross pay and tax, and that super is paid at {{sgRate}}. Errors are easier to fix early than at the end of the year.',
       v_steps('Hours and pay rate right?', 'Tax in line with last pay?', 'Super at {{sgRate}} of earnings?'))
L.example('Worked example: a teacher\'s pay', 'A teacher at a school earns **$60,000** a year, paid monthly. Here is the payslip, using 2026-27 rates and rounded to the dollar.', SLIP())
L.guided(tap('payslip-lines', 'Tap the line that is the tax your employer sent to the ATO for you.', SLIP(), 1, 'The PAYG line is the tax withheld and sent on your behalf.', hint='It is a deduction, and not the super.'))
L.guided(num('payslip-lines', 'Gross pay $5,000, tax withheld {{payslip60kTaxMonthly}}. What is net pay?', f"5000 - {F['payslip60kTaxMonthly']}", '$5,000 − {{payslip60kTaxMonthly}} = $4,198.', prefix='$', hint='Gross minus tax.'))
L.guided(num('super-on-payslip', 'Super at the guarantee rate on a $5,000 monthly salary?', f"5000 * {F['sgRate']} / 100", '$5,000 × 12% = $600.', prefix='$', hint='12% of $5,000.'))
L.guided(mcq('payg-withholding', 'Where does withheld tax go?', ['To the ATO, counted towards your yearly tax', ('Into your savings', 'Withheld tax is not saved for you.'), ('To your employer', 'They only pass it on.')], 0, 'It counts toward your yearly tax bill, and your return squares it up.', hint='Who is the tax paid to?'))
L.independent(num('payslip-lines', 'A fortnightly gross of $2,300 has $350 of tax withheld. What is net pay?', '2300 - 350', '$2,300 − $350 = $1,950.', prefix='$'))
L.independent(num('payg-withholding', 'Tax of {{payslip60kTaxMonthly}} a month over a year (12 months) comes to about how much?', '802 * 12', '{{payslip60kTaxMonthly}} × 12 = $9,624, close to the $9,620 a year worked out from the tax rates.', prefix='$', d=2))
L.independent(num('super-on-payslip', 'Super at the guarantee rate on a $3,000 monthly salary?', f"3000 * {F['sgRate']} / 100", '$3,000 × 12% = $360.', prefix='$', d=2))
L.apply('Open a payslip', 'Find a real payslip (yours or a family member\'s) or use a sample. Match each line to **gross**, **tax**, **super** and **net**.', 'Check the super rate against **{{sgRate}}**.')
L.recap('Gross pay minus withheld tax equals net pay.', 'Employer super is paid on top, to your fund.', 'Give your TFN to employers and keep it private.')
L.review(num('payslip-lines', 'Gross $1,800, tax $270. Net pay?', '1800 - 270', '$1,800 − $270 = $1,530.', prefix='$', d=1))
L.review(tf('super-on-payslip', 'True or false: employer super comes out of your take-home pay.', False, 'Under the guarantee it is paid on top of your pay, not taken from it.'))
L.review(mcq('tfn', 'Who should have your TFN?', ['Your employer, bank and the ATO', ('Anyone who asks', 'Keep it private.'), ('Social media friends', 'Never post it.')], 0, 'Share it only with trusted parties.'))
L.review(blank('payg-withholding', 'PAYG stands for pay as you ___.', ['go', 'grow'], 0, 'PAYG = pay as you go.'))
print(L.write())
