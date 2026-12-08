---
id: "2935"
slug: "maximum-strong-pair-xor-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","trie","array","hash-table","sliding-window"]
ac_rate: 43.291096752538394
likes: 20
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-strong-pair-xor-ii/"
leetcode_com_url: "https://leetcode.com/problems/maximum-strong-pair-xor-ii/"
---

# 2935. 找出强数对的最大异或值 II / Maximum Strong Pair XOR II

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 。如果一对整数 `x` 和 `y` 满足以下条件，则称其为 **强数对** ：

- `|x - y| <= min(x, y)`

你需要从 `nums` 中选出两个整数，且满足：这两个整数可以形成一个强数对，并且它们的按位异或（`XOR`）值是在该数组所有强数对中的 **最大值** 。

返回数组 `nums` 所有可能的强数对中的 **最大** 异或值。

**注意**，你可以选择同一个整数两次来形成一个强数对。

**示例 1：**

```
输入：nums = [1,2,3,4,5]
输出：7
解释：数组 nums 中有 11 个强数对：(1, 1), (1, 2), (2, 2), (2, 3), (2, 4), (3, 3), (3, 4), (3, 5), (4, 4), (4, 5) 和 (5, 5) 。
这些强数对中的最大异或值是 3 XOR 4 = 7 。
```

**示例 2：**

```
输入：nums = [10,100]
输出：0
解释：数组 nums 中有 2 个强数对：(10, 10) 和 (100, 100) 。
这些强数对中的最大异或值是 10 XOR 10 = 0 ，数对 (100, 100) 的异或值也是 100 XOR 100 = 0 。
```

**示例 3：**

```
输入：nums = [500,520,2500,3000]
输出：1020
解释：数组 nums 中有 6 个强数对：(500, 500), (500, 520), (520, 520), (2500, 2500), (2500, 3000) 和 (3000, 3000) 。
这些强数对中的最大异或值是 500 XOR 520 = 1020 ；另一个异或值非零的数对是 (5, 6) ，其异或值是 2500 XOR 3000 = 636 。
```

**提示：**

- `1 <= nums.length <= 5 * 104`
- `1 <= nums[i] <= 220 - 1`

## English Statement

You are given a **0-indexed** integer array `nums`. A pair of integers `x` and `y` is called a **strong** pair if it satisfies the condition:

- `|x - y| <= min(x, y)`

You need to select two integers from `nums` such that they form a strong pair and their bitwise `XOR` is the **maximum** among all strong pairs in the array.

Return *the **maximum*** `XOR` *value out of all possible strong pairs in the array* `nums`.

**Note** that you can pick the same integer twice to form a pair.

**Example 1:**

```
Input: nums = [1,2,3,4,5]
Output: 7
Explanation: There are 11 strong pairs in the array nums: (1, 1), (1, 2), (2, 2), (2, 3), (2, 4), (3, 3), (3, 4), (3, 5), (4, 4), (4, 5) and (5, 5).
The maximum XOR possible from these pairs is 3 XOR 4 = 7.
```

**Example 2:**

```
Input: nums = [10,100]
Output: 0
Explanation: There are 2 strong pairs in the array nums: (10, 10) and (100, 100).
The maximum XOR possible from these pairs is 10 XOR 10 = 0 since the pair (100, 100) also gives 100 XOR 100 = 0.
```

**Example 3:**

```
Input: nums = [500,520,2500,3000]
Output: 1020
Explanation: There are 6 strong pairs in the array nums: (500, 500), (500, 520), (520, 520), (2500, 2500), (2500, 3000) and (3000, 3000).
The maximum XOR possible from these pairs is 500 XOR 520 = 1020 since the only other non-zero XOR value is 2500 XOR 3000 = 636.
```

**Constraints:**

- `1 <= nums.length <= 5 * 104`
- `1 <= nums[i] <= 220 - 1`

## Hints

- Sort the array, now let `x <= y` which means `|x - y| <= min(x, y)` can now be written as `y - x <= x` or in other words, `y <= 2 * x`.
- If `x` and `y` have the same number of bits, try making`y`’s bits different from x if possible for each bit starting from the second most significant bit.
- If `y` has 1 more bit than `x` and `y <= 2 * x` use the idea about Digit DP to make `y`’s prefix smaller than `2 * x + 1` as well as trying to make each bit different from `x` using a Hashmap.
- Alternatively, use Trie data structure to find the pair with maximum `XOR`.

## Similar Questions

- [数组中两个数的最大异或值](https://leetcode.cn/problems/maximum-xor-of-two-numbers-in-an-array/) (Medium)
- [与数组中元素的最大异或值](https://leetcode.cn/problems/maximum-xor-with-an-element-from-array/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maximumStrongPairXor(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumStrongPairXor(vector<int>& nums) {
        
    }
};
```
