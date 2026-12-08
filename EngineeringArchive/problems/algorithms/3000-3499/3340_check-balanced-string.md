---
id: "3340"
slug: "check-balanced-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 85.94420932315961
likes: 23
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/check-balanced-string/"
leetcode_com_url: "https://leetcode.com/problems/check-balanced-string/"
---

# 3340. 检查平衡字符串 / Check Balanced String

## 中文题目

给你一个仅由数字 0 - 9 组成的字符串 `num`。如果偶数下标处的数字之和等于奇数下标处的数字之和，则认为该数字字符串是一个 **平衡字符串**。

如果 `num` 是一个 **平衡字符串**，则返回 `true`；否则，返回 `false`。

**示例 1：**

**输入：**num = "1234"

**输出：**false

**解释：**

- 偶数下标处的数字之和为 `1 + 3 = 4`，奇数下标处的数字之和为 `2 + 4 = 6`。
- 由于 4 不等于 6，`num` 不是平衡字符串。

**示例 2：**

**输入：**num = "24123"

**输出：**true

**解释：**

- 偶数下标处的数字之和为 `2 + 1 + 3 = 6`，奇数下标处的数字之和为 `4 + 2 = 6`。
- 由于两者相等，`num` 是平衡字符串。

**提示：**

- `2 <= num.length <= 100`
- `num` 仅由数字 0 - 9 组成。

## English Statement

You are given a string `num` consisting of only digits. A string of digits is called **balanced** if the sum of the digits at even indices is equal to the sum of digits at odd indices.

Return `true` if `num` is **balanced**, otherwise return `false`.

**Example 1:**

**Input:** num = "1234"

**Output:** false

**Explanation:**

- The sum of digits at even indices is `1 + 3 == 4`, and the sum of digits at odd indices is `2 + 4 == 6`.
- Since 4 is not equal to 6, `num` is not balanced.

**Example 2:**

**Input:** num = "24123"

**Output:** true

**Explanation:**

- The sum of digits at even indices is `2 + 1 + 3 == 6`, and the sum of digits at odd indices is `4 + 2 == 6`.
- Since both are equal the `num` is balanced.

**Constraints:**

- `2 <= num.length <= 100`
- `num` consists of digits only

## Hints

_No hints available._

## Similar Questions

- [平衡二叉树](https://leetcode.cn/problems/balanced-binary-tree/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def isBalanced(self, num: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isBalanced(string num) {
        
    }
};
```
