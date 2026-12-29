class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # create a dict that stores char count for each string
        anagram = defaultdict(list)

        #loop through each string in the list of strings
        for string in strs:
            #represents the key
            # create an array of size 26 for each letter in the alphabet
            count = [0] * 26
            #loop through each character inside of the string and check its spot in the array and count how many times it appears
            for char in string:
                count[ord(char) - ord("a")] += 1
            #append string (value) to the count (key) 
            anagram[tuple(count)].append(string)
        #return all the values as a list
        return list(anagram.values())
            


        