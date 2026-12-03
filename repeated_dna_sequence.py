'''
187 Repeated DNA Sequence
https://leetcode.com/problems/repeated-dna-sequences/description/

The DNA sequence is composed of a series of nucleotides abbreviated as 'A', 'C', 'G', and 'T'.

    For example, "ACGAATTCCG" is a DNA sequence.

When studying DNA, it is useful to identify repeated sequences within the DNA.

Given a string s that represents a DNA sequence, return all the 10-letter-long sequences (substrings) that occur more than once in a DNA molecule. You may return the answer in any order.

Example 1:
Input: s = "AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT"
Output: ["AAAAACCCCC","CCCCCAAAAA"]

Example 2:
Input: s = "AAAAAAAAAAAAA"
Output: ["AAAAAAAAAA"]

Constraints:
1 <= s.length <= 10^5
s[i] is either 'A', 'C', 'G', or 'T'.

Solution
1. Sliding Window w/ Hashing
We go through the string from left to right grabbing every K-character (here K = 10) long substring. We add the substring to a hash set h.  If the substring was already added to h before, we add it to another hash set result (which stores all substrings with freq count > 1). Note that we could not have used a list for the result since the list would have appended multiple instances (specifically, freq count - 1 instances) of substrings whose freq count > 1.
Time: O(min(N-K,K)*10) = O(min(N-K,K)), Space: O(min(N-K,K)*10) = O(min(N-K,K))
https://youtu.be/kgKcuTIv6wk?t=4270

2. Sliding Window w/ Rolling Hash (Robin-Karp Rolling Hash)
Similar to Solution 1 except that we can store the K-length substring
by calculating a rolling hash key (an integer) which takes O(1) time instead of copying the substring which takes O(K) time. Moreover, converting the K-length substrings as keys of a hash map takes O(K) since internally a hash key has to be computed for the entire K-length substring.

The rolling hash avoids this K computations by adjusting the hash key in 2 steps. It decreases the contribution of outgoing character and increases the contribution of the incoming character in the sliding window.
Time: O(min(N-K,K)) = O(min(N-K,K)), Space: O(min(N-K,K)) = O(min(N-K,K))
https://youtu.be/bqCaAYsMhus?t=3401

'''
from typing import List
from collections import defaultdict

def findRepeatedDnaSequences_1(s: str) -> List[str]:
    if not s:
        return []
    N = len(s)
    K = 10
    if N < K:
        return []

    h, result = set(), set()
    for i in range(N): #  i is the left end of sliding window

        # sliding window of length K = i, i+1, ..., i+K-1
        if i + (K-1) > N-1: # if right end of window > last index of string
            break
        substr = s[i:i+K] # O(10)
        if substr in h:
            result.add(substr) # substrings with freq count > 1
        h.add(substr) # substrings with freq count = 1

    return list(result)

def findRepeatedDnaSequences_2(s: str) -> List[str]:
    if not s:
        return []
    N = len(s)
    K = 10
    if N < K:
        return []

    char_to_int = {'A': 1, 'C': 2, 'G': 3, 'T': 4}
    base = len(char_to_int)
    h, result = set(), set()
    hash_key = 0

    # contribution of the first char in the K-length substring
    const = base**(K-1) # since alphabet size = 4 ([A, T, C, G])

    for i in range(N): # i is the right end of sliding window

        # sliding window of length K = i-(K-1), i-(K-2), ..., i
        # incoming char = s[i] (latest char added to window)
        # outgoing char = s[i-K] (oldest char leaving out of window)

        # 1. Remove outgoing character once window exceeds size K
        if i > K-1:
            outchar = s[i-K]
            hash_key = hash_key - char_to_int[outchar]*const # O(1)

        # 2. Adjust hash key to add incoming character
        inchar = s[i]
        hash_key = hash_key*4 + char_to_int[inchar] # O(1)

        # 3. Record hash once we have a full window of length K
        if i >= K -1:
            if hash_key in h:
                result.add(s[i-(K-1):i+1]) # substrings with freq count > 1
            h.add(hash_key) # substrings with freq count = 1

    return list(result)

def run_tests():
    tests = [("AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT", ["AAAAACCCCC", "CCCCCAAAAA"]),
             ("AAAAAAAAAAAAA", ["AAAAAAAAAA"]),
    ]
    for test in tests:
        s, ans = test[0], test[1]
        print(f'\ns: {s}')
        for method in [1, 2]:
            if method == 1:
                result = findRepeatedDnaSequences_1(s)
            elif method == 2:
                result = findRepeatedDnaSequences_2(s)
            print(f"Method {method}: result = {result}")
            passed = (sorted(ans) == sorted(result))
            assert passed == True, f"Test case failed"
            print(f"Pass: {passed}")
    print(f"\nDONE")

run_tests()