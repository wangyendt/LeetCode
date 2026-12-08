---
id: "2275"
slug: "largest-combination-with-bitwise-and-greater-than-zero"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","hash-table","counting"]
ac_rate: 73.63913655560769
likes: 87
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/largest-combination-with-bitwise-and-greater-than-zero/"
leetcode_com_url: "https://leetcode.com/problems/largest-combination-with-bitwise-and-greater-than-zero/"
---

# 2275. 按位与结果大于零的最长组合 / Largest Combination With Bitwise AND Greater Than Zero

## 中文题目

对数组 `nums` 执行 **按位与** 相当于对数组 `nums` 中的所有整数执行 **按位与** 。

- 例如，对 `nums = [1, 5, 3]` 来说，按位与等于 `1 & 5 & 3 = 1` 。
- 同样，对 `nums = [7]` 而言，按位与等于 `7` 。

给你一个正整数数组 `candidates` 。计算 `candidates` 中的数字每种组合下 **按位与** 的结果。

返回按位与结果大于 `0` 的 **最长** 组合的长度*。*

**示例 1：**

```
输入：candidates = [16,17,71,62,12,24,14]
输出：4
解释：组合 [16,17,62,24] 的按位与结果是 16 & 17 & 62 & 24 = 16 > 0 。
组合长度是 4 。
可以证明不存在按位与结果大于 0 且长度大于 4 的组合。
注意，符合长度最大的组合可能不止一种。
例如，组合 [62,12,24,14] 的按位与结果是 62 & 12 & 24 & 14 = 8 > 0 。
```

**示例 2：**

```
输入：candidates = [8,8]
输出：2
解释：最长组合是 [8,8] ，按位与结果 8 & 8 = 8 > 0 。
组合长度是 2 ，所以返回 2 。
```

**提示：**

- `1 <= candidates.length <= 105`
- `1 <= candidates[i] <= 107`

## English Statement

The **bitwise AND** of an array `nums` is the bitwise AND of all integers in `nums`.

- For example, for `nums = [1, 5, 3]`, the bitwise AND is equal to `1 & 5 & 3 = 1`.
- Also, for `nums = [7]`, the bitwise AND is `7`.

You are given an array of positive integers `candidates`. Compute the **bitwise AND** for all possible **combinations** of elements in the `candidates` array.

Return *the size of the **largest** combination of* `candidates` *with a bitwise AND **greater** than* `0`.

**Example 1:**

```
Input: candidates = [16,17,71,62,12,24,14]
Output: 4
Explanation: The combination [16,17,62,24] has a bitwise AND of 16 & 17 & 62 & 24 = 16 > 0.
The size of the combination is 4.
It can be shown that no combination with a size greater than 4 has a bitwise AND greater than 0.
Note that more than one combination may have the largest size.
For example, the combination [62,12,24,14] has a bitwise AND of 62 & 12 & 24 & 14 = 8 > 0.
```

**Example 2:**

```
Input: candidates = [8,8]
Output: 2
Explanation: The largest combination [8,8] has a bitwise AND of 8 & 8 = 8 > 0.
The size of the combination is 2, so we return 2.
```

**Constraints:**

- `1 <= candidates.length <= 105`
- `1 <= candidates[i] <= 107`

## Hints

- For the bitwise AND to be greater than zero, at least one bit should be 1 for every number in the combination.
- The candidates are 24 bits long, so for every bit position, we can calculate the size of the largest combination such that the bitwise AND will have a 1 at that bit position.

## Similar Questions

- [统计按位或能得到最大值的子集数目](https://leetcode.cn/problems/count-number-of-maximum-bitwise-or-subsets/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def largestCombination(self, candidates: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int largestCombination(vector<int>& candidates) {
        
    }
};
```
