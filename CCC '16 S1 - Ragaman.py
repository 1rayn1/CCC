s1 = input().strip()
s2 = input().strip()

if len(s1) != len(s2):
    print("N")

else:
    freq1 = [0] * 26
    freq2 = [0] * 26

    for ch in s1:
        freq1[ord(ch) - ord('a')] += 1

    for ch in s2:
        if ch != '*':
            freq2[ord(ch) - ord('a')] += 1

    if all(freq2[i] <= freq1[i] for i in range(26)):
        print("A")
    else:
        print("N")