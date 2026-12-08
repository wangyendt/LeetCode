---
id: "719"
slug: "find-k-th-smallest-pair-distance"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","two-pointers","binary-search","sorting"]
ac_rate: 49.67835545273753
likes: 507
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-k-th-smallest-pair-distance/"
leetcode_com_url: "https://leetcode.com/problems/find-k-th-smallest-pair-distance/"
---

# 719. 找出第 K 小的数对距离 / Find K-th Smallest Pair Distance

## 中文题目

数对 `(a,b)` 由整数 `a` 和 `b` 组成，其数对距离定义为 `a` 和 `b` 的绝对差值。

给你一个整数数组 `nums` 和一个整数 `k` ，数对由 `nums[i]` 和 `nums[j]` 组成且满足 `0 <= i < j < nums.length` 。返回 **所有数对距离中** 第 `k` 小的数对距离。

**示例 1：**

```
输入：nums = [1,3,1], k = 1
输出：0
解释：数对和对应的距离如下：
(1,3) -> 2
(1,1) -> 0
(3,1) -> 2
距离第 1 小的数对是 (1,1) ，距离为 0 。
```

**示例 2：**

```
输入：nums = [1,1,1], k = 2
输出：0
```

**示例 3：**

```
输入：nums = [1,6,1], k = 3
输出：5
```

**提示：**

- `n == nums.length`
- `2 <= n <= 104`
- `0 <= nums[i] <= 106`
- `1 <= k <= n * (n - 1) / 2`

## English Statement

The **distance of a pair** of integers `a` and `b` is defined as the absolute difference between `a` and `b`.

Given an integer array `nums` and an integer `k`, return *the* `kth` *smallest **distance among all the pairs*** `nums[i]` *and* `nums[j]` *where* `0 <= i < j < nums.length`.

**Example 1:**

```
Input: nums = [1,3,1], k = 1
Output: 0
Explanation: Here are all the pairs:
(1,3) -> 2
(1,1) -> 0
(3,1) -> 2
Then the 1st smallest distance pair is (1,1), and its distance is 0.
```

**Example 2:**

```
Input: nums = [1,1,1], k = 2
Output: 0
```

**Example 3:**

```
Input: nums = [1,6,1], k = 3
Output: 5
```

**Constraints:**

- `n == nums.length`
- `2 <= n <= 104`
- `0 <= nums[i] <= 106`
- `1 <= k <= n * (n - 1) / 2`

## Hints

- Binary search for the answer. How can you check how many pairs have distance <= X?

## Similar Questions

- [查找和最小的 K 对数字](https://leetcode.cn/problems/find-k-pairs-with-smallest-sums/) (Medium)
- [有序矩阵中第 K 小的元素](https://leetcode.cn/problems/kth-smallest-element-in-a-sorted-matrix/) (Medium)
- [找到 K 个最接近的元素](https://leetcode.cn/problems/find-k-closest-elements/) (Medium)
- [乘法表中第k小的数](https://leetcode.cn/problems/kth-smallest-number-in-multiplication-table/) (Hard)
- [第 K 个最小的质数分数](https://leetcode.cn/problems/k-th-smallest-prime-fraction/) (Medium)
- [找出唯一性数组的中位数](https://leetcode.cn/problems/find-the-median-of-the-uniqueness-array/) (Hard)
- [范围内整数的最大得分](https://leetcode.cn/problems/maximize-score-of-numbers-in-ranges/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def smallestDistancePair(self, nums: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int smallestDistancePair(vector<int>& nums, int k) {
        
    }
};
```
