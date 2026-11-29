from typing import List

def read_integers() -> List[int]:
    x=input().split(",")
    return [int(i) for i in x]

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
