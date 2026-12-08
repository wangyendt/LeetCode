---
id: "1079"
slug: "letter-tile-possibilities"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","backtracking","counting"]
ac_rate: 79.1055219732162
likes: 303
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/letter-tile-possibilities/"
leetcode_com_url: "https://leetcode.com/problems/letter-tile-possibilities/"
---

# 1079. 活字印刷 / Letter Tile Possibilities

## 中文题目

你有一套活字字模 `tiles`，其中每个字模上都刻有一个字母 `tiles[i]`。返回你可以印出的非空字母序列的数目。

**注意：**本题中，每个活字字模只能使用一次。

**示例 1：**

```
输入："AAB"
输出：8
解释：可能的序列为 "A", "B", "AA", "AB", "BA", "AAB", "ABA", "BAA"。
```

**示例 2：**

```
输入："AAABBC"
输出：188
```

**示例 3：**

```
输入："V"
输出：1
```

**提示：**

- `1 <= tiles.length <= 7`
- `tiles` 由大写英文字母组成

## English Statement

You have `n` `tiles`, where each tile has one letter `tiles[i]` printed on it.

Return *the number of possible non-empty sequences of letters* you can make using the letters printed on those `tiles`.

**Example 1:**

```
Input: tiles = "AAB"
Output: 8
Explanation: The possible sequences are "A", "B", "AA", "AB", "BA", "AAB", "ABA", "BAA".
```

**Example 2:**

```
Input: tiles = "AAABBC"
Output: 188
```

**Example 3:**

```
Input: tiles = "V"
Output: 1
```

**Constraints:**

- `1 <= tiles.length <= 7`
- `tiles` consists of uppercase English letters.

## Hints

- Try to build the string with a backtracking DFS by considering what you can put in every position.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numTilePossibilities(self, tiles: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numTilePossibilities(string tiles) {
        
    }
};
```
