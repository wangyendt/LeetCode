---
id: "2379"
slug: "minimum-recolors-to-get-k-consecutive-black-blocks"
difficulty: "Easy"
category: "Algorithms"
tags: ["string","sliding-window"]
ac_rate: 64.56482086932581
likes: 204
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-recolors-to-get-k-consecutive-black-blocks/"
leetcode_com_url: "https://leetcode.com/problems/minimum-recolors-to-get-k-consecutive-black-blocks/"
---

# 2379. 得到 K 个黑块的最少涂色次数 / Minimum Recolors to Get K Consecutive Black Blocks

## 中文题目

给你一个长度为 `n` 下标从 **0** 开始的字符串 `blocks` ，`blocks[i]` 要么是 `'W'` 要么是 `'B'` ，表示第 `i` 块的颜色。字符 `'W'` 和 `'B'` 分别表示白色和黑色。

给你一个整数 `k` ，表示想要 **连续** 黑色块的数目。

每一次操作中，你可以选择一个白色块将它 **涂成** 黑色块。

请你返回至少出现 **一次** 连续 `k` 个黑色块的 **最少** 操作次数。

**示例 1：**

```
输入：blocks = "WBBWWBBWBW", k = 7
输出：3
解释：
一种得到 7 个连续黑色块的方法是把第 0 ，3 和 4 个块涂成黑色。
得到 blocks = "BBBBBBBWBW" 。
可以证明无法用少于 3 次操作得到 7 个连续的黑块。
所以我们返回 3 。
```

**示例 2：**

```
输入：blocks = "WBWBBBW", k = 2
输出：0
解释：
不需要任何操作，因为已经有 2 个连续的黑块。
所以我们返回 0 。
```

**提示：**

- `n == blocks.length`
- `1 <= n <= 100`
- `blocks[i]` 要么是 `'W'` ，要么是 `'B'` 。
- `1 <= k <= n`

## English Statement

You are given a **0-indexed** string `blocks` of length `n`, where `blocks[i]` is either `'W'` or `'B'`, representing the color of the `ith` block. The characters `'W'` and `'B'` denote the colors white and black, respectively.

You are also given an integer `k`, which is the desired number of **consecutive** black blocks.

In one operation, you can **recolor** a white block such that it becomes a black block.

Return *the **minimum** number of operations needed such that there is at least **one** occurrence of* `k` *consecutive black blocks.*

**Example 1:**

```
Input: blocks = "WBBWWBBWBW", k = 7
Output: 3
Explanation:
One way to achieve 7 consecutive black blocks is to recolor the 0th, 3rd, and 4th blocks
so that blocks = "BBBBBBBWBW". 
It can be shown that there is no way to achieve 7 consecutive black blocks in less than 3 operations.
Therefore, we return 3.
```

**Example 2:**

```
Input: blocks = "WBWBBBW", k = 2
Output: 0
Explanation:
No changes need to be made, since 2 consecutive black blocks already exist.
Therefore, we return 0.
```

**Constraints:**

- `n == blocks.length`
- `1 <= n <= 100`
- `blocks[i]` is either `'W'` or `'B'`.
- `1 <= k <= n`

## Hints

- Iterate through all possible consecutive substrings of k characters.
- Find the number of changes for each substring to make all blocks black, and return the minimum of these.

## Similar Questions

- [最大连续1的个数 III](https://leetcode.cn/problems/max-consecutive-ones-iii/) (Medium)
- [可获得的最大点数](https://leetcode.cn/problems/maximum-points-you-can-obtain-from-cards/) (Medium)
- [定长子串中元音的最大数目](https://leetcode.cn/problems/maximum-number-of-vowels-in-a-substring-of-given-length/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumRecolors(string blocks, int k) {
        
    }
};
```
