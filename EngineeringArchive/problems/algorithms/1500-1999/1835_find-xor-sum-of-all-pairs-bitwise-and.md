---
id: "1835"
slug: "find-xor-sum-of-all-pairs-bitwise-and"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","math"]
ac_rate: 61.32356308678727
likes: 46
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-xor-sum-of-all-pairs-bitwise-and/"
leetcode_com_url: "https://leetcode.com/problems/find-xor-sum-of-all-pairs-bitwise-and/"
---

# 1835. 所有数对按位与结果的异或和 / Find XOR Sum of All Pairs Bitwise AND

## 中文题目

列表的 **异或和**（**XOR sum**）指对所有元素进行按位 `XOR` 运算的结果。如果列表中仅有一个元素，那么其 **异或和** 就等于该元素。

- 例如，`[1,2,3,4]` 的 **异或和** 等于 `1 XOR 2 XOR 3 XOR 4 = 4` ，而 `[3]` 的 **异或和** 等于 `3` 。

给你两个下标 **从 0 开始** 计数的数组 `arr1` 和 `arr2` ，两数组均由非负整数组成。

根据每个 `(i, j)` 数对，构造一个由 `arr1[i] AND arr2[j]`（按位 `AND` 运算）结果组成的列表。其中 `0 <= i < arr1.length` 且 `0 <= j < arr2.length` 。

返回上述列表的 **异或和** 。

**示例 1：**

```
输入：arr1 = [1,2,3], arr2 = [6,5]
输出：0
解释：列表 = [1 AND 6, 1 AND 5, 2 AND 6, 2 AND 5, 3 AND 6, 3 AND 5] = [0,1,2,0,2,1] ，
异或和 = 0 XOR 1 XOR 2 XOR 0 XOR 2 XOR 1 = 0 。
```

**示例 2：**

```
输入：arr1 = [12], arr2 = [4]
输出：4
解释：列表 = [12 AND 4] = [4] ，异或和 = 4 。
```

**提示：**

- `1 <= arr1.length, arr2.length <= 105`
- `0 <= arr1[i], arr2[j] <= 109`

## English Statement

The **XOR sum** of a list is the bitwise `XOR` of all its elements. If the list only contains one element, then its **XOR sum** will be equal to this element.

- For example, the **XOR sum** of `[1,2,3,4]` is equal to `1 XOR 2 XOR 3 XOR 4 = 4`, and the **XOR sum** of `[3]` is equal to `3`.

You are given two **0-indexed** arrays `arr1` and `arr2` that consist only of non-negative integers.

Consider the list containing the result of `arr1[i] AND arr2[j]` (bitwise `AND`) for every `(i, j)` pair where `0 <= i < arr1.length` and `0 <= j < arr2.length`.

Return *the **XOR sum** of the aforementioned list*.

**Example 1:**

```
Input: arr1 = [1,2,3], arr2 = [6,5]
Output: 0
Explanation: The list = [1 AND 6, 1 AND 5, 2 AND 6, 2 AND 5, 3 AND 6, 3 AND 5] = [0,1,2,0,2,1].
The XOR sum = 0 XOR 1 XOR 2 XOR 0 XOR 2 XOR 1 = 0.
```

**Example 2:**

```
Input: arr1 = [12], arr2 = [4]
Output: 4
Explanation: The list = [12 AND 4] = [4]. The XOR sum = 4.
```

**Constraints:**

- `1 <= arr1.length, arr2.length <= 105`
- `0 <= arr1[i], arr2[j] <= 109`

## Hints

- Think about (a&b) ^ (a&c). Can you simplify this expression?
- It is equal to a&(b^c). Then, (arr1\[i\]&arr2\[0\])^(arr1\[i\]&arr2\[1\]).. = arr1\[i\]&(arr2\[0\]^arr2\[1\]^arr\[2\]...).
- Let arr2XorSum = (arr2\[0\]^arr2\[1\]^arr2\[2\]...), arr1XorSum = (arr1\[0\]^arr1\[1\]^arr1\[2\]...) so the final answer is (arr2XorSum&arr1\[0\]) ^ (arr2XorSum&arr1\[1\]) ^ (arr2XorSum&arr1\[2\]) ^ ... = arr2XorSum & arr1XorSum.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def getXORSum(self, arr1: List[int], arr2: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int getXORSum(vector<int>& arr1, vector<int>& arr2) {
        
    }
};
```
