---
id: "658"
slug: "find-k-closest-elements"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers","binary-search","sorting","sliding-window","heap-priority-queue"]
ac_rate: 48.99526335932809
likes: 684
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-k-closest-elements/"
leetcode_com_url: "https://leetcode.com/problems/find-k-closest-elements/"
---

# 658. 找到 K 个最接近的元素 / Find K Closest Elements

## 中文题目

给定一个 **排序好** 的数组 `arr` ，两个整数 `k` 和 `x` ，从数组中找到最靠近 `x`（两数之差最小）的 `k` 个数。返回的结果必须要是按升序排好的。

整数 `a` 比整数 `b` 更接近 `x` 需要满足：

- `|a - x| < |b - x|` 或者
- `|a - x| == |b - x|` 且 `a < b`

**示例 1：**

```
输入：arr = [1,2,3,4,5], k = 4, x = 3
输出：[1,2,3,4]
```

**示例 2：**

```
输入：arr = [1,1,2,3,4,5], k = 4, x = -1
输出：[1,1,2,3]
```

**提示：**

- `1 <= k <= arr.length`
- `1 <= arr.length <= 104`
- `arr` 按 **升序** 排列
- `-104 <= arr[i], x <= 104`

## English Statement

Given a **sorted** integer array `arr`, two integers `k` and `x`, return the `k` closest integers to `x` in the array. The result should also be sorted in ascending order.

An integer `a` is closer to `x` than an integer `b` if:

- `|a - x| < |b - x|`, or
- `|a - x| == |b - x|` and `a < b`

**Example 1:**

**Input:** arr = \[1,2,3,4,5\], k = 4, x = 3

**Output:** \[1,2,3,4\]

**Example 2:**

**Input:** arr = \[1,1,2,3,4,5\], k = 4, x = -1

**Output:** \[1,1,2,3\]

**Constraints:**

- `1 <= k <= arr.length`
- `1 <= arr.length <= 104`
- `arr` is sorted in **ascending** order.
- `-104 <= arr[i], x <= 104`

## Hints

_No hints available._

## Similar Questions

- [猜数字大小](https://leetcode.cn/problems/guess-number-higher-or-lower/) (Easy)
- [猜数字大小 II](https://leetcode.cn/problems/guess-number-higher-or-lower-ii/) (Medium)
- [找出第 K 小的数对距离](https://leetcode.cn/problems/find-k-th-smallest-pair-distance/) (Hard)
- [找到最接近 0 的数字](https://leetcode.cn/problems/find-closest-number-to-zero/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findClosestElements(vector<int>& arr, int k, int x) {
        
    }
};
```
