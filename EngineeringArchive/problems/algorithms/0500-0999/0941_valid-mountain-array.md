---
id: "941"
slug: "valid-mountain-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 40.3231517064859
likes: 259
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/valid-mountain-array/"
leetcode_com_url: "https://leetcode.com/problems/valid-mountain-array/"
---

# 941. 有效的山脉数组 / Valid Mountain Array

## 中文题目

给定一个整数数组 `arr`，如果它是有效的山脉数组就返回 `true`，否则返回 `false`。

让我们回顾一下，如果 `arr` 满足下述条件，那么它是一个山脉数组：

- `arr.length >= 3`
- 在 `0 < i < arr.length - 1` 条件下，存在 `i` 使得：

  - ` arr[0] < arr[1] < ... arr[i-1] < arr[i]  `
  - `arr[i] > arr[i+1] > ... > arr[arr.length - 1]`

![](https://assets.leetcode.com/uploads/2019/10/20/hint_valid_mountain_array.png)

**示例 1：**

```
输入：arr = [2,1]
输出：false
```

**示例 2：**

```
输入：arr = [3,5,5]
输出：false
```

**示例 3：**

```
输入：arr = [0,3,2,1]
输出：true
```

**提示：**

- `1 <= arr.length <= 104`
- `0 <= arr[i] <= 104`

## English Statement

Given an array of integers `arr`, return *`true` if and only if it is a valid mountain array*.

Recall that arr is a mountain array if and only if:

- `arr.length >= 3`
- There exists some `i` with `0 < i < arr.length - 1` such that:

  - ` arr[0] < arr[1] < ... < arr[i - 1] < arr[i]  `
  - `arr[i] > arr[i + 1] > ... > arr[arr.length - 1]`

![](https://assets.leetcode.com/uploads/2019/10/20/hint_valid_mountain_array.png)

**Example 1:**

```
Input: arr = [2,1]
Output: false
```

**Example 2:**

```
Input: arr = [3,5,5]
Output: false
```

**Example 3:**

```
Input: arr = [0,3,2,1]
Output: true
```

**Constraints:**

- `1 <= arr.length <= 104`
- `0 <= arr[i] <= 104`

## Hints

- It's very easy to keep track of a monotonically increasing or decreasing ordering of elements. You just need to be able to determine the start of the valley in the mountain and from that point onwards, it should be a valley i.e. no mini-hills after that. Use this information in regards to the values in the array and you will be able to come up with a straightforward solution.

## Similar Questions

- [得到山形数组的最少删除次数](https://leetcode.cn/problems/minimum-number-of-removals-to-make-mountain-array/) (Hard)
- [美丽塔 I](https://leetcode.cn/problems/beautiful-towers-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def validMountainArray(self, arr: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool validMountainArray(vector<int>& arr) {
        
    }
};
```
