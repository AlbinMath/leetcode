# LeetCode 2490: Circular Sentence

**LeetCode Problem #2490 — Circular Sentence**
Solve LeetCode Circular Sentence using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Circular Sentence |
| LeetCode | #2490 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
A **sentence** is a list of words that are separated by a** single** space with no leading or trailing spaces.

For example, `"Hello World"`, `"HELLO"`, `"hello world hello world"` are all sentences.

Words consist of **only** uppercase and lowercase English letters. Uppercase and lowercase English letters are considered different.

A sentence is **circular **if:

The last character of each word in the sentence is equal to the first character of its next word. 
 The last character of the last word is equal to the first character of the first word.

For example, `"leetcode exercises sound delightful"`, `"eetcode"`, `"leetcode eats soul" `are all circular sentences. However, `"Leetcode is cool"`, `"happy Leetcode"`, `"Leetcode"` and `"I like Leetcode"` are **not** circular sentences.

Given a string `sentence`, return `true`* if it is circular*. Otherwise, return `false`.

## Constraints
- `1 <= sentence.length <= 500`
- `sentence` consist of only lowercase and uppercase English letters and spaces.
- The words in `sentence` are separated by a single space.
- There are no leading or trailing spaces.

## Examples
### Example 1
- **Input:** `sentence = "leetcode exercises sound delightful"`
- **Output:** `true`
- **Explanation:** The words in sentence are ["leetcode", "exercises", "sound", "delightful"].
- leetcod e 's last character is equal to e xercises's first character.
- exercise s 's last character is equal to s ound's first character.
- soun d 's last character is equal to d elightful's first character.
- delightfu l 's last character is equal to l eetcode's first character.
The sentence is circular.

### Example 2
- **Input:** `sentence = "eetcode"`
- **Output:** `true`
- **Explanation:** The words in sentence are ["eetcode"].
- eetcod e 's last character is equal to e etcode's first character.
The sentence is circular.

### Example 3
- **Input:** `sentence = "Leetcode is cool"`
- **Output:** `false`
- **Explanation:** The words in sentence are ["Leetcode", "is", "cool"].
- Leetcod e 's last character is

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Circular Sentence**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `sentence = "leetcode exercises sound delightful"`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `true`.
4. **Verification:** The words in sentence are ["leetcode", "exercises", "sound", "delightful"].
- leetcod e 's last character is equal to e xercises's first character.
- exercise s 's last character is equal to s ound's first character.
- soun d 's last character is equal to d elightful's first character.
- delightfu l 's last character is equal to l eetcode's first character.
The sentence is circular.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Array.

## Pattern
**Array / General**

## Topics
- Array

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        if sentence[0] != sentence[-1]:
            return False
        for i, ch in enumerate(sentence):
            if ch == ' ' and sentence[i - 1] != sentence[i + 1]:
                return False
        return True
```

## Why This Works
By utilizing **Array / General**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [1451. Rearrange Words in a Sentence](../../1001-1500/1451-rearrange-words-in-a-sentence/)
- [1455. Check If a Word Occurs As a Prefix of Any Word in a Sentence](../../1001-1500/1455-check-if-a-word-occurs-as-a-prefix-of-any-word-in-a-sentence/)
- [1813. Sentence Similarity III](../../1501-2000/1813-sentence-similarity-iii/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/circular-sentence/)
