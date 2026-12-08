---
id: "1043"
slug: "partition-array-for-maximum-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 75.62395698127202
likes: 330
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/partition-array-for-maximum-sum/"
leetcode_com_url: "https://leetcode.com/problems/partition-array-for-maximum-sum/"
---

# 1043. 分隔数组以得到最大和 / Partition Array for Maximum Sum

## 中文题目

给你一个整数数组 `arr`，请你将该数组分隔为长度 **最多** 为 k 的一些（连续）子数组。分隔完成后，每个子数组的中的所有值都会变为该子数组中的最大值。

返回将数组分隔变换后能够得到的元素最大和。本题所用到的测试用例会确保答案是一个 32 位整数。

**示例 1：**

```
输入：arr = [1,15,7,9,2,5,10], k = 3
输出：84
解释：数组变为 [15,15,15,9,10,10,10]
```

**示例 2：**

```
输入：arr = [1,4,1,5,7,3,6,1,9,9,3], k = 4
输出：83
```

**示例 3：**

```
输入：arr = [1], k = 1
输出：1
```

**提示：**

- `1 <= arr.length <= 500`
- `0 <= arr[i] <= 109`
- `1 <= k <= arr.length`

## English Statement

Given an integer array `arr`, partition the array into (contiguous) subarrays of length **at most** `k`. After partitioning, each subarray has their values changed to become the maximum value of that subarray.

Return *the largest sum of the given array after partitioning. Test cases are generated so that the answer fits in a **32-bit** integer.*

**Example 1:**

```
Input: arr = [1,15,7,9,2,5,10], k = 3
Output: 84
Explanation: arr becomes [15,15,15,9,10,10,10]
```

**Example 2:**

```
Input: arr = [1,4,1,5,7,3,6,1,9,9,3], k = 4
Output: 83
```

**Example 3:**

```
Input: arr = [1], k = 1
Output: 1
```

**Constraints:**

- `1 <= arr.length <= 500`
- `0 <= arr[i] <= 109`
- `1 <= k <= arr.length`

## Hints

- Think dynamic programming: dp\[i\] will be the answer for array A\[0\], ..., A\[i-1\].
- For j = 1 .. k that keeps everything in bounds, dp\[i\] is the maximum of dp\[i-j\] + max(A\[i-1\], ..., A\[i-j\]) \* j .

## Similar Questions

- [长度为 K 的最大偶数和子序列](https://leetcode.cn/problems/subsequence-of-size-k-with-the-largest-even-sum/) (Medium)
- [将字符串分割为最少的美丽子字符串](https://leetcode.cn/problems/partition-string-into-minimum-beautiful-substrings/) (Medium)
- [分割字符频率相等的最少子字符串](https://leetcode.cn/problems/minimum-substring-partition-of-equal-character-frequency/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxSumAfterPartitioning(self, arr: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxSumAfterPartitioning(vector<int>& arr, int k) {
        
    }
};
```
