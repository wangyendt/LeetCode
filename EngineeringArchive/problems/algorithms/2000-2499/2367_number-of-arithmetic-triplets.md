---
id: "2367"
slug: "number-of-arithmetic-triplets"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","two-pointers","enumeration"]
ac_rate: 83.07917599515622
likes: 111
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-arithmetic-triplets/"
leetcode_com_url: "https://leetcode.com/problems/number-of-arithmetic-triplets/"
---

# 2367. 等差三元组的数目 / Number of Arithmetic Triplets

## 中文题目

给你一个下标从 **0** 开始、**严格递增** 的整数数组 `nums` 和一个正整数 `diff` 。如果满足下述全部条件，则三元组 `(i, j, k)` 就是一个 **等差三元组** ：

- `i < j < k` ，
- `nums[j] - nums[i] == diff` 且
- `nums[k] - nums[j] == diff`

返回不同 **等差三元组** 的数目*。*

**示例 1：**

```
输入：nums = [0,1,4,6,7,10], diff = 3
输出：2
解释：
(1, 4, 7) 是等差三元组：7 - 4 == 3 且 4 - 1 == 3 。
(2, 4, 5) 是等差三元组：10 - 7 == 3 且 7 - 4 == 3 。
```

**示例 2：**

```
输入：nums = [4,5,6,7,8,9], diff = 2
输出：2
解释：
(0, 2, 4) 是等差三元组：8 - 6 == 2 且 6 - 4 == 2 。
(1, 3, 5) 是等差三元组：9 - 7 == 2 且 7 - 5 == 2 。
```

**提示：**

- `3 <= nums.length <= 200`
- `0 <= nums[i] <= 200`
- `1 <= diff <= 50`
- `nums` **严格** 递增

## English Statement

You are given a **0-indexed**, **strictly increasing** integer array `nums` and a positive integer `diff`. A triplet `(i, j, k)` is an **arithmetic triplet** if the following conditions are met:

- `i < j < k`,
- `nums[j] - nums[i] == diff`, and
- `nums[k] - nums[j] == diff`.

Return *the number of unique **arithmetic triplets**.*

**Example 1:**

```
Input: nums = [0,1,4,6,7,10], diff = 3
Output: 2
Explanation:
(1, 2, 4) is an arithmetic triplet because both 7 - 4 == 3 and 4 - 1 == 3.
(2, 4, 5) is an arithmetic triplet because both 10 - 7 == 3 and 7 - 4 == 3. 
```

**Example 2:**

```
Input: nums = [4,5,6,7,8,9], diff = 2
Output: 2
Explanation:
(0, 2, 4) is an arithmetic triplet because both 8 - 6 == 2 and 6 - 4 == 2.
(1, 3, 5) is an arithmetic triplet because both 9 - 7 == 2 and 7 - 5 == 2.
```

**Constraints:**

- `3 <= nums.length <= 200`
- `0 <= nums[i] <= 200`
- `1 <= diff <= 50`
- `nums` is **strictly** increasing.

## Hints

- Are the constraints small enough for brute force?
- We can use three loops, each iterating through the array to go through every possible triplet. Be sure to not count duplicates.

## Similar Questions

- [两数之和](https://leetcode.cn/problems/two-sum/) (Easy)
- [三数之和](https://leetcode.cn/problems/3sum/) (Medium)
- [数组中不等三元组的数目](https://leetcode.cn/problems/number-of-unequal-triplets-in-array/) (Easy)
- [有序三元组中的最大值 I](https://leetcode.cn/problems/maximum-value-of-an-ordered-triplet-i/) (Easy)
- [元素和最小的山形三元组 I](https://leetcode.cn/problems/minimum-sum-of-mountain-triplets-i/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def arithmeticTriplets(self, nums: List[int], diff: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int arithmeticTriplets(vector<int>& nums, int diff) {
        
    }
};
```
