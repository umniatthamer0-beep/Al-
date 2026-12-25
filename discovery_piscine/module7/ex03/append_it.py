
import sys

params = sys.argv[1:]

if len(params) == 0:
    print("none")
else:
    for param in params:
        if param.find("ism", len(param) - 3) == -1:
            print(param + "ism")