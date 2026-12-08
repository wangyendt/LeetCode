---
id: "2399"
slug: "check-distances-between-same-letters"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","string"]
ac_rate: 74.83245695432518
likes: 74
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-distances-between-same-letters/"
leetcode_com_url: "https://leetcode.com/problems/check-distances-between-same-letters/"
---

# 2399. 检查相同字母间的距离 / Check Distances Between Same Letters

## 中文题目

给你一个下标从 **0** 开始的字符串 `s` ，该字符串仅由小写英文字母组成，`s` 中的每个字母都 **恰好** 出现 **两次** 。另给你一个下标从 **0** 开始、长度为 `26` 的的整数数组 `distance` 。

字母表中的每个字母按从 `0` 到 `25` 依次编号（即，`'a' -> 0`, `'b' -> 1`, `'c' -> 2`, ... , `'z' -> 25`）。

在一个 **匀整** 字符串中，第 `i` 个字母的两次出现之间的字母数量是 `distance[i]` 。如果第 `i` 个字母没有在 `s` 中出现，那么 `distance[i]` 可以 **忽略** 。

如果 `s` 是一个 **匀整** 字符串，返回 `true` ；否则，返回 `false` 。

**示例 1：**

```
输入：s = "abaccb", distance = [1,3,0,5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
输出：true
解释：
- 'a' 在下标 0 和下标 2 处出现，所以满足 distance[0] = 1 。
- 'b' 在下标 1 和下标 5 处出现，所以满足 distance[1] = 3 。
- 'c' 在下标 3 和下标 4 处出现，所以满足 distance[2] = 0 。
注意 distance[3] = 5 ，但是由于 'd' 没有在 s 中出现，可以忽略。
因为 s 是一个匀整字符串，返回 true 。
```

**示例 2：**

```
输入：s = "aa", distance = [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
输出：false
解释：
- 'a' 在下标 0 和 1 处出现，所以两次出现之间的字母数量为 0 。
但是 distance[0] = 1 ，s 不是一个匀整字符串。
```

**提示：**

- `2 <= s.length <= 52`
- `s` 仅由小写英文字母组成
- `s` 中的每个字母恰好出现两次
- `distance.length == 26`
- `0 <= distance[i] <= 50`

## English Statement

You are given a **0-indexed** string `s` consisting of only lowercase English letters, where each letter in `s` appears **exactly** **twice**. You are also given a **0-indexed** integer array `distance` of length `26`.

Each letter in the alphabet is numbered from `0` to `25` (i.e. `'a' -> 0`, `'b' -> 1`, `'c' -> 2`, ... , `'z' -> 25`).

In a **well-spaced** string, the number of letters between the two occurrences of the `ith` letter is `distance[i]`. If the `ith` letter does not appear in `s`, then `distance[i]` can be **ignored**.

Return `true` *if* `s` *is a **well-spaced** string, otherwise return* `false`.

**Example 1:**

```
Input: s = "abaccb", distance = [1,3,0,5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
Output: true
Explanation:
- 'a' appears at indices 0 and 2 so it satisfies distance[0] = 1.
- 'b' appears at indices 1 and 5 so it satisfies distance[1] = 3.
- 'c' appears at indices 3 and 4 so it satisfies distance[2] = 0.
Note that distance[3] = 5, but since 'd' does not appear in s, it can be ignored.
Return true because s is a well-spaced string.
```

**Example 2:**

```
Input: s = "aa", distance = [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
Output: false
Explanation:
- 'a' appears at indices 0 and 1 so there are zero letters between them.
Because distance[0] = 1, s is not a well-spaced string.
```

**Constraints:**

- `2 <= s.length <= 52`
- `s` consists only of lowercase English letters.
- Each letter appears in `s` exactly twice.
- `distance.length == 26`
- `0 <= distance[i] <= 50`

## Hints

- Create an integer array of size 26 to keep track of the first occurrence of each letter.
- The number of letters between indices i and j is j - i - 1.

## Similar Questions

- [两数之和](https://leetcode.cn/problems/two-sum/) (Easy)
- [字符的最短距离](https://leetcode.cn/problems/shortest-distance-to-a-character/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def checkDistances(self, s: str, distance: List[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkDistances(string s, vector<int>& distance) {
        
    }
};
```
