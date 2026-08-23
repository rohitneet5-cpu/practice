# digital clock 

import datetime

now = datetime.datetime.now()

time = now.strftime("%H:%M:%S")

print("Current time:", time)
