class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #create a hashmap to get the number and the number of times it appears
        seen = {}

        #create a 2d array. Each row in the array number of times it appears and each column its value 
        freq = [[]for i in range(len(nums) + 1)]
        # loop through nums and add nums and count number of times it appears
        for number in nums:
            seen[number] = 1 + seen.get(number, 0)

        # go through each key value pair in the hashmap and add the row which is the count to the column wheich is the specific number
        for number, count in seen.items():
            freq[count].append(number)
        
        res = []
        # go backwards through the array and append the last k elements into res and return it
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res
