
import sys

if len(sys.argv) != 2:
    print("none")
else:
    text = sys.argv[1]
    count_z = 0
    for char in text:
        if char == 'z':
            count_z += 1
    if count_z == 0:
        print("none")
    else:
        print('z' * count_z)