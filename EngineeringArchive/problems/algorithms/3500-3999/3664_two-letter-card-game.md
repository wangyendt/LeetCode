---
id: "3664"
slug: "two-letter-card-game"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","string","counting","enumeration"]
ac_rate: 23.034965034965033
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/two-letter-card-game/"
leetcode_com_url: "https://leetcode.com/problems/two-letter-card-game/"
---

# 3664. 两个字母卡牌游戏 / Two-Letter Card Game

## 中文题目

给你一副由字符串数组 `cards` 表示的牌，每张牌上都显示两个小写字母。

同时给你一个字母 `x`。你按照以下规则进行游戏：

- 从 0 分开始。
- 在每一轮中，你必须从牌堆中找到两张 **兼容的** 牌，这两张牌对应的字符串都包含字母 `x`。
- 移除这对牌并获得 **1 分**。
- 当你再也找不到兼容的牌对时，游戏结束。

返回在最优策略下你能获得的 **最大** 分数。

如果两张牌的字符串在 **恰好** 1 个位置上不同，则它们是**兼容的**。

**示例 1:**

**输入：** cards = \["aa","ab","ba","ac"\], x = "a"

**输出：** 2

**解释：**

- 第一轮，选择并移除 `"ab"` 和 `"ac"`，它们是兼容的，因为仅在下标 1 处不同。
- 第二轮，选择并移除 `"aa"` 和 `"ba"`，它们是兼容的，因为仅在下标 0 处不同。

因为没有更多兼容的牌对，总分为 2。

**示例 2:**

**输入：** cards = \["aa","ab","ba"\], x = "a"

**输出：** 1

**解释：**

- 第一轮，选择并移除 `"aa"` 和 `"ba"`。

因为没有更多兼容的牌对，总分为 1。

**示例 3:**

**输入：** cards = \["aa","ab","ba","ac"\], x = "b"

**输出：** 0

**解释：**

唯一包含字符 `'b'` 的牌是 `"ab"` 和 `"ba"`。然而，它们在两个下标上都不同，所以它们不兼容。因此，输出为 0。

**提示:**

- `2 <= cards.length <= 105`
- `cards[i].length == 2`
- 每个 `cards[i]` 仅由 `'a'` 到 `'j'` 之间的小写英文字母组成。
- `x` 是一个 `'a'` 到 `'j'` 之间的小写英文字母。

## English Statement

You are given a deck of cards represented by a string array `cards`, and each card displays two lowercase letters.

You are also given a letter `x`. You play a game with the following rules:

- Start with 0 points.
- On each turn, you must find two **compatible** cards from the deck that both contain the letter `x` in any position.
- Remove the pair of cards and earn **1 point**.
- The game ends when you can no longer find a pair of compatible cards.

Return the **maximum** number of points you can gain with optimal play.

Two cards are **compatible** if the strings differ in **exactly** 1 position.

**Example 1:**

**Input:** cards = \["aa","ab","ba","ac"\], x = "a"

**Output:** 2

**Explanation:**

- On the first turn, select and remove cards `"ab"` and `"ac"`, which are compatible because they differ at only index 1.
- On the second turn, select and remove cards `"aa"` and `"ba"`, which are compatible because they differ at only index 0.

Because there are no more compatible pairs, the total score is 2.

**Example 2:**

**Input:** cards = \["aa","ab","ba"\], x = "a"

**Output:** 1

**Explanation:**

- On the first turn, select and remove cards `"aa"` and `"ba"`.

Because there are no more compatible pairs, the total score is 1.

**Example 3:**

**Input:** cards = \["aa","ab","ba","ac"\], x = "b"

**Output:** 0

**Explanation:**

The only cards that contain the character `'b'` are `"ab"` and `"ba"`. However, they differ in both indices, so they are not compatible. Thus, the output is 0.

**Constraints:**

- `2 <= cards.length <= 105`
- `cards[i].length == 2`
- Each `cards[i]` is composed of only lowercase English letters between `'a'` and `'j'`.
- `x` is a lowercase English letter between `'a'` and `'j'`.

## Hints

- Compute `both`, `cnt1`\[c\], `cnt2`\[c\] as the counts of cards with `x` in both positions, only the first position (other letter `c`), and only the second position.
- Let `solve(cnt, have)` be the maximum pairs you can form from one‐sided counts `cnt` plus `have` two‐sided cards by sorting `cnt`, computing the total, and applying the same logic as in the solution.
- Return the maximum over `i = 0..both` of `solve(cnt1, i) + solve(cnt2, both - i)`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def score(self, cards: List[str], x: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int score(vector<string>& cards, char x) {
        
    }
};
```
