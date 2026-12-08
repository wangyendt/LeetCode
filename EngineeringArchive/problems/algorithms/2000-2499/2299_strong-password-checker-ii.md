---
id: "2299"
slug: "strong-password-checker-ii"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 65.10395797159521
likes: 51
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/strong-password-checker-ii/"
leetcode_com_url: "https://leetcode.com/problems/strong-password-checker-ii/"
---

# 2299. 强密码检验器 II / Strong Password Checker II

## 中文题目

如果一个密码满足以下所有条件，我们称它是一个 **强** 密码：

- 它有至少 `8` 个字符。
- 至少包含 **一个小写英文** 字母。
- 至少包含 **一个大写英文** 字母。
- 至少包含 **一个数字** 。
- 至少包含 **一个特殊字符** 。特殊字符为：`"!@#$%^&*()-+"` 中的一个。
- 它 **不** 包含 `2` 个连续相同的字符（比方说 `"aab"` 不符合该条件，但是 `"aba"` 符合该条件）。

给你一个字符串 `password` ，如果它是一个 **强** 密码，返回 `true`，否则返回 `false` 。

**示例 1：**

```
输入：password = "IloveLe3tcode!"
输出：true
解释：密码满足所有的要求，所以我们返回 true 。
```

**示例 2：**

```
输入：password = "Me+You--IsMyDream"
输出：false
解释：密码不包含数字，且包含 2 个连续相同的字符。所以我们返回 false 。
```

**示例 3：**

```
输入：password = "1aB!"
输出：false
解释：密码不符合长度要求。所以我们返回 false 。
```

**提示：**

- `1 <= password.length <= 100`
- `password` 包含字母，数字和 `"!@#$%^&*()-+"` 这些特殊字符。

## English Statement

A password is said to be **strong** if it satisfies all the following criteria:

- It has at least `8` characters.
- It contains at least **one lowercase** letter.
- It contains at least **one uppercase** letter.
- It contains at least **one digit**.
- It contains at least **one special character**. The special characters are the characters in the following string: `"!@#$%^&*()-+"`.
- It does **not** contain `2` of the same character in adjacent positions (i.e., `"aab"` violates this condition, but `"aba"` does not).

Given a string `password`, return `true` *if it is a **strong** password*. Otherwise, return `false`.

**Example 1:**

```
Input: password = "IloveLe3tcode!"
Output: true
Explanation: The password meets all the requirements. Therefore, we return true.
```

**Example 2:**

```
Input: password = "Me+You--IsMyDream"
Output: false
Explanation: The password does not contain a digit and also contains 2 of the same character in adjacent positions. Therefore, we return false.
```

**Example 3:**

```
Input: password = "1aB!"
Output: false
Explanation: The password does not meet the length requirement. Therefore, we return false.
```

**Constraints:**

- `1 <= password.length <= 100`
- `password` consists of letters, digits, and special characters: `"!@#$%^&*()-+"`.

## Hints

- You can use a boolean flag to define certain types of characters seen in the string.
- In the end, check if all boolean flags have ended up True, and do not forget to check the "adjacent" and "length" criteria.

## Similar Questions

- [强密码检验器](https://leetcode.cn/problems/strong-password-checker/) (Hard)
- [验证IP地址](https://leetcode.cn/problems/validate-ip-address/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def strongPasswordCheckerII(self, password: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool strongPasswordCheckerII(string password) {
        
    }
};
```
