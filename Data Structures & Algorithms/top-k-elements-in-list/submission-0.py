
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        freq = {}

        # Get the frequency of each element
        for n in nums:
            freq[n] = freq.get(n, 0) + 1

        # Create empty buckets
        bucket = []

        for i in range(len(nums) + 1):
            bucket.append([])

        # Group elements by frequency
        for num, count in freq.items():
            bucket[count].append(num)

        # Find the k most frequent elements
        res = []

        for i in range(len(bucket) - 1, 0, -1):
            for num in bucket[i]:
                res.append(num)

                if len(res) == k:
                    return res
