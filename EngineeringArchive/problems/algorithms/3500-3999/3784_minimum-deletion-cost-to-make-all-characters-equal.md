---
id: "3784"
slug: "minimum-deletion-cost-to-make-all-characters-equal"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","string","enumeration"]
ac_rate: 65.95875025525832
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-deletion-cost-to-make-all-characters-equal/"
leetcode_com_url: "https://leetcode.com/problems/minimum-deletion-cost-to-make-all-characters-equal/"
---

# 3784. 使所有字符相等的最小删除代价 / Minimum Deletion Cost to Make All Characters Equal

## 中文题目

给你一个长度为 `n` 的字符串 `s` 和一个整数数组 `cost`，其中 `cost[i]` 表示 **删除** 字符串 `s` 中第 `i` 个字符的代价。

你可以从字符串 `s` 中删除任意数量的字符（也可以不删除），使得最终的字符串 **非空** 且由 **相同** 字符组成。

返回实现上述目标所需的 **最小** 总删除代价。

**示例 1：**

**输入：** s = "aabaac", cost = \[1,2,3,4,1,10\]

**输出：** 11

**解释：**

删除索引为 0、1、2、3 和 4 的字符后，字符串变为 `"c"`，它由相同的字符组成，总删除代价为：`cost[0] + cost[1] + cost[2] + cost[3] + cost[4] = 1 + 2 + 3 + 4 + 1 = 11`。

**示例 2：**

**输入：** s = "abc", cost = \[10,5,8\]

**输出：** 13

**解释：**

删除索引为 1 和 2 的字符后，字符串变为 `"a"`，它由相同的字符组成，总删除代价为：`cost[1] + cost[2] = 5 + 8 = 13`。

**示例 3：**

**输入：** s = "zzzzz", cost = \[67,67,67,67,67\]

**输出：** 0

**解释：**

字符串 `s` 中的所有字符都相同，因此不需要删除字符，删除代价为 0。

**提示：**

- `n == s.length == cost.length`
- `1 <= n <= 105`
- `1 <= cost[i] <= 109`
- `s` 仅由小写英文字母组成。

## English Statement

You are given a string `s` of length `n` and an integer array `cost` of the same length, where `cost[i]` is the cost to **delete** the `ith` character of `s`.

You may delete any number of characters from `s` (possibly none), such that the resulting string is **non-empty** and consists of **equal** characters.

Return an integer denoting the **minimum** total deletion cost required.

**Example 1:**

**Input:** s = "aabaac", cost = \[1,2,3,4,1,10\]

**Output:** 11

**Explanation:**

Deleting the characters at indices 0, 1, 2, 3, 4 results in the string `"c"`, which consists of equal characters, and the total cost is `cost[0] + cost[1] + cost[2] + cost[3] + cost[4] = 1 + 2 + 3 + 4 + 1 = 11`.

**Example 2:**

**Input:** s = "abc", cost = \[10,5,8\]

**Output:** 13

**Explanation:**

Deleting the characters at indices 1 and 2 results in the string `"a"`, which consists of equal characters, and the total cost is `cost[1] + cost[2] = 5 + 8 = 13`.

**Example 3:**

**Input:** s = "zzzzz", cost = \[67,67,67,67,67\]

**Output:** 0

**Explanation:**

All characters in `s` are equal, so the deletion cost is 0.

**Constraints:**

- `n == s.length == cost.length`
- `1 <= n <= 105`
- `1 <= cost[i] <= 109`
- `s` consists of lowercase English letters.

## Hints

- Keep the character whose total deletion cost is maximum

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCost(self, s: str, cost: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minCost(string s, vector<int>& cost) {
        
    }
};
```
