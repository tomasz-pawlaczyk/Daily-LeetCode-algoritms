class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        # dp[i] - pierwsze 'i' liter da się ułożyć ze słów ze słownika
        dp = [0] * (len(s) + 1)
        dp[0] = 1

        # s = "leetcode", wordDict = ["leet", "code"]
        # litery:    l e e t c o d e
        # indeks:  0 1 2 3 4 5 6 7 8
        # dp:      1 0 0 0 1 0 0 0 1   <- "leet" skacze z 0 na 4, "code" z 4 na 8

        for i in range(len(s) + 1):
            if dp[i] == 1:
                for word in wordDict:
                    if s.startswith(word, i):
                        dp[i + len(word)] = 1
        
        return bool(dp[-1])