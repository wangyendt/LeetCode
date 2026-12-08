---
id: "215"
slug: "kth-largest-element-in-an-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","divide-and-conquer","quickselect","sorting","heap-priority-queue"]
ac_rate: 60.03235294590118
likes: 3105
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/kth-largest-element-in-an-array/"
leetcode_com_url: "https://leetcode.com/problems/kth-largest-element-in-an-array/"
---

# 215. 数组中的第K个最大元素 / Kth Largest Element in an Array

## 中文题目

给定整数数组 `nums` 和整数 `k`，请返回数组中第 `k` 个最大的元素。

请注意，你需要找的是数组排序后的第 `k` 个最大的元素，而不是第 `k` 个不同的元素。

你必须设计并实现时间复杂度为 `O(n)` 的算法解决此问题。

**示例 1:**

```
输入: [3,2,1,5,6,4], k = 2
输出: 5
```

**示例 2:**

```
输入: [3,2,3,1,2,4,5,5,6], k = 4
输出: 4
```

**提示：**

- `1 <= k <= nums.length <= 105`
- `-104 <= nums[i] <= 104`

## English Statement

Given an integer array `nums` and an integer `k`, return *the* `kth` *largest element in the array*.

Note that it is the `kth` largest element in the sorted order, not the `kth` distinct element.

Can you solve it without sorting?

**Example 1:**

```
Input: nums = [3,2,1,5,6,4], k = 2
Output: 5
```

**Example 2:**

```
Input: nums = [3,2,3,1,2,4,5,5,6], k = 4
Output: 4
```

**Constraints:**

- `1 <= k <= nums.length <= 105`
- `-104 <= nums[i] <= 104`

## Hints

_No hints available._

## Similar Questions

- [摆动排序 II](https://leetcode.cn/problems/wiggle-sort-ii/) (Medium)
- [前 K 个高频元素](https://leetcode.cn/problems/top-k-frequent-elements/) (Medium)
- [第三大的数](https://leetcode.cn/problems/third-maximum-number/) (Easy)
- [数据流中的第 K 大元素](https://leetcode.cn/problems/kth-largest-element-in-a-stream/) (Easy)
- [最接近原点的 K 个点](https://leetcode.cn/problems/k-closest-points-to-origin/) (Medium)
- [找出数组中的第 K 大整数](https://leetcode.cn/problems/find-the-kth-largest-integer-in-the-array/) (Medium)
- [找到和最大的长度为 K 的子序列](https://leetcode.cn/problems/find-subsequence-of-length-k-with-the-largest-sum/) (Easy)
- [价格范围内最高排名的 K 样物品](https://leetcode.cn/problems/k-highest-ranked-items-within-a-price-range/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findKthLargest(vector<int>& nums, int k) {
        
    }
};
```
