"""PROJECT: Age Calculator📅
DESCRIPTION:
this script calculates your exact age in years,months,week,days,hoursand minutes.
you have to enter your birth year,birth month and birth date.
it calculates your age by using built-in datetime module.
"""

from datetime import datetime

# input section
year = int(input("Enter your birth year : "))
month = int(input("Enter your birth month : "))
day = int(input("Enter your birth day : "))

# create date object for birthdate
birth_date = datetime(year, month, day)
# get current date and time
today = datetime.now()

# calculate difference
age = today - birth_date

# total values
total_days = age.days
total_weeks = total_days // 7
total_months = total_days // 30
total_years = total_days // 365
total_hours = total_days * 24
total_minutes = total_hours * 60

# display results
print("\nYour Age:")
print("Years  :", total_years)
print("Months :", total_months)
print("Weeks  :", total_weeks)
print("Days   :", total_days)
print("Hours  :", total_hours)
print("Minutes:", total_minutes)
