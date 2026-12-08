---
id: "3327"
slug: "check-if-dfs-strings-are-palindromes"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","depth-first-search","array","hash-table","string","hash-function"]
ac_rate: 30.532454908737446
likes: 20
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/check-if-dfs-strings-are-palindromes/"
leetcode_com_url: "https://leetcode.com/problems/check-if-dfs-strings-are-palindromes/"
---

# 3327. 判断 DFS 字符串是否是回文串 / Check if DFS Strings Are Palindromes

## 中文题目

给你一棵 `n` 个节点的树，树的根节点为 0 ，`n` 个节点的编号为 `0` 到 `n - 1` 。这棵树用一个长度为 `n` 的数组 `parent` 表示，其中 `parent[i]` 是节点 `i` 的父节点。由于节点 0 是根节点，所以 `parent[0] == -1` 。

给你一个长度为 `n` 的字符串 `s` ，其中 `s[i]` 是节点 `i` 对应的字符。

一开始你有一个空字符串 `dfsStr` ，定义一个递归函数 `dfs(int x)` ，它的输入是节点 `x` ，并依次执行以下操作：

- 按照 **节点编号升序** 遍历 `x` 的所有孩子节点 `y` ，并调用 `dfs(y)` 。
- 将 字符 `s[x]` 添加到字符串 `dfsStr` 的末尾。

**注意，**所有递归函数 `dfs` 都共享全局变量 `dfsStr` 。

你需要求出一个长度为 `n` 的布尔数组 `answer` ，对于 `0` 到 `n - 1` 的每一个下标 `i` ，你需要执行以下操作：

- 清空字符串 `dfsStr` 并调用 `dfs(i)` 。
- 如果结果字符串 `dfsStr` 是一个 回文串 ，`answer[i]` 为 `true` ，否则 `answer[i]` 为 `false` 。

请你返回数组 `answer` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2024/09/01/tree1drawio.png)

**输入：**parent = \[-1,0,0,1,1,2\], s = "aababa"

**输出：**\[true,true,false,true,true,true\]

**解释：**

- 调用 `dfs(0)` ，得到字符串 `dfsStr = "abaaba"` ，是一个回文串。
- 调用 `dfs(1)` ，得到字符串`dfsStr = "aba"` ，是一个回文串。
- 调用 `dfs(2)` ，得到字符串`dfsStr = "ab"` ，**不** 是回文串。
- 调用 `dfs(3)` ，得到字符串`dfsStr = "a"` ，是一个回文串。
- 调用 `dfs(4)` ，得到字符串 `dfsStr = "b"` ，是一个回文串。
- 调用 `dfs(5)` ，得到字符串 `dfsStr = "a"` ，是一个回文串。

**示例 2：**

![](https://assets.leetcode.com/uploads/2024/09/01/tree2drawio-1.png)

**输入：**parent = \[-1,0,0,0,0\], s = "aabcb"

**输出：**\[true,true,true,true,true\]

**解释：**

每一次调用 `dfs(x)` 都得到一个回文串。

**提示：**

- `n == parent.length == s.length`
- `1 <= n <= 105`
- 对于所有 `i >= 1` ，都有 `0 <= parent[i] <= n - 1` 。
- `parent[0] == -1`
- `parent` 表示一棵合法的树。
- `s` 只包含小写英文字母。

## English Statement

You are given a tree rooted at node 0, consisting of `n` nodes numbered from `0` to `n - 1`. The tree is represented by an array `parent` of size `n`, where `parent[i]` is the parent of node `i`. Since node 0 is the root, `parent[0] == -1`.

You are also given a string `s` of length `n`, where `s[i]` is the character assigned to node `i`.

Consider an empty string `dfsStr`, and define a recursive function `dfs(int x)` that takes a node `x` as a parameter and performs the following steps in order:

- Iterate over each child `y` of `x` **in increasing order of their numbers**, and call `dfs(y)`.
- Add the character `s[x]` to the end of the string `dfsStr`.

**Note** that `dfsStr` is shared across all recursive calls of `dfs`.

You need to find a boolean array `answer` of size `n`, where for each index `i` from `0` to `n - 1`, you do the following:

- Empty the string `dfsStr` and call `dfs(i)`.
- If the resulting string `dfsStr` is a palindrome, then set `answer[i]` to `true`. Otherwise, set `answer[i]` to `false`.

Return the array `answer`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2024/09/01/tree1drawio.png)

**Input:** parent = \[-1,0,0,1,1,2\], s = "aababa"

**Output:** \[true,true,false,true,true,true\]

**Explanation:**

- Calling `dfs(0)` results in the string `dfsStr = "abaaba"`, which is a palindrome.
- Calling `dfs(1)` results in the string `dfsStr = "aba"`, which is a palindrome.
- Calling `dfs(2)` results in the string `dfsStr = "ab"`, which is **not** a palindrome.
- Calling `dfs(3)` results in the string `dfsStr = "a"`, which is a palindrome.
- Calling `dfs(4)` results in the string `dfsStr = "b"`, which is a palindrome.
- Calling `dfs(5)` results in the string `dfsStr = "a"`, which is a palindrome.

**Example 2:**

![](https://assets.leetcode.com/uploads/2024/09/01/tree2drawio-1.png)

**Input:** parent = \[-1,0,0,0,0\], s = "aabcb"

**Output:** \[true,true,true,true,true\]

**Explanation:**

Every call on `dfs(x)` results in a palindrome string.

**Constraints:**

- `n == parent.length == s.length`
- `1 <= n <= 105`
- `0 <= parent[i] <= n - 1` for all `i >= 1`.
- `parent[0] == -1`
- `parent` represents a valid tree.
- `s` consists only of lowercase English letters.

## Hints

- Perform the dfs described from the root of tree, and store the order in which nodes are visited into an array.
- For any node in the tree, the nodes in its subtree will form a contiguous subarray within the DFS traversal array.
- Use Manacher’s algorithm to compute the answer for each node in constant time.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findAnswer(self, parent: List[int], s: str) -> List[bool]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<bool> findAnswer(vector<int>& parent, string s) {
        
    }
};
```
