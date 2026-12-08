---
id: "978"
slug: "longest-turbulent-subarray"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","sliding-window"]
ac_rate: 48.289642179013526
likes: 280
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-turbulent-subarray/"
leetcode_com_url: "https://leetcode.com/problems/longest-turbulent-subarray/"
---

# 978. 最长湍流子数组 / Longest Turbulent Subarray

## 中文题目

给定一个整数数组 `arr` ，返回 `arr` 的 *最大湍流子数组的**长度*** 。

如果比较符号在子数组中的每个相邻元素对之间翻转，则该子数组是 **湍流子数组** 。

更正式地来说，当 `arr` 的子数组 `A[i], A[i+1], ..., A[j]` 满足仅满足下列条件时，我们称其为*湍流子数组*：

- 若 `i <= k < j` ：

  - 当 `k` 为奇数时， `A[k] > A[k+1]`，且
  - 当 `k` 为偶数时，`A[k] < A[k+1]`；
- **或** 若 `i <= k < j` ：

  - 当 `k` 为偶数时，`A[k] > A[k+1]` ，且
  - 当 `k` 为奇数时， `A[k] < A[k+1]`。

**示例 1：**

```
输入：arr = [9,4,2,10,7,8,8,1,9]
输出：5
解释：arr[1] > arr[2] < arr[3] > arr[4] < arr[5]
```

**示例 2：**

```
输入：arr = [4,8,12,16]
输出：2
```

**示例 3：**

```
输入：arr = [100]
输出：1
```

**提示：**

- `1 <= arr.length <= 4 * 104`
- `0 <= arr[i] <= 109`

## English Statement

Given an integer array `arr`, return *the length of a maximum size turbulent subarray of* `arr`.

A subarray is **turbulent** if the comparison sign flips between each adjacent pair of elements in the subarray.

More formally, a subarray `[arr[i], arr[i + 1], ..., arr[j]]` of `arr` is said to be turbulent if and only if:

- For `i <= k < j`:

  - `arr[k] > arr[k + 1]` when `k` is odd, and
  - `arr[k] < arr[k + 1]` when `k` is even.
- Or, for `i <= k < j`:

  - `arr[k] > arr[k + 1]` when `k` is even, and
  - `arr[k] < arr[k + 1]` when `k` is odd.

**Example 1:**

```
Input: arr = [9,4,2,10,7,8,8,1,9]
Output: 5
Explanation: arr[1] > arr[2] < arr[3] > arr[4] < arr[5]
```

**Example 2:**

```
Input: arr = [4,8,12,16]
Output: 2
```

**Example 3:**

```
Input: arr = [100]
Output: 1
```

**Constraints:**

- `1 <= arr.length <= 4 * 104`
- `0 <= arr[i] <= 109`

## Hints

_No hints available._

## Similar Questions

- [最大子数组和](https://leetcode.cn/problems/maximum-subarray/) (Medium)
- [最长交替子数组](https://leetcode.cn/problems/longest-alternating-subarray/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxTurbulenceSize(vector<int>& arr) {
        
    }
};
```
