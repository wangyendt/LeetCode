---
id: "3889"
slug: "mirror-frequency-distance"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","counting"]
ac_rate: 66.79084619478446
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/mirror-frequency-distance/"
leetcode_com_url: "https://leetcode.com/problems/mirror-frequency-distance/"
---

# 3889. 镜像频次距离 / Mirror Frequency Distance

## 中文题目

给你一个由小写英文字母和数字组成的字符串 `s`。

对于每个字符，其 **镜像字符** 根据逆序定义其字符集合：

- 对于字母，某字符的镜像字符是字母表中从末尾与其位置相同的字母。

  - 例如，`'a'` 的镜像字符是 `'z'`，`'b'` 的镜像字符是 `'y'`，以此类推。
- 对于数字，某字符的镜像字符是范围 `'0'` 到 `'9'` 中从末尾与其位置相同的数字。

  - 例如，`'0'` 的镜像字符是 `'9'`，`'1'` 的镜像字符是 `'8'`，以此类推。

对于字符串中每个 **唯一** 字符 `c`：

- 设 `m` 为其 **镜像字符** 。
- 设 `freq(x)` 表示字符 `x` 在字符串中出现的次数。
- 计算其与镜像字符出现次数之间的 **绝对差**，定义为：`|freq(c) - freq(m)|`

镜像对 `(c, m)` 和 `(m, c)` 被视为相同，只能被计算 **一次** 。

返回一个整数，表示所有这些 **不同的镜像对** 的绝对差之和。

**示例 1：**

**输入：** s = "ab1z9"

**输出：** 3

**解释：**

对于每个镜像对：

| `c` | `m` | `freq(c)` | `freq(m)` | `\|freq(c) - freq(m)\|` |
| --- | --- | --- | --- | --- |
| a | z | 1 | 1 | 0 |
| b | y | 1 | 0 | 1 |
| 1 | 8 | 1 | 0 | 1 |
| 9 | 0 | 1 | 0 | 1 |

因此，答案是 `0 + 1 + 1 + 1 = 3`。

**示例 2：**

**输入：** s = "4m7n"

**输出：** 2

**解释：**

| `c` | `m` | `freq(c)` | `freq(m)` | `\|freq(c) - freq(m)\|` |
| --- | --- | --- | --- | --- |
| 4 | 5 | 1 | 0 | 1 |
| m | n | 1 | 1 | 0 |
| 7 | 2 | 1 | 0 | 1 |

因此，答案是 `1 + 0 + 1 = 2`。

**示例 3：**

**输入：**s = "byby"

**输出：**0

**解释：**

| `c` | `m` | `freq(c)` | `freq(m)` | `\|freq(c) - freq(m)\|` |
| --- | --- | --- | --- | --- |
| b | y | 2 | 2 | 0 |

因此，答案是 0 。

**提示:**

- `1 <= s.length <= 5 * 105`
- `s` 仅由小写英文字母和数字组成。

## English Statement

You are given a string `s` consisting of lowercase English letters and digits.

For each character, its **mirror character** is defined by reversing the order of its character set:

- For letters, the mirror of a character is the letter at the same position from the end of the alphabet.

  - For example, the mirror of `'a'` is `'z'`, and the mirror of `'b'` is `'y'`, and so on.
- For digits, the mirror of a character is the digit at the same position from the end of the range `'0'` to `'9'`.

  - For example, the mirror of `'0'` is `'9'`, and the mirror of `'1'` is `'8'`, and so on.

For each **unique** character `c` in the string:

- Let `m` be its **mirror** character.
- Let `freq(x)` denote the number of times character `x` appears in the string.
- Compute the **absolute difference** between their **frequencies**, defined as: `|freq(c) - freq(m)|`

The mirror pairs `(c, m)` and `(m, c)` are the same and must be counted **only once**.

Return an integer denoting the total sum of these values over all such **distinct mirror pairs**.

**Example 1:**

**Input:** s = "ab1z9"

**Output:** 3

**Explanation:**

For every mirror pair:

| `c` | `m` | `freq(c)` | `freq(m)` | `\|freq(c) - freq(m)\|` |
| --- | --- | --- | --- | --- |
| a | z | 1 | 1 | 0 |
| b | y | 1 | 0 | 1 |
| 1 | 8 | 1 | 0 | 1 |
| 9 | 0 | 1 | 0 | 1 |

Thus, the answer is `0 + 1 + 1 + 1 = 3`.

**Example 2:**

**Input:** s = "4m7n"

**Output:** 2

**Explanation:**

| `c` | `m` | `freq(c)` | `freq(m)` | `\|freq(c) - freq(m)\|` |
| --- | --- | --- | --- | --- |
| 4 | 5 | 1 | 0 | 1 |
| m | n | 1 | 1 | 0 |
| 7 | 2 | 1 | 0 | 1 |

Thus, the answer is `1 + 0 + 1 = 2`.​​​​​​​

**Example 3:**

**Input:** s = "byby"

**Output:** 0

**Explanation:**

| `c` | `m` | `freq(c)` | `freq(m)` | `\|freq(c) - freq(m)\|` |
| --- | --- | --- | --- | --- |
| b | y | 2 | 2 | 0 |

Thus, the answer is 0.

**Constraints:**

- `1 <= s.length <= 5 * 105`
- `s` consists only of lowercase English letters and digits.

## Hints

- Simulate as described using two pointers

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def mirrorFrequency(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int mirrorFrequency(string s) {
        
    }
};
```
