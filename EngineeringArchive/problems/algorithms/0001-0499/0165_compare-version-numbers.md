---
id: "165"
slug: "compare-version-numbers"
difficulty: "Medium"
category: "Algorithms"
tags: ["two-pointers","string"]
ac_rate: 56.01187947124706
likes: 508
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/compare-version-numbers/"
leetcode_com_url: "https://leetcode.com/problems/compare-version-numbers/"
---

# 165. 比较版本号 / Compare Version Numbers

## 中文题目

给你两个 **版本号字符串** `version1` 和 `version2` ，请你比较它们。版本号由被点 `'.'` 分开的修订号组成。**修订号的值** 是它 **转换为整数** 并忽略前导零。

比较版本号时，请按 **从左到右的顺序** 依次比较它们的修订号。如果其中一个版本字符串的修订号较少，则将缺失的修订号视为 `0`。

返回规则如下：

- 如果 `version1 < version2` 返回 `-1`，
- 如果 `version1 > version2` 返回 `1`，
- 除此之外返回 `0`。

**示例 1：**

**输入：**version1 = "1.2", version2 = "1.10"

**输出：**-1

**解释：**

version1 的第二个修订号为 "2"，version2 的第二个修订号为 "10"：2 < 10，所以 version1 < version2。

**示例 2：**

**输入：**version1 = "1.01", version2 = "1.001"

**输出：**0

**解释：**

忽略前导零，"01" 和 "001" 都代表相同的整数 "1"。

**示例 3：**

**输入：**version1 = "1.0", version2 = "1.0.0.0"

**输出：**0

**解释：**

version1 有更少的修订号，每个缺失的修订号按 "0" 处理。

**提示：**

- `1 <= version1.length, version2.length <= 500`
- `version1` 和 `version2` 仅包含数字和 `'.'`
- `version1` 和 `version2` 都是 **有效版本号**
- `version1` 和 `version2` 的所有修订号都可以存储在 **32 位整数** 中

## English Statement

Given two **version strings**, `version1` and `version2`, compare them. A version string consists of **revisions** separated by dots `'.'`. The **value of the revision** is its **integer conversion** ignoring leading zeros.

To compare version strings, compare their revision values in **left-to-right order**. If one of the version strings has fewer revisions, treat the missing revision values as `0`.

Return the following:

- If `version1 < version2`, return -1.
- If `version1 > version2`, return 1.
- Otherwise, return 0.

**Example 1:**

**Input:** version1 = "1.2", version2 = "1.10"

**Output:** -1

**Explanation:**

version1's second revision is "2" and version2's second revision is "10": 2 < 10, so version1 < version2.

**Example 2:**

**Input:** version1 = "1.01", version2 = "1.001"

**Output:** 0

**Explanation:**

Ignoring leading zeroes, both "01" and "001" represent the same integer "1".

**Example 3:**

**Input:** version1 = "1.0", version2 = "1.0.0.0"

**Output:** 0

**Explanation:**

version1 has less revisions, which means every missing revision are treated as "0".

**Constraints:**

- `1 <= version1.length, version2.length <= 500`
- `version1` and `version2` only contain digits and `'.'`.
- `version1` and `version2` **are valid version numbers**.
- All the given revisions in `version1` and `version2` can be stored in a **32-bit integer**.

## Hints

- You can use two pointers for each version string to traverse them together while comparing the corresponding segments.
- Utilize the substring method to extract each version segment delimited by '.'. Ensure you're extracting the segments correctly by adjusting the start and end indices accordingly.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int compareVersion(string version1, string version2) {
        
    }
};
```
