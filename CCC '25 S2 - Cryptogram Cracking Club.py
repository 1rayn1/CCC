#Ok its obvious for this problem we had to use the mod operator to get in the final constraints
#the only question i have is if i need to roll out the string and then use it or if there's a more efficient way
import bisect
s = input().strip()
c = int(input())

letters = []
counts = []

num = ""
for ch in s:
    if ch.isalpha():
        letters.append(ch)
        if num:
            counts.append(int(num))
            num = ""
    else:
        num += ch

counts.append(int(num))

prefix = [0]
for x in counts:
    prefix.append(prefix[-1] + x)

m = c % prefix[-1]


i = bisect.bisect_right(prefix, m) - 1
print(letters[i])
