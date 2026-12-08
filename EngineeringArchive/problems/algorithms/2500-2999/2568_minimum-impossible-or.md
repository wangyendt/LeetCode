---
id: "2568"
slug: "minimum-impossible-or"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","brainteaser","array"]
ac_rate: 64.50562462995856
likes: 28
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-impossible-or/"
leetcode_com_url: "https://leetcode.com/problems/minimum-impossible-or/"
---

# 2568. 最小无法得到的或值 / Minimum Impossible OR

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 。

如果存在一些整数满足 `0 <= index1 < index2 < ... < indexk < nums.length` ，得到 `nums[index1] | nums[index2] | ... | nums[indexk] = x` ，那么我们说 `x` 是 **可表达的** 。换言之，如果一个整数能由 `nums` 的某个子序列的或运算得到，那么它就是可表达的。

请你返回 `nums` 不可表达的 **最小非零整数** 。

**示例 1：**

```
输入：nums = [2,1]
输出：4
解释：1 和 2 已经在数组中，因为 nums[0] | nums[1] = 2 | 1 = 3 ，所以 3 是可表达的。由于 4 是不可表达的，所以我们返回 4 。
```

**示例 2：**

```
输入：nums = [5,3,2]
输出：1
解释：1 是最小不可表达的数字。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given a **0-indexed** integer array `nums`.

We say that an integer x is **expressible** from `nums` if there exist some integers `0 <= index1 < index2 < ... < indexk < nums.length` for which `nums[index1] | nums[index2] | ... | nums[indexk] = x`. In other words, an integer is expressible if it can be written as the bitwise OR of some subsequence of `nums`.

Return *the minimum **positive non-zero integer** that is not* *expressible from* `nums`.

**Example 1:**

```
Input: nums = [2,1]
Output: 4
Explanation: 1 and 2 are already present in the array. We know that 3 is expressible, since nums[0] | nums[1] = 2 | 1 = 3. Since 4 is not expressible, we return 4.
```

**Example 2:**

```
Input: nums = [5,3,2]
Output: 1
Explanation: We can show that 1 is the smallest number that is not expressible.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- Think about forming numbers in the powers of 2 using their bit representation.
- The minimum power of 2 not present in the array will be the first number that could not be expressed using the given operation.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minImpossibleOR(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minImpossibleOR(vector<int>& nums) {
        
    }
};
```
