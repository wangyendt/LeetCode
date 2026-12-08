---
id: "2791"
slug: "count-paths-that-can-form-a-palindrome-in-a-tree"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","tree","depth-first-search","hash-table"]
ac_rate: 55.346717926811905
likes: 54
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-paths-that-can-form-a-palindrome-in-a-tree/"
leetcode_com_url: "https://leetcode.com/problems/count-paths-that-can-form-a-palindrome-in-a-tree/"
---

# 2791. 树中可以形成回文的路径数 / Count Paths That Can Form a Palindrome in a Tree

## 中文题目

给你一棵 **树**（即，一个连通、无向且无环的图），**根** 节点为 `0` ，由编号从 `0` 到 `n - 1` 的 `n` 个节点组成。这棵树用一个长度为 `n` 、下标从 **0** 开始的数组 `parent` 表示，其中 `parent[i]` 为节点 `i` 的父节点，由于节点 `0` 为根节点，所以 `parent[0] == -1` 。

另给你一个长度为 `n` 的字符串 `s` ，其中 `s[i]` 是分配给 `i` 和 `parent[i]` 之间的边的字符。`s[0]` 可以忽略。

找出满足 `u < v` ，且从 `u` 到 `v` 的路径上分配的字符可以 **重新排列** 形成 **回文** 的所有节点对 `(u, v)` ，并返回节点对的数目。

如果一个字符串正着读和反着读都相同，那么这个字符串就是一个 **回文** 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2023/07/15/treedrawio-8drawio.png)

```
输入：parent = [-1,0,0,1,1,2], s = "acaabc"
输出：8
解释：符合题目要求的节点对分别是：
- (0,1)、(0,2)、(1,3)、(1,4) 和 (2,5) ，路径上只有一个字符，满足回文定义。
- (2,3)，路径上字符形成的字符串是 "aca" ，满足回文定义。
- (1,5)，路径上字符形成的字符串是 "cac" ，满足回文定义。
- (3,5)，路径上字符形成的字符串是 "acac" ，可以重排形成回文 "acca" 。
```

**示例 2：**

```
输入：parent = [-1,0,0,0,0], s = "aaaaa"
输出：10
解释：任何满足 u < v 的节点对 (u,v) 都符合题目要求。
```

**提示：**

- `n == parent.length == s.length`
- `1 <= n <= 105`
- 对于所有 `i >= 1` ，`0 <= parent[i] <= n - 1` 均成立
- `parent[0] == -1`
- `parent` 表示一棵有效的树
- `s` 仅由小写英文字母组成

## English Statement

You are given a **tree** (i.e. a connected, undirected graph that has no cycles) **rooted** at node `0` consisting of `n` nodes numbered from `0` to `n - 1`. The tree is represented by a **0-indexed** array `parent` of size `n`, where `parent[i]` is the parent of node `i`. Since node `0` is the root, `parent[0] == -1`.

You are also given a string `s` of length `n`, where `s[i]` is the character assigned to the edge between `i` and `parent[i]`. `s[0]` can be ignored.

Return *the number of pairs of nodes* `(u, v)` *such that* `u < v` *and the characters assigned to edges on the path from* `u` *to* `v` *can be **rearranged** to form a **palindrome***.

A string is a **palindrome** when it reads the same backwards as forwards.

**Example 1:**

![](https://assets.leetcode.com/uploads/2023/07/15/treedrawio-8drawio.png)

```
Input: parent = [-1,0,0,1,1,2], s = "acaabc"
Output: 8
Explanation: The valid pairs are:
- All the pairs (0,1), (0,2), (1,3), (1,4) and (2,5) result in one character which is always a palindrome.
- The pair (2,3) result in the string "aca" which is a palindrome.
- The pair (1,5) result in the string "cac" which is a palindrome.
- The pair (3,5) result in the string "acac" which can be rearranged into the palindrome "acca".
```

**Example 2:**

```
Input: parent = [-1,0,0,0,0], s = "aaaaa"
Output: 10
Explanation: Any pair of nodes (u,v) where u < v is valid.
```

**Constraints:**

- `n == parent.length == s.length`
- `1 <= n <= 105`
- `0 <= parent[i] <= n - 1` for all `i >= 1`
- `parent[0] == -1`
- `parent` represents a valid tree.
- `s` consists of only lowercase English letters.

## Hints

- A string is a palindrome if the number of characters with an odd frequency is either 0 or 1.
- Let mask\[v\] be a mask of 26 bits that represent the parity of each character in the alphabet on the path from node 0 to v. How can you use this array to solve the problem?

## Similar Questions

- [统计树中的合法路径数目](https://leetcode.cn/problems/count-valid-paths-in-a-tree/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countPalindromePaths(self, parent: List[int], s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countPalindromePaths(vector<int>& parent, string s) {
        
    }
};
```
