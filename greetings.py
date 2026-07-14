"""PROJECT:Greeting Assistant
DESCRIPTIOIN:
  a simple user interaction script that takes user name as input and greet according to that current time.
  it will display messages like "Good morning","good evening","good night"
  if the currernt time is later than 12 am it wll show a sleep remainder....
"""
import time

name = input("Enter your name: ")
hour = int(time.strftime("%H"))
current_time = time.strftime("%I:%M %p")  # 12-hour format with AM/PM

if 5 <= hour < 12:
    print(f"Good morning {name}! It is {current_time} now.")
elif 12 <= hour < 18:
    print(f"Good evening {name}! It is {current_time} now.")
elif 18 <= hour < 23:
    print(f"Good night {name}! It is {current_time} now.")
    
else:  # 23, 0–4
    print(f"Why are you awake, {name}? It is {current_time}. Go to sleep!!")