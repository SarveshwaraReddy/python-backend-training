import datetime
from django.core.exceptions import ValidationError

def validate_salary_not_negative(value):
    if value is not None and value < 0:
        raise ValidationError("Salary cannot be negative.")

def validate_joining_date_not_in_future(value):
    if value and value > datetime.date.today():
        raise ValidationError("Joining date cannot be in the future.")
