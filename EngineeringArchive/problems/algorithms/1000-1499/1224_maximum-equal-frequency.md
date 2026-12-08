---
id: "1224"
slug: "maximum-equal-frequency"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table"]
ac_rate: 43.37707607135534
likes: 221
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-equal-frequency/"
leetcode_com_url: "https://leetcode.com/problems/maximum-equal-frequency/"
---

# 1224. 最大相等频率 / Maximum Equal Frequency

## 中文题目

给你一个正整数数组 `nums`，请你帮忙从该数组中找出能满足下面要求的 **最长** 前缀，并返回该前缀的长度：

- 从前缀中 **恰好删除一个** 元素后，剩下每个数字的出现次数都相同。

如果删除这个元素后没有剩余元素存在，仍可认为每个数字都具有相同的出现次数（也就是 0 次）。

**示例 1：**

```
输入：nums = [2,2,1,1,5,3,3,5]
输出：7
解释：对于长度为 7 的子数组 [2,2,1,1,5,3,3]，如果我们从中删去 nums[4] = 5，就可以得到 [2,2,1,1,3,3]，里面每个数字都出现了两次。
```

**示例 2：**

```
输入：nums = [1,1,1,2,2,2,3,3,3,4,4,4,5]
输出：13
```

**提示：**

- `2 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## English Statement

Given an array `nums` of positive integers, return the longest possible length of an array prefix of `nums`, such that it is possible to remove **exactly one** element from this prefix so that every number that has appeared in it will have the same number of occurrences.

If after removing one element there are no remaining elements, it's still considered that every appeared number has the same number of ocurrences (0).

**Example 1:**

```
Input: nums = [2,2,1,1,5,3,3,5]
Output: 7
Explanation: For the subarray [2,2,1,1,5,3,3] of length 7, if we remove nums[4] = 5, we will get [2,2,1,1,3,3], so that each number will appear exactly twice.
```

**Example 2:**

```
Input: nums = [1,1,1,2,2,2,3,3,3,4,4,4,5]
Output: 13
```

**Constraints:**

- `2 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## Hints

- Keep track of the min and max frequencies.
- The number to be eliminated must have a frequency of 1, same as the others or the same +1.

## Similar Questions

- [删除字符使频率相同](https://leetcode.cn/problems/remove-letter-to-equalize-frequency/) (Easy)
- [统计 X 和 Y 频数相等的子矩阵数量](https://leetcode.cn/problems/count-submatrices-with-equal-frequency-of-x-and-y/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxEqualFreq(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxEqualFreq(vector<int>& nums) {
        
    }
};
```
