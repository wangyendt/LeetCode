---
id: "2320"
slug: "count-number-of-ways-to-place-houses"
difficulty: "Medium"
category: "Algorithms"
tags: ["dynamic-programming"]
ac_rate: 48.01766731546639
likes: 100
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-number-of-ways-to-place-houses/"
leetcode_com_url: "https://leetcode.com/problems/count-number-of-ways-to-place-houses/"
---

# 2320. 统计放置房子的方式数 / Count Number of Ways to Place Houses

## 中文题目

一条街道上共有 `n * 2` 个 **地块** ，街道的两侧各有 `n` 个地块。每一边的地块都按从 `1` 到 `n` 编号。每个地块上都可以放置一所房子。

现要求街道同一侧不能存在两所房子相邻的情况，请你计算并返回放置房屋的方式数目。由于答案可能很大，需要对 `109 + 7` 取余后再返回。

注意，如果一所房子放置在这条街某一侧上的第 `i` 个地块，不影响在另一侧的第 `i` 个地块放置房子。

**示例 1：**

```
输入：n = 1
输出：4
解释：
可能的放置方式：
1. 所有地块都不放置房子。
2. 一所房子放在街道的某一侧。
3. 一所房子放在街道的另一侧。
4. 放置两所房子，街道两侧各放置一所。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/05/12/arrangements.png)

```
输入：n = 2
输出：9
解释：如上图所示，共有 9 种可能的放置方式。
```

**提示：**

- `1 <= n <= 104`

## English Statement

There is a street with `n * 2` **plots**, where there are `n` plots on each side of the street. The plots on each side are numbered from `1` to `n`. On each plot, a house can be placed.

Return *the number of ways houses can be placed such that no two houses are adjacent to each other on the same side of the street*. Since the answer may be very large, return it **modulo** `109 + 7`.

Note that if a house is placed on the `ith` plot on one side of the street, a house can also be placed on the `ith` plot on the other side of the street.

**Example 1:**

```
Input: n = 1
Output: 4
Explanation: 
Possible arrangements:
1. All plots are empty.
2. A house is placed on one side of the street.
3. A house is placed on the other side of the street.
4. Two houses are placed, one on each side of the street.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/05/12/arrangements.png)

```
Input: n = 2
Output: 9
Explanation: The 9 possible arrangements are shown in the diagram above.
```

**Constraints:**

- `1 <= n <= 104`

## Hints

- Try coming up with a DP solution for one side of the street.
- The DP for one side of the street will bear resemblance to the Fibonacci sequence.
- The number of different arrangements on both side of the street is the same.

## Similar Questions

- [爬楼梯](https://leetcode.cn/problems/climbing-stairs/) (Easy)
- [打家劫舍](https://leetcode.cn/problems/house-robber/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countHousePlacements(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countHousePlacements(int n) {
        
    }
};
```
