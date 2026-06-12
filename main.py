"""
UK Net Salary Calculator
Estimates annual and monthly take-home pay after income tax, National Insurance,
pension contributions, and student loan repayments. Assumes England-based taxpayer.
"""

PENSION_LOWER = 6240
PENSION_UPPER = 50270
PENSION_RATE  = 0.05

STUDENT_THRESHOLD = 27295 # Using plan 2 only, for simplicity
STUDENT_RATE = 0.09

NI_BANDS = [
    (12570, 0.0),
    (50270, 0.08),
    (float('inf'), 0.02)
]

def calculate_pension(salary):
    qualifying_earnings = max(0, min(salary, PENSION_UPPER) - PENSION_LOWER)
    return qualifying_earnings * PENSION_RATE

def get_income_tax_bands(salary):
    first_t = max(0, 12570 - max(0, (salary - 100000) / 2))

    income_bands = [
        (first_t, 0.0),
        (50270, 0.20),
        (125140, 0.40),
        (float('inf'), 0.45)
    ]

    return income_bands


def calculate_tax(money, bands):
    tax = 0
    prev_threshold = 0
    for threshold, rate in bands:
        if money <= prev_threshold:
            break
        taxable = min(money, threshold) - prev_threshold
        tax += taxable * rate
        prev_threshold = threshold
    
    return tax

def calculate(salary, pension=False, student_loan=False):

    student_deduction = round(max(0, (salary - STUDENT_THRESHOLD)) * STUDENT_RATE, 2) if student_loan else 0
    pension_contribution = calculate_pension(salary) if pension else 0
    taxable_salary = salary - pension_contribution
    income_tax = round(calculate_tax(taxable_salary, get_income_tax_bands(taxable_salary)), 2)
    ni_tax = round(calculate_tax(salary, NI_BANDS), 2)
    
    net = round(salary - income_tax - ni_tax - pension_contribution - student_deduction, 2)

    print(f'Income tax:           £{income_tax}')
    print(f'National insurance:   £{ni_tax}')
    if pension:
        print(f'Pension contribution: £{pension_contribution}')
    if student_loan:
        print(f'Student loan repayment: £{student_deduction}')


    return f'Net Income: £{net} per year and £{net//12} per month'


def main():

    print(calculate(35000, pension=True))

if __name__ == "__main__":
    main()