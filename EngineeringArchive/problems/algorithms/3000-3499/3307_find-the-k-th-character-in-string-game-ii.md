---
id: "3307"
slug: "find-the-k-th-character-in-string-game-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","recursion","math"]
ac_rate: 53.31769843516235
likes: 37
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-k-th-character-in-string-game-ii/"
leetcode_com_url: "https://leetcode.com/problems/find-the-k-th-character-in-string-game-ii/"
---

# 3307. 找出第 K 个字符 II / Find the K-th Character in String Game II

## 中文题目

Alice 和 Bob 正在玩一个游戏。最初，Alice 有一个字符串 `word = "a"`。

给定一个**正整数** `k` 和一个整数数组 `operations`，其中 `operations[i]` 表示第 `i` 次操作的**类型**。

现在 Bob 将要求 Alice 按顺序执行 **所有** 操作：

- 如果 `operations[i] == 0`，将 `word` 的一份 **副本追加** 到它自身。
- 如果 `operations[i] == 1`，将 `word` 中的每个字符 **更改** 为英文字母表中的 **下一个** 字符来生成一个新字符串，并将其 **追加** 到原始的 `word`。例如，对 `"c"` 进行操作生成 `"cd"`，对 `"zb"` 进行操作生成 `"zbac"`。

在执行所有操作后，返回 `word` 中第 `k` 个字符的值。

**注意**，在第二种类型的操作中，字符 `'z'` 可以变成 `'a'`。

**示例 1:**

**输入：**k = 5, operations = \[0,0,0\]

**输出：**"a"

**解释：**

最初，`word == "a"`。Alice 按以下方式执行三次操作：

- 将 `"a"` 附加到 `"a"`，`word` 变为 `"aa"`。
- 将 `"aa"` 附加到 `"aa"`，`word` 变为 `"aaaa"`。
- 将 `"aaaa"` 附加到 `"aaaa"`，`word` 变为 `"aaaaaaaa"`。

**示例 2:**

**输入：**k = 10, operations = \[0,1,0,1\]

**输出：**"b"

**解释：**

最初，`word == "a"`。Alice 按以下方式执行四次操作：

- 将 `"a"` 附加到 `"a"`，`word` 变为 `"aa"`。
- 将 `"bb"` 附加到 `"aa"`，`word` 变为 `"aabb"`。
- 将 `"aabb"` 附加到 `"aabb"`，`word` 变为 `"aabbaabb"`。
- 将 `"bbccbbcc"` 附加到 `"aabbaabb"`，`word` 变为 `"aabbaabbbbccbbcc"`。

**提示：**

- `1 <= k <= 1014`
- `1 <= operations.length <= 100`
- `operations[i]` 可以是 0 或 1。
- 输入保证在执行所有操作后，`word` 至少有 `k` 个字符。

## English Statement

Alice and Bob are playing a game. Initially, Alice has a string `word = "a"`.

You are given a **positive** integer `k`. You are also given an integer array `operations`, where `operations[i]` represents the **type** of the `ith` operation.

Now Bob will ask Alice to perform **all** operations in sequence:

- If `operations[i] == 0`, **append** a copy of `word` to itself.
- If `operations[i] == 1`, generate a new string by **changing** each character in `word` to its **next** character in the English alphabet, and **append** it to the *original* `word`. For example, performing the operation on `"c"` generates `"cd"` and performing the operation on `"zb"` generates `"zbac"`.

Return the value of the `kth` character in `word` after performing all the operations.

**Note** that the character `'z'` can be changed to `'a'` in the second type of operation.

**Example 1:**

**Input:** k = 5, operations = \[0,0,0\]

**Output:** "a"

**Explanation:**

Initially, `word == "a"`. Alice performs the three operations as follows:

- Appends `"a"` to `"a"`, `word` becomes `"aa"`.
- Appends `"aa"` to `"aa"`, `word` becomes `"aaaa"`.
- Appends `"aaaa"` to `"aaaa"`, `word` becomes `"aaaaaaaa"`.

**Example 2:**

**Input:** k = 10, operations = \[0,1,0,1\]

**Output:** "b"

**Explanation:**

Initially, `word == "a"`. Alice performs the four operations as follows:

- Appends `"a"` to `"a"`, `word` becomes `"aa"`.
- Appends `"bb"` to `"aa"`, `word` becomes `"aabb"`.
- Appends `"aabb"` to `"aabb"`, `word` becomes `"aabbaabb"`.
- Appends `"bbccbbcc"` to `"aabbaabb"`, `word` becomes `"aabbaabbbbccbbcc"`.

**Constraints:**

- `1 <= k <= 1014`
- `1 <= operations.length <= 100`
- `operations[i]` is either 0 or 1.
- The input is generated such that `word` has **at least** `k` characters after all operations.

## Hints

- Try to replay the operations `kth` character was part of.
- The `kth` character is only affected if it is present in the first half of the string.

## Similar Questions

- [字母移位](https://leetcode.cn/problems/shifting-letters/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def kthCharacter(self, k: int, operations: List[int]) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    char kthCharacter(long long k, vector<int>& operations) {
        
    }
};
```
