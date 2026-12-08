---
id: "面试题 16.18"
slug: "pattern-matching-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["math","string","backtracking","enumeration"]
ac_rate: 34.06814619255837
likes: 156
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/pattern-matching-lcci/"
leetcode_com_url: "https://leetcode.com/problems/pattern-matching-lcci/"
---

# 面试题 16.18. 模式匹配 / Pattern Matching LCCI

## 中文题目

你有两个字符串，即`pattern`和`value`。 `pattern`字符串由字母`"a"`和`"b"`组成，用于描述字符串中的模式。例如，字符串`"catcatgocatgo"`匹配模式`"aabab"`（其中`"cat"`是`"a"`，`"go"`是`"b"`），该字符串也匹配像`"a"`、`"ab"`和`"b"`这样的模式。但需注意`"a"`和`"b"`不能同时表示相同的字符串。编写一个方法判断`value`字符串是否匹配`pattern`字符串。

**示例 1：**

```
输入： pattern = "abba", value = "dogcatcatdog"
输出： true
```

**示例 2：**

```
输入： pattern = "abba", value = "dogcatcatfish"
输出： false
```

**示例 3：**

```
输入： pattern = "aaaa", value = "dogcatcatdog"
输出： false
```

**示例 4：**

```
输入： pattern = "abba", value = "dogdogdogdog"
输出： true
解释： "a"="dogdog",b=""，反之也符合规则
```

**提示：**

- `0 <= len(pattern) <= 1000`
- `0 <= len(value) <= 1000`
- 你可以假设`pattern`只包含字母`"a"`和`"b"`，`value`仅包含小写字母。

## English Statement

You are given two strings, pattern and value. The pattern string consists of just the letters a and b, describing a pattern within a string. For example, the string catcatgocatgo matches the pattern aabab (where cat is a and go is b). It also matches patterns like a, ab, and b. Write a method to determine if value matches pattern. a and b cannot be the same string.

**Example 1:**

```
Input:  pattern = "abba", value = "dogcatcatdog"
Output:  true
```

**Example 2:**

```
Input:  pattern = "abba", value = "dogcatcatfish"
Output:  false
```

**Example 3:**

```
Input:  pattern = "aaaa", value = "dogcatcatdog"
Output:  false
```

**Example 4:**

```
Input:  pattern = "abba", value = "dogdogdogdog"
Output:  true
Explanation:  "a"="dogdog",b=""，vice versa.
```

**Note:**

- `0 <= len(pattern) <= 1000`
- `0 <= len(value) <= 1000`
- `pattern` only contains `"a"` and `"b"`, `value` only contains lowercase letters.

## Hints

- 从蛮力解法开始。你能试一下a和b的所有可能性吗?
- 观察其中一个子字符串，a或b都可以，必须从字符串的开头开始。这减少了可能性的种类。
- 不要忘记处理pattern中的第一个字符是b的可能性。
- 谨慎地选择分析时间复杂度的方式。如果遍历O(n2)个子字符串，每个子字符串都进行O(n)次的字符串比较，那么总体运行时间为O(n3)。
- 假设你确定了一个模式中“a”部分的值。b有多少种可能性?
- 由于a的值决定b的值（反之亦然），并且a或b必须出现于值的起始处，所以你应该只有O(n)种可能来分解模式串。
- 你应该能够有一个O(n2)的算法。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def patternMatching(self, pattern: str, value: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool patternMatching(string pattern, string value) {
        
    }
};
```
