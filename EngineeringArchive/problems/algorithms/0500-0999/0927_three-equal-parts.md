---
id: "927"
slug: "three-equal-parts"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 44.32643458692761
likes: 223
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/three-equal-parts/"
leetcode_com_url: "https://leetcode.com/problems/three-equal-parts/"
---

# 927. 三等分 / Three Equal Parts

## 中文题目

给定一个由 `0` 和 `1` 组成的数组 `arr` ，将数组分成 **3 个非空的部分** ，使得所有这些部分表示相同的二进制值。

如果可以做到，请返回**任何** `[i, j]`，其中 `i+1 < j`，这样一来：

- `arr[0], arr[1], ..., arr[i]` 为第一部分；
- `arr[i + 1], arr[i + 2], ..., arr[j - 1]` 为第二部分；
- `arr[j], arr[j + 1], ..., arr[arr.length - 1]` 为第三部分。
- 这三个部分所表示的二进制值相等。

如果无法做到，就返回 `[-1, -1]`。

注意，在考虑每个部分所表示的二进制时，应当将其看作一个整体。例如，`[1,1,0]` 表示十进制中的 `6`，而不会是 `3`。此外，前导零也是**被允许**的，所以 `[0,1,1]` 和 `[1,1]` 表示相同的值。

**示例 1：**

```
输入：arr = [1,0,1,0,1]
输出：[0,3]
```

**示例 2：**

```
输入：arr = [1,1,0,1,1]
输出：[-1,-1]
```

**示例 3:**

```
输入：arr = [1,1,0,0,1]
输出：[0,2]
```

**提示：**

- `3 <= arr.length <= 3 * 104`
- `arr[i]` 是 `0` 或 `1`

## English Statement

You are given an array `arr` which consists of only zeros and ones, divide the array into **three non-empty parts** such that all of these parts represent the same binary value.

If it is possible, return any `[i, j]` with `i + 1 < j`, such that:

- `arr[0], arr[1], ..., arr[i]` is the first part,
- `arr[i + 1], arr[i + 2], ..., arr[j - 1]` is the second part, and
- `arr[j], arr[j + 1], ..., arr[arr.length - 1]` is the third part.
- All three parts have equal binary values.

If it is not possible, return `[-1, -1]`.

Note that the entire part is used when considering what binary value it represents. For example, `[1,1,0]` represents `6` in decimal, not `3`. Also, leading zeros **are allowed**, so `[0,1,1]` and `[1,1]` represent the same value.

**Example 1:**

```
Input: arr = [1,0,1,0,1]
Output: [0,3]
```

**Example 2:**

```
Input: arr = [1,1,0,1,1]
Output: [-1,-1]
```

**Example 3:**

```
Input: arr = [1,1,0,0,1]
Output: [0,2]
```

**Constraints:**

- `3 <= arr.length <= 3 * 104`
- `arr[i]` is `0` or `1`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def threeEqualParts(self, arr: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> threeEqualParts(vector<int>& arr) {
        
    }
};
```
