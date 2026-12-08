---
id: "3227"
slug: "vowels-game-in-a-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["brainteaser","math","string","game-theory"]
ac_rate: 70.25868440502587
likes: 18
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/vowels-game-in-a-string/"
leetcode_com_url: "https://leetcode.com/problems/vowels-game-in-a-string/"
---

# 3227. 字符串元音游戏 / Vowels Game in a String

## 中文题目

小红和小明在玩一个字符串元音游戏。

给你一个字符串 `s`，小红和小明将轮流参与游戏，小红 **先** 开始：

- 在小红的回合，她必须移除 `s` 中包含 **奇数** 个元音的任意 **非空** 子字符串。
- 在小明的回合，他必须移除 `s` 中包含 **偶数** 个元音的任意 **非空** 子字符串。

第一个无法在其回合内进行移除操作的玩家输掉游戏。假设小红和小明都采取 **最优策略** 。

如果小红赢得游戏，返回 `true`，否则返回 `false`。

英文元音字母包括：`a`, `e`, `i`, `o`, 和 `u`。

**示例 1：**

**输入：** s = "leetcoder"

**输出：** true

**解释：**  
 小红可以执行如下移除操作来赢得游戏：

- 小红先手，她可以移除加下划线的子字符串 `s = "leetcoder"`，其中包含 3 个元音。结果字符串为 `s = "der"`。
- 小明接着，他可以移除加下划线的子字符串 `s = "der"`，其中包含 0 个元音。结果字符串为 `s = "er"`。
- 小红再次操作，她可以移除整个字符串 `s = "er"`，其中包含 1 个元音。
- 又轮到小明，由于字符串为空，无法执行移除操作，因此小红赢得游戏。

**示例 2：**

**输入：** s = "bbcd"

**输出：** false

**解释：**  
 小红在她的第一回合无法执行移除操作，因此小红输掉了游戏。

**提示：**

- `1 <= s.length <= 105`
- `s` 仅由小写英文字母组成。

## English Statement

Alice and Bob are playing a game on a string.

You are given a string `s`, Alice and Bob will take turns playing the following game where Alice starts **first**:

- On Alice's turn, she has to remove any **non-empty** substring from `s` that contains an **odd** number of vowels.
- On Bob's turn, he has to remove any **non-empty** substring from `s` that contains an **even** number of vowels.

The first player who cannot make a move on their turn loses the game. We assume that both Alice and Bob play **optimally**.

Return `true` if Alice wins the game, and `false` otherwise.

The English vowels are: `a`, `e`, `i`, `o`, and `u`.

**Example 1:**

**Input:** s = "leetcoder"

**Output:** true

**Explanation:**  
 Alice can win the game as follows:

- Alice plays first, she can delete the underlined substring in `s = "leetcoder"` which contains 3 vowels. The resulting string is `s = "der"`.
- Bob plays second, he can delete the underlined substring in `s = "der"` which contains 0 vowels. The resulting string is `s = "er"`.
- Alice plays third, she can delete the whole string `s = "er"` which contains 1 vowel.
- Bob plays fourth, since the string is empty, there is no valid play for Bob. So Alice wins the game.

**Example 2:**

**Input:** s = "bbcd"

**Output:** false

**Explanation:**  
 There is no valid play for Alice in her first turn, so Alice loses the game.

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists only of lowercase English letters.

## Hints

- If there are no vowels in the initial string, then Bob wins.
- If the number of vowels in the initial string is odd, then Alice can remove the whole string on her first turn and win.
- What if the number of vowels in the initial string is even? What’s the optimal play for Alice’s first turn?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def doesAliceWin(self, s: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool doesAliceWin(string s) {
        
    }
};
```
