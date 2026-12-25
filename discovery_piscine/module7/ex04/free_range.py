
import sys

if len(sys.argv) != 3:
    print("none")
else:
    try:
        start = int(sys.argv[1])
        end = int(sys.argv[2])
        if start < end:
            arr = list(range(start, end + 1))
            print(arr)
        else:
            print("none")
    except ValueError:
        print("none")