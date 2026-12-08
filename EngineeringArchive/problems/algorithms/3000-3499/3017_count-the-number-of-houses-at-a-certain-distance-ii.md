---
id: "3017"
slug: "count-the-number-of-houses-at-a-certain-distance-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["graph","prefix-sum"]
ac_rate: 28.62805267868559
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-the-number-of-houses-at-a-certain-distance-ii/"
leetcode_com_url: "https://leetcode.com/problems/count-the-number-of-houses-at-a-certain-distance-ii/"
---

# 3017. 按距离统计房屋对数目 II / Count the Number of Houses at a Certain Distance II

## 中文题目

给你三个 **正整数** `n` 、`x` 和 `y` 。

在城市中，存在编号从 `1` 到 `n` 的房屋，由 `n` 条街道相连。对所有 `1 <= i < n` ，都存在一条街道连接编号为 `i` 的房屋与编号为 `i + 1` 的房屋。另存在一条街道连接编号为 `x` 的房屋与编号为 `y` 的房屋。

对于每个 `k`（`1 <= k <= n`），你需要找出所有满足要求的 **房屋对** `[house1, house2]` ，即从 `house1` 到 `house2` 需要经过的 **最少** 街道数为 `k` 。

返回一个下标从 **1** 开始且长度为 `n` 的数组 `result` ，其中 `result[k]` 表示所有满足要求的房屋对的数量，即从一个房屋到另一个房屋需要经过的 **最少** 街道数为 `k` 。

**注意**，`x` 与 `y` 可以 **相等** 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2023/12/20/example2.png)

```
输入：n = 3, x = 1, y = 3
输出：[6,0,0]
解释：让我们检视每个房屋对
- 对于房屋对 (1, 2)，可以直接从房屋 1 到房屋 2。
- 对于房屋对 (2, 1)，可以直接从房屋 2 到房屋 1。
- 对于房屋对 (1, 3)，可以直接从房屋 1 到房屋 3。
- 对于房屋对 (3, 1)，可以直接从房屋 3 到房屋 1。
- 对于房屋对 (2, 3)，可以直接从房屋 2 到房屋 3。
- 对于房屋对 (3, 2)，可以直接从房屋 3 到房屋 2。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2023/12/20/example3.png)

```
输入：n = 5, x = 2, y = 4
输出：[10,8,2,0,0]
解释：对于每个距离 k ，满足要求的房屋对如下：
- 对于 k == 1，满足要求的房屋对有 (1, 2), (2, 1), (2, 3), (3, 2), (2, 4), (4, 2), (3, 4), (4, 3), (4, 5), 以及 (5, 4)。
- 对于 k == 2，满足要求的房屋对有 (1, 3), (3, 1), (1, 4), (4, 1), (2, 5), (5, 2), (3, 5), 以及 (5, 3)。
- 对于 k == 3，满足要求的房屋对有 (1, 5)，以及 (5, 1) 。
- 对于 k == 4 和 k == 5，不存在满足要求的房屋对。
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2023/12/20/example5.png)

```
输入：n = 4, x = 1, y = 1
输出：[6,4,2,0]
解释：对于每个距离 k ，满足要求的房屋对如下：
- 对于 k == 1，满足要求的房屋对有 (1, 2), (2, 1), (2, 3), (3, 2), (3, 4), 以及 (4, 3)。
- 对于 k == 2，满足要求的房屋对有 (1, 3), (3, 1), (2, 4), 以及 (4, 2)。
- 对于 k == 3，满足要求的房屋对有 (1, 4), 以及 (4, 1)。
- 对于 k == 4，不存在满足要求的房屋对。
```

**提示：**

- `2 <= n <= 105`
- `1 <= x, y <= n`

## English Statement

You are given three **positive** integers `n`, `x`, and `y`.

In a city, there exist houses numbered `1` to `n` connected by `n` streets. There is a street connecting the house numbered `i` with the house numbered `i + 1` for all `1 <= i <= n - 1` . An additional street connects the house numbered `x` with the house numbered `y`.

For each `k`, such that `1 <= k <= n`, you need to find the number of **pairs of houses** `(house1, house2)` such that the **minimum** number of streets that need to be traveled to reach `house2` from `house1` is `k`.

Return *a **1-indexed** array* `result` *of length* `n` *where* `result[k]` *represents the **total** number of pairs of houses such that the **minimum** streets required to reach one house from the other is* `k`.

**Note** that `x` and `y` can be **equal**.

**Example 1:**

![](https://assets.leetcode.com/uploads/2023/12/20/example2.png)

```
Input: n = 3, x = 1, y = 3
Output: [6,0,0]
Explanation: Let's look at each pair of houses:
- For the pair (1, 2), we can go from house 1 to house 2 directly.
- For the pair (2, 1), we can go from house 2 to house 1 directly.
- For the pair (1, 3), we can go from house 1 to house 3 directly.
- For the pair (3, 1), we can go from house 3 to house 1 directly.
- For the pair (2, 3), we can go from house 2 to house 3 directly.
- For the pair (3, 2), we can go from house 3 to house 2 directly.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2023/12/20/example3.png)

```
Input: n = 5, x = 2, y = 4
Output: [10,8,2,0,0]
Explanation: For each distance k the pairs are:
- For k == 1, the pairs are (1, 2), (2, 1), (2, 3), (3, 2), (2, 4), (4, 2), (3, 4), (4, 3), (4, 5), and (5, 4).
- For k == 2, the pairs are (1, 3), (3, 1), (1, 4), (4, 1), (2, 5), (5, 2), (3, 5), and (5, 3).
- For k == 3, the pairs are (1, 5), and (5, 1).
- For k == 4 and k == 5, there are no pairs.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2023/12/20/example5.png)

```
Input: n = 4, x = 1, y = 1
Output: [6,4,2,0]
Explanation: For each distance k the pairs are:
- For k == 1, the pairs are (1, 2), (2, 1), (2, 3), (3, 2), (3, 4), and (4, 3).
- For k == 2, the pairs are (1, 3), (3, 1), (2, 4), and (4, 2).
- For k == 3, the pairs are (1, 4), and (4, 1).
- For k == 4, there are no pairs.
```

**Constraints:**

- `2 <= n <= 105`
- `1 <= x, y <= n`

## Hints

- If there were no additional street connecting house `x` to house `y`, there would be `2 * (n - i)` pairs of houses at distance `i`.
- The shortest distance between house `i` and house `j` (`j < i`) is along one of these paths: - `i -> j` - `i -> y---x -> j`
- Try to change the distances calculated by path `i ->j` to the other path.
- Can we use prefix sums to compute the answer?

## Similar Questions

- [墙与门](https://leetcode.cn/problems/walls-and-gates/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countOfPairs(self, n: int, x: int, y: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<long long> countOfPairs(int n, int x, int y) {
        
    }
};
```
