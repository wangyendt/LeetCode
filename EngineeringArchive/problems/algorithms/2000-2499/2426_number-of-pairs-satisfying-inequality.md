---
id: "2426"
slug: "number-of-pairs-satisfying-inequality"
difficulty: "Hard"
category: "Algorithms"
tags: ["binary-indexed-tree","segment-tree","array","binary-search","divide-and-conquer","ordered-set","merge-sort"]
ac_rate: 49.430523917995444
likes: 30
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-pairs-satisfying-inequality/"
leetcode_com_url: "https://leetcode.com/problems/number-of-pairs-satisfying-inequality/"
---

# 2426. 满足不等式的数对数目 / Number of Pairs Satisfying Inequality

## 中文题目

给你两个下标从 **0** 开始的整数数组 `nums1` 和 `nums2` ，两个数组的大小都为 `n` ，同时给你一个整数 `diff` ，统计满足以下条件的 **数对** `(i, j)` ：

- `0 <= i < j <= n - 1` **且**
- `nums1[i] - nums1[j] <= nums2[i] - nums2[j] + diff`.

请你返回满足条件的 **数对数目** 。

**示例 1：**

```
输入：nums1 = [3,2,5], nums2 = [2,2,1], diff = 1
输出：3
解释：
总共有 3 个满足条件的数对：
1. i = 0, j = 1：3 - 2 <= 2 - 2 + 1 。因为 i < j 且 1 <= 1 ，这个数对满足条件。
2. i = 0, j = 2：3 - 5 <= 2 - 1 + 1 。因为 i < j 且 -2 <= 2 ，这个数对满足条件。
3. i = 1, j = 2：2 - 5 <= 2 - 1 + 1 。因为 i < j 且 -3 <= 2 ，这个数对满足条件。
所以，我们返回 3 。
```

**示例 2：**

```
输入：nums1 = [3,-1], nums2 = [-2,2], diff = -1
输出：0
解释：
没有满足条件的任何数对，所以我们返回 0 。
```

**提示：**

- `n == nums1.length == nums2.length`
- `2 <= n <= 105`
- `-104 <= nums1[i], nums2[i] <= 104`
- `-104 <= diff <= 104`

## English Statement

You are given two **0-indexed** integer arrays `nums1` and `nums2`, each of size `n`, and an integer `diff`. Find the number of **pairs** `(i, j)` such that:

- `0 <= i < j <= n - 1` **and**
- `nums1[i] - nums1[j] <= nums2[i] - nums2[j] + diff`.

Return *the **number of pairs** that satisfy the conditions.*

**Example 1:**

```
Input: nums1 = [3,2,5], nums2 = [2,2,1], diff = 1
Output: 3
Explanation:
There are 3 pairs that satisfy the conditions:
1. i = 0, j = 1: 3 - 2 <= 2 - 2 + 1. Since i < j and 1 <= 1, this pair satisfies the conditions.
2. i = 0, j = 2: 3 - 5 <= 2 - 1 + 1. Since i < j and -2 <= 2, this pair satisfies the conditions.
3. i = 1, j = 2: 2 - 5 <= 2 - 1 + 1. Since i < j and -3 <= 2, this pair satisfies the conditions.
Therefore, we return 3.
```

**Example 2:**

```
Input: nums1 = [3,-1], nums2 = [-2,2], diff = -1
Output: 0
Explanation:
Since there does not exist any pair that satisfies the conditions, we return 0.
```

**Constraints:**

- `n == nums1.length == nums2.length`
- `2 <= n <= 105`
- `-104 <= nums1[i], nums2[i] <= 104`
- `-104 <= diff <= 104`

## Hints

- Try rearranging the equation.
- Once the equation is rearranged properly, think how a segment tree or a Fenwick tree can be used to solve the rearranged equation.
- Iterate through the array backwards.

## Similar Questions

- [数组中的 k-diff 数对](https://leetcode.cn/problems/k-diff-pairs-in-an-array/) (Medium)
- [统计一个数组中好对子的数目](https://leetcode.cn/problems/count-nice-pairs-in-an-array/) (Medium)
- [统计坏数对的数目](https://leetcode.cn/problems/count-number-of-bad-pairs/) (Medium)
- [平衡子序列的最大和](https://leetcode.cn/problems/maximum-balanced-subsequence-sum/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def numberOfPairs(self, nums1: list[int], nums2: list[int], diff: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long numberOfPairs(vector<int>& nums1, vector<int>& nums2, int diff) {
        
    }
};
```
