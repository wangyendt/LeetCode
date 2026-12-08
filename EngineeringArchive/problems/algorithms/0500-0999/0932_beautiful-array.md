---
id: "932"
slug: "beautiful-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","divide-and-conquer"]
ac_rate: 68.49958263772955
likes: 252
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/beautiful-array/"
leetcode_com_url: "https://leetcode.com/problems/beautiful-array/"
---

# 932. 漂亮数组 / Beautiful Array

## 中文题目

如果长度为 `n` 的数组 `nums` 满足下述条件，则认为该数组是一个 **漂亮数组** ：

- `nums` 是由范围 `[1, n]` 的整数组成的一个排列。
- 对于每个 `0 <= i < j < n` ，均不存在下标 `k`（`i < k < j`）使得 `2 * nums[k] == nums[i] + nums[j]` 。

给你整数 `n` ，返回长度为 `n` 的任一 **漂亮数组** 。本题保证对于给定的 `n` 至少存在一个有效答案。

**示例 1 ：**

```
输入：n = 4
输出：[2,1,4,3]
```

**示例 2 ：**

```
输入：n = 5
输出：[3,1,2,5,4]
```

**提示：**

- `1 <= n <= 1000`

## English Statement

An array `nums` of length `n` is **beautiful** if:

- `nums` is a permutation of the integers in the range `[1, n]`.
- For every `0 <= i < j < n`, there is no index `k` with `i < k < j` where `2 * nums[k] == nums[i] + nums[j]`.

Given the integer `n`, return *any **beautiful** array* `nums` *of length* `n`. There will be at least one valid answer for the given `n`.

**Example 1:**

```
Input: n = 4
Output: [2,1,4,3]
```

**Example 2:**

```
Input: n = 5
Output: [3,1,2,5,4]
```

**Constraints:**

- `1 <= n <= 1000`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def beautifulArray(self, n: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> beautifulArray(int n) {
        
    }
};
```
