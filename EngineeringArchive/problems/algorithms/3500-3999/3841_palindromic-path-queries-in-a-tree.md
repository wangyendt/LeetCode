---
id: "3841"
slug: "palindromic-path-queries-in-a-tree"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","tree","depth-first-search","binary-indexed-tree","segment-tree","array","string","divide-and-conquer"]
ac_rate: 70.74801504387798
likes: 22
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/palindromic-path-queries-in-a-tree/"
leetcode_com_url: "https://leetcode.com/problems/palindromic-path-queries-in-a-tree/"
---

# 3841. 查询树上回文路径 / Palindromic Path Queries in a Tree

## 中文题目

给你一棵包含 `n` 个节点的无向树，节点编号从 0 到 `n - 1`。树由一个长度为 `n - 1` 的二维数组 `edges` 表示，其中 `edges[i] = [ui, vi]` 表示节点 `ui` 和 `vi` 之间存在一条无向边。

另给你一个长度为 `n` 且由小写英文字母组成的字符串 `s`，其中 `s[i]` 表示分配给节点 `i` 的字符。

还给你一个字符串数组 `queries`，其中每个 `queries[i]` 为以下形式之一：

- `"update ui c"`：将节点 `ui` 处的字符更改为 `c`。正式地，更新 `s[ui] = c`。
- `"query ui vi"`：判断从 `ui` 到 `vi` 的 **唯一** 路径（含两端点）上的字符所组成的字符串，是否可以 **重新排列** 成一个 **回文串**。

返回一个布尔数组 `answer`，如果第 `i` 个类型为 `"query ui vi"` 的查询可以重新排列成 **回文串** ，则 `answer[i]` 为 `true`，否则为 `false`。

**回文串** 是指正读和反读都相同的字符串。

**示例 1：**

**输入：** n = 3, edges = \[\[0,1\],\[1,2\]\], s = "aac", queries = \["query 0 2","update 1 b","query 0 2"\]

**输出：** \[true,false\]

**解释：**

- `"query 0 2"`：路径 `0 → 1 → 2` 得到的字符串是 `"aac"`，可以重新排列形成 `"aca"`，这是一个回文串。因此，`answer[0] = true`。
- `"update 1 b"`：将节点 1 更新为 `'b'`，现在 `s = "abc"`。
- `"query 0 2"`：路径上的字符为 `"abc"`，无法重新排列形成回文串。因此，`answer[1] = false`。

因此，`answer = [true, false]`。

**示例 2：**

**输入：** n = 4, edges = \[\[0,1\],\[0,2\],\[0,3\]\], s = "abca", queries = \["query 1 2","update 0 b","query 2 3","update 3 a","query 1 3"\]

**输出：** \[false,false,true\]

**解释：**

- `"query 1 2"`：路径 `1 → 0 → 2` 得到的字符串是 `"bac"`，无法重新排列形成回文串。因此，`answer[0] = false`。
- `"update 0 b"`：将节点 0 更新为 `'b'`，现在 `s = "bbca"`。
- `"query 2 3"`：路径 `2 → 0 → 3` 得到的字符串是 `"cba"`，无法重新排列形成回文串。因此，`answer[1] = false`。
- `"update 3 a"`：将节点 3 更新为 `'a'`，`s = "bbca"`。
- `"query 1 3"`：路径 `1 → 0 → 3` 得到的字符串是 `"bba"`，可以重新排列形成 `"bab"`，这是一个回文串。因此，`answer[2] = true`。

因此，`answer = [false, false, true]`。

**提示：**

- `1 <= n == s.length <= 5 * 104`
- `edges.length == n - 1`
- `edges[i] = [ui, vi]`
- `0 <= ui, vi <= n - 1`
- `s` 由小写英文字母组成。
- 输入生成的 `edges` 表示一棵有效的树。
- `1 <= queries.length <= 5 * 104`

  - `queries[i] = "update ui c"` 或
  - `queries[i] = "query ui vi"`
  - `0 <= ui, vi <= n - 1`
  - `c` 是一个小写英文字母。

## English Statement

You are given an undirected tree with `n` nodes labeled 0 to `n - 1`. This is represented by a 2D array `edges` of length `n - 1`, where `edges[i] = [ui, vi]` indicates an undirected edge between nodes `ui` and `vi`.

You are also given a string `s` of length `n` consisting of lowercase English letters, where `s[i]` represents the character assigned to node `i`.

You are also given a string array `queries`, where each `queries[i]` is either:

- `"update ui c"`: Change the character at node `ui` to `c`. Formally, update `s[ui] = c`.
- `"query ui vi"`: Determine whether the string formed by the characters on the **unique** path from `ui` to `vi` (inclusive) can be **rearranged** into a **palindrome**.

Return a boolean array `answer`, where `answer[j]` is `true` if the `jth` query of type `"query ui vi"​​​​​​​` can be rearranged into a **palindrome**, and `false` otherwise.

**Example 1:**

**Input:** n = 3, edges = \[\[0,1\],\[1,2\]\], s = "aac", queries = \["query 0 2","update 1 b","query 0 2"\]

**Output:** \[true,false\]

**Explanation:**

- `"query 0 2"`: Path `0 → 1 → 2` gives `"aac"`, which can be rearranged to form `"aca"`, a palindrome. Thus, `answer[0] = true`.
- `"update 1 b"`: Update node 1 to `'b'`, now `s = "abc"`.
- `"query 0 2"`: Path characters are `"abc"`, which cannot be rearranged to form a palindrome. Thus, `answer[1] = false`.

Thus, `answer = [true, false]`.

**Example 2:**

**Input:** n = 4, edges = \[\[0,1\],\[0,2\],\[0,3\]\], s = "abca", queries = \["query 1 2","update 0 b","query 2 3","update 3 a","query 1 3"\]

**Output:** \[false,false,true\]

**Explanation:**

- `"query 1 2"`: Path `1 → 0 → 2` gives `"bac"`, which cannot be rearranged to form a palindrome. Thus, `answer[0] = false`.
- `"update 0 b"`: Update node 0 to `'b'`, now `s = "bbca"`.
- `"query 2 3"`: Path `2 → 0 → 3` gives `"cba"`, which cannot be rearranged to form a palindrome. Thus, `answer[1] = false`.
- `"update 3 a"`: Update node 3 to `'a'`, `s = "bbca"`.
- `"query 1 3"`: Path `1 → 0 → 3` gives `"bba"`, which can be rearranged to form `"bab"`, a palindrome. Thus, `answer[2] = true`.

Thus, `answer = [false, false, true]`.

**Constraints:**

- `1 <= n == s.length <= 5 * 104`
- `edges.length == n - 1`
- `edges[i] = [ui, vi]`
- `0 <= ui, vi <= n - 1`
- `s` consists of lowercase English letters.
- The input is generated such that `edges` represents a valid tree.
- `1 <= queries.length <= 5 * 104`​​​​​​​

  - `queries[i] = "update ui c"` or
  - `queries[i] = "query ui vi"`
  - `0 <= ui, vi <= n - 1`
  - `c` is a lowercase English letter.

## Hints

- Use heavy light decomposition to break each path query into `O(log n)` segments.
- Represent characters as a 26-bit mask and maintain segment data with XOR. A path can form a palindrome if the resulting mask has at most one bit set.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def palindromePath(self, n: int, edges: list[list[int]], s: str, queries: list[str]) -> list[bool]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<bool> palindromePath(int n, vector<vector<int>>& edges, string s, vector<string>& queries) {
        
    }
};
```
