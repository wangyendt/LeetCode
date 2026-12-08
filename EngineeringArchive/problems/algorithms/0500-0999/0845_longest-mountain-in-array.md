---
id: "845"
slug: "longest-mountain-in-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers","dynamic-programming","enumeration"]
ac_rate: 43.59606880896459
likes: 318
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-mountain-in-array/"
leetcode_com_url: "https://leetcode.com/problems/longest-mountain-in-array/"
---

# 845. 数组中的最长山脉 / Longest Mountain in Array

## 中文题目

把符合下列属性的数组 `arr` 称为 **山脉数组** ：

- `arr.length >= 3`
- 存在下标 `i`（`0 < i < arr.length - 1`），满足

  - `arr[0] < arr[1] < ... < arr[i - 1] < arr[i]`
  - `arr[i] > arr[i + 1] > ... > arr[arr.length - 1]`

给出一个整数数组 `arr`，返回最长山脉子数组的长度。如果不存在山脉子数组，返回 `0` 。

**示例 1：**

```
输入：arr = [2,1,4,7,3,2,5]
输出：5
解释：最长的山脉子数组是 [1,4,7,3,2]，长度为 5。
```

**示例 2：**

```
输入：arr = [2,2,2]
输出：0
解释：不存在山脉子数组。
```

**提示：**

- `1 <= arr.length <= 104`
- `0 <= arr[i] <= 104`

**进阶：**

- 你可以仅用一趟扫描解决此问题吗？
- 你可以用 `O(1)` 空间解决此问题吗？

## English Statement

You may recall that an array `arr` is a **mountain array** if and only if:

- `arr.length >= 3`
- There exists some index `i` (**0-indexed**) with `0 < i < arr.length - 1` such that:

  - `arr[0] < arr[1] < ... < arr[i - 1] < arr[i]`
  - `arr[i] > arr[i + 1] > ... > arr[arr.length - 1]`

Given an integer array `arr`, return *the length of the longest subarray, which is a mountain*. Return `0` if there is no mountain subarray.

**Example 1:**

```
Input: arr = [2,1,4,7,3,2,5]
Output: 5
Explanation: The largest mountain is [1,4,7,3,2] which has length 5.
```

**Example 2:**

```
Input: arr = [2,2,2]
Output: 0
Explanation: There is no mountain.
```

**Constraints:**

- `1 <= arr.length <= 104`
- `0 <= arr[i] <= 104`

**Follow up:**

- Can you solve it using only one pass?
- Can you solve it in `O(1)` space?

## Hints

_No hints available._

## Similar Questions

- [得到山形数组的最少删除次数](https://leetcode.cn/problems/minimum-number-of-removals-to-make-mountain-array/) (Hard)
- [适合野炊的日子](https://leetcode.cn/problems/find-good-days-to-rob-the-bank/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def longestMountain(self, arr: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestMountain(vector<int>& arr) {
        
    }
};
```
