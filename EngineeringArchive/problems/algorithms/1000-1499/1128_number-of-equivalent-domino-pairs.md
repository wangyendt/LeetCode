---
id: "1128"
slug: "number-of-equivalent-domino-pairs"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","counting"]
ac_rate: 60.18659389665692
likes: 215
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-equivalent-domino-pairs/"
leetcode_com_url: "https://leetcode.com/problems/number-of-equivalent-domino-pairs/"
---

# 1128. 等价多米诺骨牌对的数量 / Number of Equivalent Domino Pairs

## 中文题目

给你一组多米诺骨牌 `dominoes` 。

形式上，`dominoes[i] = [a, b]` 与 `dominoes[j] = [c, d]` **等价** 当且仅当 (`a == c` 且 `b == d`) 或者 (`a == d` 且 `b == c`) 。即一张骨牌可以通过旋转 `0` 度或 `180` 度得到另一张多米诺骨牌。

在 `0 <= i < j < dominoes.length` 的前提下，找出满足 `dominoes[i]` 和 `dominoes[j]` 等价的骨牌对 `(i, j)` 的数量。

**示例 1：**

```
输入：dominoes = [[1,2],[2,1],[3,4],[5,6]]
输出：1
```

**示例 2：**

```
输入：dominoes = [[1,2],[1,2],[1,1],[1,2],[2,2]]
输出：3
```

**提示：**

- `1 <= dominoes.length <= 4 * 104`
- `dominoes[i].length == 2`
- `1 <= dominoes[i][j] <= 9`

## English Statement

Given a list of `dominoes`, `dominoes[i] = [a, b]` is **equivalent to** `dominoes[j] = [c, d]` if and only if either (`a == c` and `b == d`), or (`a == d` and `b == c`) - that is, one domino can be rotated to be equal to another domino.

Return *the number of pairs* `(i, j)` *for which* `0 <= i < j < dominoes.length`*, and* `dominoes[i]` *is **equivalent to*** `dominoes[j]`.

**Example 1:**

```
Input: dominoes = [[1,2],[2,1],[3,4],[5,6]]
Output: 1
```

**Example 2:**

```
Input: dominoes = [[1,2],[1,2],[1,1],[1,2],[2,2]]
Output: 3
```

**Constraints:**

- `1 <= dominoes.length <= 4 * 104`
- `dominoes[i].length == 2`
- `1 <= dominoes[i][j] <= 9`

## Hints

- For each domino j, find the number of dominoes you've already seen (dominoes i with i < j) that are equivalent.
- You can keep track of what you've seen using a hashmap.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numEquivDominoPairs(self, dominoes: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numEquivDominoPairs(vector<vector<int>>& dominoes) {
        
    }
};
```
