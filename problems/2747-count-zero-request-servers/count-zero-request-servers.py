class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        logs.sort(key=lambda log: log[1])
        sorted_queries = sorted((q, i) for i, q in enumerate(queries))

        result = [0] * len(queries)
        count = [0] * (n + 1)  # count[s] = ile logów serwera s jest w oknie
        active = 0             # ile serwerów ma co najmniej jeden log w oknie
        left = right = 0

        for q, idx in sorted_queries:
            # dodaj logi z czasem <= q
            while right < len(logs) and logs[right][1] <= q:
                server = logs[right][0]
                if count[server] == 0:
                    active += 1
                count[server] += 1
                right += 1

            # usuń logi z czasem < q - x
            while left < right and logs[left][1] < q - x:
                server = logs[left][0]
                count[server] -= 1
                if count[server] == 0:
                    active -= 1
                left += 1

            result[idx] = n - active

        return result

# Złożoność: czas O(L * log L + q * log q + L) (sortowania plus jedno przejście, bo każdy wskaźnik przesuwa się co najwyżej L razy), pamięć O(n + q).



# Wolne
# class Solution:
#     def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:

#         result = []
#         for query in queries:
#             start = query - x
#             end = query
#             received = [1] * n
#             for log in logs:
#                 if start <= log[1] and log[1] <= end:
#                     received[log[0]-1] = 0

#             result.append(sum(received))

#         return result