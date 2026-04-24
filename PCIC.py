principle = 0 
rate = 0 
time = 0 

while True:
  principle = float(input('Enter principle: '))
  if principle < 0:
    ('habibi ur principle cant be less than 0')

while True:
  rate = float(input('Enter rate: '))
  if rate < 0:
    ('habibi ur rate cant be less than 0')

while time <= 0:
  time = float(input('Enter time(in years): '))
  if time <= 0:
    ('habibi ur time cant be less than or equal to 0 years wth')

final_ammount = principle * pow((1+ rate/100), time)
(f'Balance after {time} years is : &{round(final_ammount, 2)} AED')
