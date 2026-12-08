---
id: "1343"
slug: "number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","sliding-window"]
ac_rate: 73.78716056882949
likes: 130
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/"
leetcode_com_url: "https://leetcode.com/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/"
---

# 1343. 大小为 K 且平均值大于等于阈值的子数组数目 / Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold

## 中文题目

给你一个整数数组 `arr` 和两个整数 `k` 和 `threshold` 。

请你返回长度为 `k` 且平均值大于等于 `threshold` 的子数组数目。

**示例 1：**

```
输入：arr = [2,2,2,2,5,5,5,8], k = 3, threshold = 4
输出：3
解释：子数组 [2,5,5],[5,5,5] 和 [5,5,8] 的平均值分别为 4，5 和 6 。其他长度为 3 的子数组的平均值都小于 4 （threshold 的值)。
```

**示例 2：**

```
输入：arr = [11,13,17,23,29,31,7,5,2,3], k = 3, threshold = 5
输出：6
解释：前 6 个长度为 3 的子数组平均值都大于 5 。注意平均值不是整数。
```

**提示：**

- `1 <= arr.length <= 105`
- `1 <= arr[i] <= 104`
- `1 <= k <= arr.length`
- `0 <= threshold <= 104`

## English Statement

Given an array of integers `arr` and two integers `k` and `threshold`, return *the number of sub-arrays of size* `k` *and average greater than or equal to* `threshold`.

**Example 1:**

```
Input: arr = [2,2,2,2,5,5,5,8], k = 3, threshold = 4
Output: 3
Explanation: Sub-arrays [2,5,5],[5,5,5] and [5,5,8] have averages 4, 5 and 6 respectively. All other sub-arrays of size 3 have averages less than 4 (the threshold).
```

**Example 2:**

```
Input: arr = [11,13,17,23,29,31,7,5,2,3], k = 3, threshold = 5
Output: 6
Explanation: The first 6 sub-arrays of size 3 have averages greater than 5. Note that averages are not integers.
```

**Constraints:**

- `1 <= arr.length <= 105`
- `1 <= arr[i] <= 104`
- `1 <= k <= arr.length`
- `0 <= threshold <= 104`

## Hints

- Start with a window of size K and test its average against the threshold.
- Keep moving the window by one element maintaining its size k until you cover the whole array. Count the number of windows that have an average greater than or equal to the threshold.

## Similar Questions

- [半径为 k 的子数组平均值](https://leetcode.cn/problems/k-radius-subarray-averages/) (Medium)
- [统计中位数为 K 的子数组](https://leetcode.cn/problems/count-subarrays-with-median-k/) (Hard)
- [使数组中的所有元素都等于零](https://leetcode.cn/problems/apply-operations-to-make-all-array-elements-equal-to-zero/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numOfSubarrays(vector<int>& arr, int k, int threshold) {
        
    }
};
```
