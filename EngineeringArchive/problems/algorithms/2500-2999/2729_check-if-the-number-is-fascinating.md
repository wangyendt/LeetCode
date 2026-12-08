---
id: "2729"
slug: "check-if-the-number-is-fascinating"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","math"]
ac_rate: 60.91825307950728
likes: 11
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-the-number-is-fascinating/"
leetcode_com_url: "https://leetcode.com/problems/check-if-the-number-is-fascinating/"
---

# 2729. 判断一个数是否迷人 / Check if The Number is Fascinating

## 中文题目

给你一个三位数整数 `n` 。

如果经过以下修改得到的数字 **恰好** 包含数字 `1` 到 `9` 各一次且不包含任何 `0` ，那么我们称数字 `n` 是 **迷人的** ：

- 将 `n` 与数字 `2 * n` 和 `3 * n` **连接** 。

如果 `n` 是迷人的，返回 `true`，否则返回 `false` 。

**连接** 两个数字表示把它们首尾相接连在一起。比方说 `121` 和 `371` 连接得到 `121371` 。

**示例 1：**

```
输入：n = 192
输出：true
解释：我们将数字 n = 192 ，2 * n = 384 和 3 * n = 576 连接，得到 192384576 。这个数字包含 1 到 9 恰好各一次。
```

**示例 2：**

```
输入：n = 100
输出：false
解释：我们将数字 n = 100 ，2 * n = 200 和 3 * n = 300 连接，得到 100200300 。这个数字不符合上述条件。
```

**提示：**

- `100 <= n <= 999`

## English Statement

You are given an integer `n` that consists of exactly `3` digits.

We call the number `n` **fascinating** if, after the following modification, the resulting number contains all the digits from `1` to `9` **exactly** once and does not contain any `0`'s:

- **Concatenate** `n` with the numbers `2 * n` and `3 * n`.

Return `true` *if* `n` *is fascinating, or* `false` *otherwise*.

**Concatenating** two numbers means joining them together. For example, the concatenation of `121` and `371` is `121371`.

**Example 1:**

```
Input: n = 192
Output: true
Explanation: We concatenate the numbers n = 192 and 2 * n = 384 and 3 * n = 576. The resulting number is 192384576. This number contains all the digits from 1 to 9 exactly once.
```

**Example 2:**

```
Input: n = 100
Output: false
Explanation: We concatenate the numbers n = 100 and 2 * n = 200 and 3 * n = 300. The resulting number is 100200300. This number does not satisfy any of the conditions.
```

**Constraints:**

- `100 <= n <= 999`

## Hints

- Consider changing the number to the way it is described in the statement.
- Check if the resulting number contains all the digits from 1 to 9 exactly once.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def isFascinating(self, n: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isFascinating(int n) {
        
    }
};
```
