class Solution(object):
    def secondHighest(self, s):
        largest = -1
        second = -1
        for ch in s:
            if "0" <= ch <= "9":
                d = int(ch)
                if d > largest:
                    second = largest
                    largest = d
                elif d != largest and d > second:
                    second = d
        return second