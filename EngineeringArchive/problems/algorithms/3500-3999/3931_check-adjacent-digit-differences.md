---
id: "3931"
slug: "check-adjacent-digit-differences"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 81.94977843426884
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/check-adjacent-digit-differences/"
leetcode_com_url: "https://leetcode.com/problems/check-adjacent-digit-differences/"
---

# 3931. 检查相邻数字差 / Check Adjacent Digit Differences

## 中文题目

给你一个由数字组成的字符串 `s`。

如果每一对 **相邻** 数字之间的 **绝对差** 都至多为 2，则返回 `true`；否则返回 `false`。

`a` 和 `b` 之间的绝对差定义为 `abs(a - b)`。

**示例 1：**

**输入：** s = "132"

**输出：** true

**解释：**

- `s[0]` 和 `s[1]` 处数字的绝对差为 `abs(1 - 3) = 2`。
- `s[1]` 和 `s[2]` 处数字的绝对差为 `abs(3 - 2) = 1`。
- 由于两个差值都至多为 2，因此答案为 `true`。

**示例 2：**

**输入：** s = "129"

**输出：** false

**解释：**

- `s[0]` 和 `s[1]` 处数字的绝对差为 `abs(1 - 2) = 1`。
- `s[1]` 和 `s[2]` 处数字的绝对差为 `abs(2 - 9) = 7`，大于 2。
- 因此，答案为 `false`。

**提示：**

- `2 <= s.length <= 100`
- `s` 仅由数字组成。

## English Statement

You are given a string `s` consisting of digits.

Return `true` if the **absolute difference** between every pair of **adjacent** digits is at most 2, otherwise return `false`.

The absolute difference between `a` and `b` is defined as `abs(a - b)`.

**Example 1:**

**Input:** s = "132"

**Output:** true

**Explanation:**

- The absolute difference between digits at `s[0]` and `s[1]` is `abs(1 - 3) = 2`.
- The absolute difference between digits at `s[1]` and `s[2]` is `abs(3 - 2) = 1`.
- Since both differences are at most 2, the answer is true.

**Example 2:**

**Input:** s = "129"

**Output:** false

**Explanation:**

- The absolute difference between digits at `s[0]` and `s[1]` is `abs(1 - 2) = 1`.
- The absolute difference between digits at `s[1]` and `s[2]` is `abs(2 - 9) = 7`, which is greater than 2.
- Therefore, the answer is false.

**Constraints:**

- `2 <= s.length <= 100`
- `s` consists only of digits.

## Hints

- Pure simulation problem.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def isAdjacentDiffAtMostTwo(self, s: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isAdjacentDiffAtMostTwo(string s) {
        
    }
};
```
