---
id: "462"
slug: "minimum-moves-to-equal-array-elements-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","sorting"]
ac_rate: 63.696738980874194
likes: 348
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-moves-to-equal-array-elements-ii/"
leetcode_com_url: "https://leetcode.com/problems/minimum-moves-to-equal-array-elements-ii/"
---

# 462. 最小操作次数使数组元素相等 II / Minimum Moves to Equal Array Elements II

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` ，返回使所有数组元素相等需要的最小操作数。

在一次操作中，你可以使数组中的一个元素加 `1` 或者减 `1` 。

测试用例经过设计以使答案在 **32 位** 整数范围内。

**示例 1：**

```
输入：nums = [1,2,3]
输出：2
解释：
只需要两次操作（每次操作只能使一个元素加 1 或减 1）：
[1,2,3]  =>  [2,2,3]  =>  [2,2,2]
```

**示例 2：**

```
输入：nums = [1,10,2,9]
输出：16
```

**提示：**

- `n == nums.length`
- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`

## English Statement

Given an integer array `nums` of size `n`, return *the minimum number of moves required to make all array elements equal*.

In one move, you can increment or decrement an element of the array by `1`.

Test cases are designed so that the answer will fit in a **32-bit** integer.

**Example 1:**

```
Input: nums = [1,2,3]
Output: 2
Explanation:
Only two moves are needed (remember each move increments or decrements one element):
[1,2,3]  =>  [2,2,3]  =>  [2,2,2]
```

**Example 2:**

```
Input: nums = [1,10,2,9]
Output: 16
```

**Constraints:**

- `n == nums.length`
- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`

## Hints

_No hints available._

## Similar Questions

- [最佳的碰头地点](https://leetcode.cn/problems/best-meeting-point/) (Hard)
- [最小操作次数使数组元素相等](https://leetcode.cn/problems/minimum-moves-to-equal-array-elements/) (Medium)
- [获取单值网格的最小操作数](https://leetcode.cn/problems/minimum-operations-to-make-a-uni-value-grid/) (Medium)
- [拿出最少数目的魔法豆](https://leetcode.cn/problems/removing-minimum-number-of-magic-beans/) (Medium)
- [使数组相等的最小开销](https://leetcode.cn/problems/minimum-cost-to-make-array-equal/) (Hard)
- [使数组元素全部相等的最少操作次数](https://leetcode.cn/problems/minimum-operations-to-make-all-array-elements-equal/) (Medium)
- [使数组成为等数数组的最小代价](https://leetcode.cn/problems/minimum-cost-to-make-array-equalindromic/) (Medium)
- [将子数组元素变为相等所需的最小操作数](https://leetcode.cn/problems/minimum-operations-to-make-subarray-elements-equal/) (Medium)
- [使 K 个子数组内元素相等的最少操作数](https://leetcode.cn/problems/minimum-operations-to-make-elements-within-k-subarrays-equal/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minMoves2(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minMoves2(vector<int>& nums) {
        
    }
};
```
