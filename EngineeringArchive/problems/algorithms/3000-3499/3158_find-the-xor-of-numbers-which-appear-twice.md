---
id: "3158"
slug: "find-the-xor-of-numbers-which-appear-twice"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation","array","hash-table"]
ac_rate: 79.58277737863081
likes: 36
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-xor-of-numbers-which-appear-twice/"
leetcode_com_url: "https://leetcode.com/problems/find-the-xor-of-numbers-which-appear-twice/"
---

# 3158. 求出出现两次数字的 XOR 值 / Find the XOR of Numbers Which Appear Twice

## 中文题目

给你一个数组 `nums` ，数组中的数字 **要么** 出现一次，**要么** 出现两次。

请你返回数组中所有出现两次数字的按位 `XOR` 值，如果没有数字出现过两次，返回 0 。

**示例 1：**

**输入：**nums = \[1,2,1,3\]

**输出：**1

**解释：**

`nums` 中唯一出现过两次的数字是 1 。

**示例 2：**

**输入：**nums = \[1,2,3\]

**输出：**0

**解释：**

`nums` 中没有数字出现两次。

**示例 3：**

**输入：**nums = \[1,2,2,1\]

**输出：**3

**解释：**

数字 1 和 2 出现过两次。`1 XOR 2 == 3` 。

**提示：**

- `1 <= nums.length <= 50`
- `1 <= nums[i] <= 50`
- `nums` 中每个数字要么出现过一次，要么出现过两次。

## English Statement

You are given an array `nums`, where each number in the array appears **either** once or twice.

Return the bitwise `XOR` of all the numbers that appear twice in the array, or 0 if no number appears twice.

**Example 1:**

**Input:** nums = \[1,2,1,3\]

**Output:** 1

**Explanation:**

The only number that appears twice in `nums` is 1.

**Example 2:**

**Input:** nums = \[1,2,3\]

**Output:** 0

**Explanation:**

No number appears twice in `nums`.

**Example 3:**

**Input:** nums = \[1,2,2,1\]

**Output:** 3

**Explanation:**

Numbers 1 and 2 appeared twice. `1 XOR 2 == 3`.

**Constraints:**

- `1 <= nums.length <= 50`
- `1 <= nums[i] <= 50`
- Each number in `nums` appears either once or twice.

## Hints

- The constraints are small. Brute force checking each value in the array.

## Similar Questions

- [只出现一次的数字](https://leetcode.cn/problems/single-number/) (Easy)
- [只出现一次的数字 II](https://leetcode.cn/problems/single-number-ii/) (Medium)
- [只出现一次的数字 III](https://leetcode.cn/problems/single-number-iii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def duplicateNumbersXOR(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int duplicateNumbersXOR(vector<int>& nums) {
        
    }
};
```
