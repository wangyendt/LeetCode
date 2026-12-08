---
id: "3853"
slug: "merge-close-characters"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","simulation"]
ac_rate: 65.28755868544602
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/merge-close-characters/"
leetcode_com_url: "https://leetcode.com/problems/merge-close-characters/"
---

# 3853. 合并靠近字符 / Merge Close Characters

## 中文题目

给你一个由小写英文字母组成的字符串 `s` 和一个整数 `k`。

在 **当前** 字符串 `s` 中，如果两个 **相同** 字符之间的下标距离 **至多** 为 `k`，则认为它们是 **靠近** 的。

当两个字符 **靠近** 时，右侧的字符会合并到左侧。合并操作 **逐个** 发生，每次合并后，字符串都会更新，直到无法再进行合并为止。

返回执行所有可能合并后的最终字符串。

**注意**：如果可以进行多次合并，请始终选择 **左侧下标最小** 的那一对进行合并。如果多对字符共享最小的左侧下标，请选择 **右侧下标最小** 的那一对。

**示例 1：**

**输入：** s = "abca", k = 3

**输出：** "abc"

**解释：**

- 下标 `i = 0` 和 `i = 3` 处的字符 `'a'` 是靠近的，因为 `3 - 0 = 3 <= k`。
- 将它们合并到左侧的 `'a'`，得到 `s = "abc"`。
- 没有其他相同的字符是靠近的，因此不再发生合并。

**示例 2：**

**输入：** s = "aabca", k = 2

**输出：** "abca"

**解释：**

- 下标 `i = 0` 和 `i = 1` 处的字符 `'a'` 是靠近的，因为 `1 - 0 = 1 <= k`。
- 将它们合并到左侧的 `'a'`，得到 `s = "abca"`。
- 现在剩余的字符 `'a'` 分别位于下标 `i = 0` 和 `i = 3`，它们不再靠近，因为 `k < 3`，所以不再发生合并。

**示例 3：**

**输入：** s = "yybyzybz", k = 2

**输出：** "ybzybz"

**解释：**

- 下标 `i = 0` 和 `i = 1` 处的字符 `'y'` 是靠近的，因为 `1 - 0 = 1 <= k`。
- 将它们合并到左侧的 `'y'`，得到 `s = "ybyzybz"`。
- 现在下标 `i = 0` 和 `i = 2` 处的字符 `'y'` 是靠近的，因为 `2 - 0 = 2 <= k`。
- 将它们合并到左侧的 `'y'`，得到 `s = "ybzybz"`。
- 没有其他相同的字符是靠近的，因此不再发生合并。

**提示：**

- `1 <= s.length <= 100`
- `1 <= k <= s.length`
- `s` 由小写英文字母组成。

## English Statement

You are given a string `s` consisting of lowercase English letters and an integer `k`.

Two **equal** characters in the **current** string `s` are considered **close** if the distance between their indices is **at most** `k`.

When two characters are **close**, the right one merges into the left. Merges happen **one at a time**, and after each merge, the string updates until no more merges are possible.

Return the resulting string after performing all possible merges.

**Note**: If multiple merges are possible, always merge the pair with the **smallest left** index. If multiple pairs share the smallest left index, choose the pair with the **smallest right** index.

**Example 1:**

**Input:** s = "abca", k = 3

**Output:** "abc"

**Explanation:**

- **​​​​​​​**Characters `'a'` at indices `i = 0` and `i = 3` are close as `3 - 0 = 3 <= k`.
- Merge them into the left `'a'` and `s = "abc"`.
- No other equal characters are close, so no further merges occur.

**Example 2:**

**Input:** s = "aabca", k = 2

**Output:** "abca"

**Explanation:**

- Characters `'a'` at indices `i = 0` and `i = 1` are close as `1 - 0 = 1 <= k`.
- Merge them into the left `'a'` and `s = "abca"`.
- Now the remaining `'a'` characters at indices `i = 0` and `i = 3` are not close as `k < 3`, so no further merges occur.

**Example 3:**

**Input:** s = "yybyzybz", k = 2

**Output:** "ybzybz"

**Explanation:**

- Characters `'y'` at indices `i = 0` and `i = 1` are close as `1 - 0 = 1 <= k`.
- Merge them into the left `'y'` and `s = "ybyzybz"`.
- Now the characters `'y'` at indices `i = 0` and `i = 2` are close as `2 - 0 = 2 <= k`.
- Merge them into the left `'y'` and `s = "ybzybz"`.
- No other equal characters are close, so no further merges occur.

**Constraints:**

- `1 <= s.length <= 100`
- `1 <= k <= s.length`
- `s` consists of lowercase English letters.

## Hints

- Simulate as described

## Similar Questions

- [合并靠近字符 II](https://leetcode.cn/problems/merge-close-characters-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def mergeCharacters(self, s: str, k: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string mergeCharacters(string s, int k) {
        
    }
};
```
