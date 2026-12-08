---
id: "920"
slug: "number-of-music-playlists"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","dynamic-programming","combinatorics"]
ac_rate: 57.25588755468677
likes: 153
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-music-playlists/"
leetcode_com_url: "https://leetcode.com/problems/number-of-music-playlists/"
---

# 920. 播放列表的数量 / Number of Music Playlists

## 中文题目

你的音乐播放器里有 `n` 首不同的歌，在旅途中，你计划听 `goal` 首歌（不一定不同，即，允许歌曲重复）。你将会按如下规则创建播放列表：

- 每首歌 **至少播放一次** 。
- 一首歌只有在其他 `k` 首歌播放完之后才能再次播放。

给你 `n`、`goal` 和 `k` ，返回可以满足要求的播放列表的数量。由于答案可能非常大，请返回对 `109 + 7` **取余** 的结果。

**示例 1：**

```
输入：n = 3, goal = 3, k = 1
输出：6
解释：有 6 种可能的播放列表。[1, 2, 3]，[1, 3, 2]，[2, 1, 3]，[2, 3, 1]，[3, 1, 2]，[3, 2, 1] 。
```

**示例 2：**

```
输入：n = 2, goal = 3, k = 0
输出：6
解释：有 6 种可能的播放列表。[1, 1, 2]，[1, 2, 1]，[2, 1, 1]，[2, 2, 1]，[2, 1, 2]，[1, 2, 2] 。
```

**示例 3：**

```
输入：n = 2, goal = 3, k = 1
输出：2
解释：有 2 种可能的播放列表。[1, 2, 1]，[2, 1, 2] 。
```

**提示：**

- `0 <= k < n <= goal <= 100`

## English Statement

Your music player contains `n` different songs. You want to listen to `goal` songs (not necessarily different) during your trip. To avoid boredom, you will create a playlist so that:

- Every song is played **at least once**.
- A song can only be played again only if `k` other songs have been played.

Given `n`, `goal`, and `k`, return *the number of possible playlists that you can create*. Since the answer can be very large, return it **modulo** `109 + 7`.

**Example 1:**

```
Input: n = 3, goal = 3, k = 1
Output: 6
Explanation: There are 6 possible playlists: [1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], and [3, 2, 1].
```

**Example 2:**

```
Input: n = 2, goal = 3, k = 0
Output: 6
Explanation: There are 6 possible playlists: [1, 1, 2], [1, 2, 1], [2, 1, 1], [2, 2, 1], [2, 1, 2], and [1, 2, 2].
```

**Example 3:**

```
Input: n = 2, goal = 3, k = 1
Output: 2
Explanation: There are 2 possible playlists: [1, 2, 1] and [2, 1, 2].
```

**Constraints:**

- `0 <= k < n <= goal <= 100`

## Hints

_No hints available._

## Similar Questions

- [好子序列的个数](https://leetcode.cn/problems/count-the-number-of-good-subsequences/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numMusicPlaylists(self, n: int, goal: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numMusicPlaylists(int n, int goal, int k) {
        
    }
};
```
