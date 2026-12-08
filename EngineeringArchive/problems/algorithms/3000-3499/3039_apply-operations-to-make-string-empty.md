---
id: "3039"
slug: "apply-operations-to-make-string-empty"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","counting","sorting"]
ac_rate: 58.02236740117373
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/apply-operations-to-make-string-empty/"
leetcode_com_url: "https://leetcode.com/problems/apply-operations-to-make-string-empty/"
---

# 3039. 进行操作使字符串为空 / Apply Operations to Make String Empty

## 中文题目

给你一个字符串 `s` 。

请你进行以下操作直到 `s` 为 **空** ：

- 每次操作 **依次** 遍历 `'a'` 到 `'z'`，如果当前字符出现在 `s` 中，那么删除出现位置 **最早** 的该字符（如果存在的话）。

例如，最初 `s = "aabcbbca"`。我们执行下述操作：

- 移除下划线的字符 `s = "aabcbbca"`。结果字符串为 `s = "abbca"`。
- 移除下划线的字符 `s = "abbca"`。结果字符串为 `s = "ba"`。
- 移除下划线的字符 `s = "ba"`。结果字符串为 `s = ""`。

请你返回进行 **最后** 一次操作 **之前** 的字符串 `s` 。在上面的例子中，答案是 `"ba"`。

**示例 1：**

```
输入：s = "aabcbbca"
输出："ba"
解释：已经在题目描述中解释。
```

**示例 2：**

```
输入：s = "abcd"
输出："abcd"
解释：我们进行以下操作：
- 删除 s = "abcd" 中加粗加斜字符，得到字符串 s = "" 。
进行最后一次操作之前的字符串为 "abcd" 。
```

**提示：**

- `1 <= s.length <= 5 * 105`
- `s` 只包含小写英文字母。

## English Statement

You are given a string `s`.

Consider performing the following operation until `s` becomes **empty**:

- For **every** alphabet character from `'a'` to `'z'`, remove the **first** occurrence of that character in `s` (if it exists).

For example, let initially `s = "aabcbbca"`. We do the following operations:

- Remove the underlined characters `s = "aabcbbca"`. The resulting string is `s = "abbca"`.
- Remove the underlined characters `s = "abbca"`. The resulting string is `s = "ba"`.
- Remove the underlined characters `s = "ba"`. The resulting string is `s = ""`.

Return *the value of the string* `s` *right **before** applying the **last** operation*. In the example above, answer is `"ba"`.

**Example 1:**

```
Input: s = "aabcbbca"
Output: "ba"
Explanation: Explained in the statement.
```

**Example 2:**

```
Input: s = "abcd"
Output: "abcd"
Explanation: We do the following operation:
- Remove the underlined characters s = "abcd". The resulting string is s = "".
The string just before the last operation is "abcd".
```

**Constraints:**

- `1 <= s.length <= 5 * 105`
- `s` consists only of lowercase English letters.

## Hints

- Before the last operation, only the most frequent characters in the original string will remain.
- Keep only the last occurence of each of the most frequent characters.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def lastNonEmptyString(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string lastNonEmptyString(string s) {
        
    }
};
```
