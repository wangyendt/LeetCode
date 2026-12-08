---
id: "3579"
slug: "minimum-steps-to-convert-string-with-operations"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","dynamic-programming"]
ac_rate: 68.58804865150714
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-steps-to-convert-string-with-operations/"
leetcode_com_url: "https://leetcode.com/problems/minimum-steps-to-convert-string-with-operations/"
---

# 3579. 字符串转换需要的最小操作数 / Minimum Steps to Convert String with Operations

## 中文题目

给你两个长度相等的字符串 `word1` 和 `word2`。你的任务是将 `word1` 转换成 `word2`。

为此，可以将 `word1` 分割成一个或多个**连续子字符串**。对于每个子字符串 `substr`，可以执行以下操作：

1. **替换：**将 `substr` 中任意一个索引处的字符替换为另一个小写字母。
2. **交换：**交换 `substr` 中任意两个字符的位置。
3. **反转子串：**将 `substr` 进行反转。

每种操作计为 **一次** ，并且每个子串中的每个字符在每种操作中最多只能使用一次（即任何字符的下标不能参与超过一次替换、交换或反转操作）。

返回将 `word1` 转换为 `word2` 所需的 **最小操作数** 。

**子串** 是字符串中任意一个连续且非空的字符序列。

**示例 1：**

**输入：** word1 = "abcdf", word2 = "dacbe"

**输出：** 4

**解释：**

将 `word1` 分割为 `"ab"`、`"c"` 和 `"df"`。操作如下：

- 对于子串 `"ab"`：

  - 执行类型 3 的操作：`"ab" -> "ba"`。
  - 执行类型 1 的操作：`"ba" -> "da"`。
- 对于子串 `"c"`：无需操作。
- 对于子串 `"df"`：

  - 执行类型 1 的操作：`"df" -> "bf"`。
  - 执行类型 1 的操作：`"bf" -> "be"`。

**示例 2：**

**输入：** word1 = "abceded", word2 = "baecfef"

**输出：** 4

**解释：**

将 `word1` 分割为 `"ab"`、`"ce"` 和 `"ded"`。操作如下：

- 对于子串 `"ab"`：

  - 执行类型 2 的操作：`"ab" -> "ba"`。
- 对于子串 `"ce"`：

  - 执行类型 2 的操作：`"ce" -> "ec"`。
- 对于子串 `"ded"`：

  - 执行类型 1 的操作：`"ded" -> "fed"`。
  - 执行类型 1 的操作：`"fed" -> "fef"`。

**示例 3：**

**输入：** word1 = "abcdef", word2 = "fedabc"

**输出：** 2

**解释：**

将 `word1` 分割为 `"abcdef"`。操作如下：

- 对于子串 `"abcdef"`：

  - 执行类型 3 的操作：`"abcdef" -> "fedcba"`。
  - 执行类型 2 的操作：`"fedcba" -> "fedabc"`。

**提示：**

- `1 <= word1.length == word2.length <= 100`
- `word1` 和 `word2` 仅由小写英文字母组成。

## English Statement

You are given two strings, `word1` and `word2`, of equal length. You need to transform `word1` into `word2`.

For this, divide `word1` into one or more **contiguous substrings**. For each substring `substr` you can perform the following operations:

1. **Replace:** Replace the character at any one index of `substr` with another lowercase English letter.
2. **Swap:** Swap any two characters in `substr`.
3. **Reverse Substring:** Reverse `substr`.

Each of these counts as **one** operation and each character of each substring can be used in each type of operation at most once (i.e. no single index may be involved in more than one replace, one swap, or one reverse).

Return the **minimum number of operations** required to transform `word1` into `word2`.

**Example 1:**

**Input:** word1 = "abcdf", word2 = "dacbe"

**Output:** 4

**Explanation:**

Divide `word1` into `"ab"`, `"c"`, and `"df"`. The operations are:

- For the substring `"ab"`,

  - Perform operation of type 3 on `"ab" -> "ba"`.
  - Perform operation of type 1 on `"ba" -> "da"`.
- For the substring `"c"` do no operations.
- For the substring `"df"`,

  - Perform operation of type 1 on `"df" -> "bf"`.
  - Perform operation of type 1 on `"bf" -> "be"`.

**Example 2:**

**Input:** word1 = "abceded", word2 = "baecfef"

**Output:** 4

**Explanation:**

Divide `word1` into `"ab"`, `"ce"`, and `"ded"`. The operations are:

- For the substring `"ab"`,

  - Perform operation of type 2 on `"ab" -> "ba"`.
- For the substring `"ce"`,

  - Perform operation of type 2 on `"ce" -> "ec"`.
- For the substring `"ded"`,

  - Perform operation of type 1 on `"ded" -> "fed"`.
  - Perform operation of type 1 on `"fed" -> "fef"`.

**Example 3:**

**Input:** word1 = "abcdef", word2 = "fedabc"

**Output:** 2

**Explanation:**

Divide `word1` into `"abcdef"`. The operations are:

- For the substring `"abcdef"`,

  - Perform operation of type 3 on `"abcdef" -> "fedcba"`.
  - Perform operation of type 2 on `"fedcba" -> "fedabc"`.

**Constraints:**

- `1 <= word1.length == word2.length <= 100`
- `word1` and `word2` consist only of lowercase English letters.

## Hints

- Use dynamic programming
- Do DP on disjoint substrings of `word1`. For the DP, we try both the substring and its reversed version (just add one extra operation)
- First we swap pairs like (`word1[i]`, `word2[i]`) and (`word1[j]`, `word2[j]`) where `word1[i] == word2[j]` and `word2[i] == word1[j]`
- For the remaining characters, we use replace operations

## Similar Questions

- [编辑距离](https://leetcode.cn/problems/edit-distance/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, word1: str, word2: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(string word1, string word2) {
        
    }
};
```
