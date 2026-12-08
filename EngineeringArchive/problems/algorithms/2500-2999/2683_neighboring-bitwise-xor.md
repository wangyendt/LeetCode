---
id: "2683"
slug: "neighboring-bitwise-xor"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array"]
ac_rate: 80.6293847814355
likes: 47
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/neighboring-bitwise-xor/"
leetcode_com_url: "https://leetcode.com/problems/neighboring-bitwise-xor/"
---

# 2683. 相邻值的按位异或 / Neighboring Bitwise XOR

## 中文题目

下标从 **0** 开始、长度为 `n` 的数组 `derived` 是由同样长度为 `n` 的原始 **二进制数组** `original` 通过计算相邻值的 **按位异或（⊕）**派生而来。

特别地，对于范围 `[0, n - 1]` 内的每个下标 `i` ：

- 如果 `i = n - 1` ，那么 `derived[i] = original[i] ⊕ original[0]`
- 否则 `derived[i] = original[i] ⊕ original[i + 1]`

给你一个数组 `derived` ，请判断是否存在一个能够派生得到 `derived` 的 **有效原始二进制数组** `original` 。

如果存在满足要求的原始二进制数组，返回 ***true*** ；否则，返回 ***false*** 。

- 二进制数组是仅由 **0** 和 **1** 组成的数组。

**示例 1：**

```
输入：derived = [1,1,0]
输出：true
解释：能够派生得到 [1,1,0] 的有效原始二进制数组是 [0,1,0] ：
derived[0] = original[0] ⊕ original[1] = 0 ⊕ 1 = 1 
derived[1] = original[1] ⊕ original[2] = 1 ⊕ 0 = 1
derived[2] = original[2] ⊕ original[0] = 0 ⊕ 0 = 0
```

**示例 2：**

```
输入：derived = [1,1]
输出：true
解释：能够派生得到 [1,1] 的有效原始二进制数组是 [0,1] ：
derived[0] = original[0] ⊕ original[1] = 1
derived[1] = original[1] ⊕ original[0] = 1
```

**示例 3：**

```
输入：derived = [1,0]
输出：false
解释：不存在能够派生得到 [1,0] 的有效原始二进制数组。
```

**提示：**

- `n == derived.length`
- `1 <= n <= 105`
- `derived` 中的值不是 **0** 就是 **1** 。

## English Statement

A **0-indexed** array `derived` with length `n` is derived by computing the **bitwise XOR** (⊕) of adjacent values in a **binary array** `original` of length `n`.

Specifically, for each index `i` in the range `[0, n - 1]`:

- If `i = n - 1`, then `derived[i] = original[i] ⊕ original[0]`.
- Otherwise, `derived[i] = original[i] ⊕ original[i + 1]`.

Given an array `derived`, your task is to determine whether there exists a **valid binary array** `original` that could have formed `derived`.

Return ***true** if such an array exists or **false** otherwise.*

- A binary array is an array containing only **0's** and **1's**

**Example 1:**

```
Input: derived = [1,1,0]
Output: true
Explanation: A valid original array that gives derived is [0,1,0].
derived[0] = original[0] ⊕ original[1] = 0 ⊕ 1 = 1 
derived[1] = original[1] ⊕ original[2] = 1 ⊕ 0 = 1
derived[2] = original[2] ⊕ original[0] = 0 ⊕ 0 = 0
```

**Example 2:**

```
Input: derived = [1,1]
Output: true
Explanation: A valid original array that gives derived is [0,1].
derived[0] = original[0] ⊕ original[1] = 1
derived[1] = original[1] ⊕ original[0] = 1
```

**Example 3:**

```
Input: derived = [1,0]
Output: false
Explanation: There is no valid original array that gives derived.
```

**Constraints:**

- `n == derived.length`
- `1 <= n <= 105`
- The values in `derived` are either **0's** or **1's**

## Hints

- Understand that from the original element, we are using each element twice to construct the derived array
- The xor-sum of the derived array should be 0 since there is always a duplicate occurrence of each element.

## Similar Questions

- [相邻元素的按位或](https://leetcode.cn/problems/bitwise-or-of-adjacent-elements/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def doesValidArrayExist(self, derived: List[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool doesValidArrayExist(vector<int>& derived) {
        
    }
};
```
