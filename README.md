# UK Net Salary Calculator

Estimates annual and monthly take-home pay for a UK salary, accounting for income tax, National Insurance, pension contributions, and student loan repayments.

## Deductions covered

- **Income tax** — with marginal bands and personal allowance taper for incomes over £100,000
- **National Insurance** — Class 1 employee contributions
- **Pension** — auto-enrolment minimum (5% on qualifying earnings between £6,240 and £50,270)
- **Student loan** — Plan 2 repayments (9% on income above £27,295)

## Usage

```python
calculate(salary, pension=False, student_loan=False)
```

```python
# Basic
calculate(35000)

# With pension
calculate(35000, pension=True)

# With pension and student loan
calculate(35000, pension=True, student_loan=True)
```

## Running the project

```bash
uv run python main.py
```

## Assumptions and limitations

- England-based taxpayer (Scotland and Wales have different income tax rates)
- Student loan uses Plan 2 only
- Pension assumes a standard workplace pension (relief at source), not salary sacrifice
- Does not account for benefits in kind, marriage allowance, or other niche deductions