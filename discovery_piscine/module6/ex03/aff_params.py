
import sys

parameters = sys.argv[1:]

if len(parameters) >= 2:
    for parameter in reversed(parameters):
        print(parameter)
else:
    print("none")
