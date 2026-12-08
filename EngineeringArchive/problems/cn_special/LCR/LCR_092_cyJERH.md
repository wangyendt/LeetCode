---
id: "LCR 092"
slug: "cyJERH"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","dynamic-programming"]
ac_rate: 68.26946546253356
likes: 93
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/cyJERH/"
leetcode_com_url: "https://leetcode.com/problems/cyJERH/"
---

# LCR 092. 将字符串翻转到单调递增

## 中文题目

如果一个由 `'0'` 和 `'1'` 组成的字符串，是以一些 `'0'`（可能没有 `'0'`）后面跟着一些 `'1'`（也可能没有 `'1'`）的形式组成的，那么该字符串是 **单调递增** 的。

我们给出一个由字符 `'0'` 和 `'1'` 组成的字符串 s，我们可以将任何 `'0'` 翻转为 `'1'` 或者将 `'1'` 翻转为 `'0'`。

返回使 s **单调递增** 的最小翻转次数。

**示例 1：**

```
输入：s = "00110"
输出：1
解释：我们翻转最后一位得到 00111.
```

**示例 2：**

```
输入：s = "010110"
输出：2
解释：我们翻转得到 011111，或者是 000111。
```

**示例 3：**

```
输入：s = "00011000"
输出：2
解释：我们翻转得到 00000000。
```

**提示：**

- `1 <= s.length <= 20000`
- s 中只包含字符 `'0'` 和 `'1'`

注意：本题与主站 926 题相同： [https://leetcode.cn/problems/flip-string-to-monotone-increasing/](https://leetcode.cn/problems/flip-string-to-monotone-increasing/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minFlipsMonoIncr(self, s: str) -> int:
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minFlipsMonoIncr(string s) {

    }
};
```
