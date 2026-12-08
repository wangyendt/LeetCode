---
id: "3304"
slug: "find-the-k-th-character-in-string-game-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation","recursion","math","simulation"]
ac_rate: 77.33951787648971
likes: 31
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-k-th-character-in-string-game-i/"
leetcode_com_url: "https://leetcode.com/problems/find-the-k-th-character-in-string-game-i/"
---

# 3304. 找出第 K 个字符 I / Find the K-th Character in String Game I

## 中文题目

Alice 和 Bob 正在玩一个游戏。最初，Alice 有一个字符串 `word = "a"`。

给定一个**正整数** `k`。

现在 Bob 会要求 Alice 执行以下操作 **无限次** :

- 将 `word` 中的每个字符 **更改** 为英文字母表中的 **下一个** 字符来生成一个新字符串，并将其 **追加** 到原始的 `word`。

例如，对 `"c"` 进行操作生成 `"cd"`，对 `"zb"` 进行操作生成 `"zbac"`。

在执行足够多的操作后， `word` 中 **至少** 存在 `k` 个字符，此时返回 `word` 中第 `k` 个字符的值。

**示例 1:**

**输入：**k = 5

**输出：**"b"

**解释：**

最初，`word = "a"`。需要进行三次操作:

- 生成的字符串是 `"b"`，`word` 变为 `"ab"`。
- 生成的字符串是 `"bc"`，`word` 变为 `"abbc"`。
- 生成的字符串是 `"bccd"`，`word` 变为 `"abbcbccd"`。

**示例 2:**

**输入：**k = 10

**输出：**"c"

**提示：**

- `1 <= k <= 500`

## English Statement

Alice and Bob are playing a game. Initially, Alice has a string `word = "a"`.

You are given a **positive** integer `k`.

Now Bob will ask Alice to perform the following operation **forever**:

- Generate a new string by **changing** each character in `word` to its **next** character in the English alphabet, and **append** it to the *original* `word`.

For example, performing the operation on `"c"` generates `"cd"` and performing the operation on `"zb"` generates `"zbac"`.

Return the value of the `kth` character in `word`, after enough operations have been done for `word` to have **at least** `k` characters.

**Example 1:**

**Input:** k = 5

**Output:** "b"

**Explanation:**

Initially, `word = "a"`. We need to do the operation three times:

- Generated string is `"b"`, `word` becomes `"ab"`.
- Generated string is `"bc"`, `word` becomes `"abbc"`.
- Generated string is `"bccd"`, `word` becomes `"abbcbccd"`.

**Example 2:**

**Input:** k = 10

**Output:** "c"

**Constraints:**

- `1 <= k <= 500`

## Hints

- The constraints are small. Construct the string by simulating the operations.

## Similar Questions

- [字母移位](https://leetcode.cn/problems/shifting-letters/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def kthCharacter(self, k: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    char kthCharacter(int k) {
        
    }
};
```
