from math import sqrt

num = sqrt(25)
print(num)

import os

print(os.getcwd()) # Get the current working directory
if not os.path.exists("Reports"):
    os.mkdir("Reports")  # make directory - create a folder

from datetime import datetime

print(datetime.now())