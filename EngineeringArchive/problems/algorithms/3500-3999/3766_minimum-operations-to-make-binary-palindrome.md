---
id: "3766"
slug: "minimum-operations-to-make-binary-palindrome"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","two-pointers","binary-search"]
ac_rate: 55.1327675882836
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-binary-palindrome/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-binary-palindrome/"
---

# 3766. 将数字变成二进制回文数的最少操作 / Minimum Operations to Make Binary Palindrome

## 中文题目

给你一个整数数组 `nums`。

对于每个元素 `nums[i]`，你可以执行以下操作 **任意** 次（包括零次）：

- 将 `nums[i]` 加 1，或者
- 将 `nums[i]` 减 1。

如果一个数的二进制表示（不包含前导零）正读和反读都一样，则称该数为 **二进制回文数**。

你的任务是返回一个整数数组 `ans`，其中 `ans[i]` 表示将 `nums[i]` 转换为 **二进制回文数** 所需的 **最小** 操作次数。

**示例 1：**

**输入：**nums = \[1,2,4\]

**输出：**\[0,1,1\]

**解释：**

一种最优的操作集合如下：

| `nums[i]` | `nums[i]` 的二进制 | 最近的<br> 回文数 | 回文数的<br> 二进制 | 所需操作 | `ans[i]` |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 1 | 已经是回文数 | 0 |
| 2 | 10 | 3 | 11 | 加 1 | 1 |
| 4 | 100 | 3 | 11 | 减 1 | 1 |

因此，`ans = [0, 1, 1]`。

**示例 2：**

**输入：**nums = \[6,7,12\]

**输出：**\[1,0,3\]

**解释：**

一种最优的操作集合如下：

| `nums[i]` | `nums[i]` 的二进制 | 最近的<br> 回文数 | 回文数的<br> 二进制 | 所需操作 | `ans[i]` |
| --- | --- | --- | --- | --- | --- |
| 6 | 110 | 5 | 101 | 减 1 | 1 |
| 7 | 111 | 7 | 111 | 已经是回文数 | 0 |
| 12 | 1100 | 15 | 1111 | 加 3 | 3 |

因此，`ans = [1, 0, 3]`。

**提示：**

- `1 <= nums.length <= 5000`
- `1 <= nums[i] <= 5000`

## English Statement

You are given an integer array `nums`.

For each element `nums[i]`, you may perform the following operations **any** number of times (including zero):

- Increase `nums[i]` by 1, or
- Decrease `nums[i]` by 1.

A number is called a **binary palindrome** if its binary representation without leading zeros reads the same forward and backward.

Your task is to return an integer array `ans`, where `ans[i]` represents the **minimum** number of operations required to convert `nums[i]` into a **binary palindrome**.

**Example 1:**

**Input:** nums = \[1,2,4\]

**Output:** \[0,1,1\]

**Explanation:**

One optimal set of operations:

| `nums[i]` | Binary(`nums[i]`) | Nearest<br> Palindrome | Binary<br> (Palindrome) | Operations Required | `ans[i]` |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 1 | Already palindrome | 0 |
| 2 | 10 | 3 | 11 | Increase by 1 | 1 |
| 4 | 100 | 3 | 11 | Decrease by 1 | 1 |

Thus, `ans = [0, 1, 1]`.

**Example 2:**

**Input:** nums = \[6,7,12\]

**Output:** \[1,0,3\]

**Explanation:**

One optimal set of operations:

| `nums[i]` | Binary(`nums[i]`) | Nearest<br> Palindrome | Binary<br> (Palindrome) | Operations Required | `ans[i]` |
| --- | --- | --- | --- | --- | --- |
| 6 | 110 | 5 | 101 | Decrease by 1 | 1 |
| 7 | 111 | 7 | 111 | Already palindrome | 0 |
| 12 | 1100 | 15 | 1111 | Increase by 3 | 3 |

Thus, `ans = [1, 0, 3]`.

**Constraints:**

- `1 <= nums.length <= 5000`
- `​​​​​​​1 <= nums[i] <= 5000`

## Hints

- Preprocess the binary palindromes
- For each `nums[i]` find the closest binary palindrome from the preprocessed values

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> minOperations(vector<int>& nums) {
        
    }
};
```
