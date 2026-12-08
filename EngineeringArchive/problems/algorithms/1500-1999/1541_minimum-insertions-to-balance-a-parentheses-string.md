---
id: "1541"
slug: "minimum-insertions-to-balance-a-parentheses-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","greedy","string","bracket-sequences"]
ac_rate: 51.548822541188954
likes: 116
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-insertions-to-balance-a-parentheses-string/"
leetcode_com_url: "https://leetcode.com/problems/minimum-insertions-to-balance-a-parentheses-string/"
---

# 1541. 平衡括号字符串的最少插入次数 / Minimum Insertions to Balance a Parentheses String

## 中文题目

给定一个仅包含字符 `'('` 和 `')'` 的括号字符串 `s`。如果一个括号字符串可以通过以下规则构成，则称其为 **平衡** 的：

- 空字符串是平衡的。
- 如果 `A` 是平衡的，那么 `'('` + `A` + `'))'` 也是平衡的。
- 如果 `A` 和 `B` 都是平衡的，那么它们拼接后的字符串也是平衡的。

换句话说，每个左括号 `'('` 都必须与其后面一对连续的右括号 `'))'` 匹配，并且每个右括号都必须恰好属于这样一对匹配的右括号。

例如，`"())"`、`"())(())))"` 和 `"(())())))"` 是平衡的，而 `")()"`、`"()))"` 和 `"(()))"` 不是平衡的。

你可以在字符串的任意位置插入字符 `'('` 和 `')'`，使其变为平衡字符串。

返回使 `s` 变为平衡字符串所需的 **最少** 插入次数。

**示例 1：**

**输入：** s = "(()))"

**输出：** 1

**解释：**

第二个 `'('` 与两个连续的 `')'` 匹配，但第一个 `'('` 只有一个与之匹配的 `')'`。我们需要在字符串末尾再插入一个 `')'`，使字符串变为 `"(())))"`，此时字符串是平衡的。

**示例 2：**

**输入：** s = "())"

**输出：** 0

**解释：**

字符串已经是平衡的，因为其中的 `'('` 后面有两个连续的 `')'`，并且这两个右括号恰好构成与该左括号匹配的一对右括号。

**示例 3：**

**输入：** s = "))())("

**输出：** 3

**解释：**

在字符串开头插入一个 `'('`，与最前面的 `'))'` 匹配；在字符串末尾插入 `'))'`，与最后一个 `'('` 匹配。总共需要插入 3 个括号。

**提示：**

- `1 <= s.length <= 105`
- `s` 仅由 `'('` 和 `')'` 组成。

## English Statement

You are given a parentheses string `s` containing only the characters `'('` and `')'`. A parentheses string is **balanced** if it can be formed using the following rules:

- The empty string is balanced.
- If `A` is balanced, then `'('` + `A` + `'))'` is balanced.
- If `A` and `B` are balanced, then their concatenation is balanced.

In other words, every left parenthesis `'('` must have a corresponding pair of two consecutive right parentheses `'))'` that comes after it, and every right parenthesis must belong to exactly one such matching pair.

For example, `"())"`, `"())(())))"` and `"(())())))"` are balanced, while `")()"`, `"()))"` and `"(()))"` are not balanced.

You can insert the characters `'('` and `')'` at any position of the string to balance it if needed.

Return the **minimum** number of insertions needed to make `s` balanced.

**Example 1:**

**Input:** s = "(()))"

**Output:** 1

**Explanation:**

The second `'('` is matched with two consecutive `')'`, but the first `'('` has only one matching `')'`. We need to insert one more `')'` at the end to make the string `"(())))"`, which is balanced.

**Example 2:**

**Input:** s = "())"

**Output:** 0

**Explanation:**

The string is already balanced because its `'('` is followed by two consecutive `')'`, and both right parentheses belong to that matching pair.

**Example 3:**

**Input:** s = "))())("

**Output:** 3

**Explanation:**

Insert `'('` at the beginning to match the first `'))'`, and insert `'))'` at the end to match the last `'('`. Three insertions are needed in total.

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of `'('` and `')'` only.

## Hints

- Use a stack to keep opening brackets. If you face single closing ')' add 1 to the answer and consider it as '))'.
- If you have '))' with empty stack, add 1 to the answer, If after finishing you have x opening remaining in the stack, add 2x to the answer.

## Similar Questions

- [使字符串平衡的最小交换次数](https://leetcode.cn/problems/minimum-number-of-swaps-to-make-the-string-balanced/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minInsertions(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minInsertions(string s) {
        
    }
};
```
