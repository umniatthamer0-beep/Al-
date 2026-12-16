
import sys
import re

parameters = sys.argv[1:]

if len(parameters) == 2:
    keyword = parameters[0]
    text = parameters[1]

    matches = re.findall(re.escape(keyword), text)

    if len(matches) > 0:
        print(len(matches))
    else:
        print("none")
else:
    print("none")
