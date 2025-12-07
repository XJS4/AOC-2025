from math import fabs

file = open("input-1.txt")#
inputs = file.readlines()
file.close()

DIAL_NUM = 50 # The dial starts at 50
total_zero = 0
dial_nums = []

for i in range(len(inputs)):
     inputs[i] = inputs[i].strip()
     # Removes all newlines at the end of each operation.

def to_int(num):
     try:
          int(num)
     except ValueError:
          return 0
     else:
          return int(num)

for value in inputs:
     if DIAL_NUM == 0:
          total_zero += 1

     if value[0] == "R":
          DIAL_NUM += int(value[1:])
     elif value[0] == "L":
          DIAL_NUM -= int(value[1:])

     if DIAL_NUM >= 100:
          DIAL_NUM -= (100 * int(str(DIAL_NUM)[:-2]))
     elif DIAL_NUM < 0:
          abs_DIAL_NUM = int(fabs(DIAL_NUM))
          DIAL_NUM = 100 - (abs_DIAL_NUM - (100 * to_int(str(abs_DIAL_NUM)[:-2])))
          if DIAL_NUM == 100:
               DIAL_NUM = 0

     print(DIAL_NUM)
     dial_nums.append(DIAL_NUM)

print(f"The combination reached zero {total_zero} times.")

bad_nums_count = 0
bad_nums = []
negatives = 0

for i in range(len(dial_nums)):
     if len(str(dial_nums[i])) > 2:
          bad_nums_count += 1
          bad_nums.append([dial_nums[i], i])
     if dial_nums[i] < 0:
          negatives += 1

print(bad_nums)
print(f"The number of numbers longer than 2 digits was {bad_nums_count}")
print(f"The number of negative numbers was {negatives}")