---
id: "2226"
slug: "maximum-candies-allocated-to-k-children"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search"]
ac_rate: 42.13047168667394
likes: 121
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-candies-allocated-to-k-children/"
leetcode_com_url: "https://leetcode.com/problems/maximum-candies-allocated-to-k-children/"
---

# 2226. 每个小孩最多能分到多少糖果 / Maximum Candies Allocated to K Children

## 中文题目

给你一个 **下标从 0 开始** 的整数数组 `candies` 。数组中的每个元素表示大小为 `candies[i]` 的一堆糖果。你可以将每堆糖果分成任意数量的 **子堆** ，但 **无法** 再将两堆合并到一起。

另给你一个整数 `k` 。你需要将这些糖果分配给 `k` 个小孩，使每个小孩分到 **相同** 数量的糖果。每个小孩可以拿走 **至多一堆** 糖果，有些糖果可能会不被分配。

返回每个小孩可以拿走的 **最大糖果数目** 。

**示例 1：**

```
输入：candies = [5,8,6], k = 3
输出：5
解释：可以将 candies[1] 分成大小分别为 5 和 3 的两堆，然后把 candies[2] 分成大小分别为 5 和 1 的两堆。现在就有五堆大小分别为 5、5、3、5 和 1 的糖果。可以把 3 堆大小为 5 的糖果分给 3 个小孩。可以证明无法让每个小孩得到超过 5 颗糖果。
```

**示例 2：**

```
输入：candies = [2,5], k = 11
输出：0
解释：总共有 11 个小孩，但只有 7 颗糖果，但如果要分配糖果的话，必须保证每个小孩至少能得到 1 颗糖果。因此，最后每个小孩都没有得到糖果，答案是 0 。
```

**提示：**

- `1 <= candies.length <= 105`
- `1 <= candies[i] <= 107`
- `1 <= k <= 1012`

## English Statement

You are given a **0-indexed** integer array `candies`. Each element in the array denotes a pile of candies of size `candies[i]`. You can divide each pile into any number of **sub piles**, but you **cannot** merge two piles together.

You are also given an integer `k`. You should allocate piles of candies to `k` children such that each child gets the **same** number of candies. Each child can be allocated candies from **only one** pile of candies and some piles of candies may go unused.

Return *the **maximum number of candies** each child can get.*

**Example 1:**

```
Input: candies = [5,8,6], k = 3
Output: 5
Explanation: We can divide candies[1] into 2 piles of size 5 and 3, and candies[2] into 2 piles of size 5 and 1. We now have five piles of candies of sizes 5, 5, 3, 5, and 1. We can allocate the 3 piles of size 5 to 3 children. It can be proven that each child cannot receive more than 5 candies.
```

**Example 2:**

```
Input: candies = [2,5], k = 11
Output: 0
Explanation: There are 11 children but only 7 candies in total, so it is impossible to ensure each child receives at least one candy. Thus, each child gets no candy and the answer is 0.
```

**Constraints:**

- `1 <= candies.length <= 105`
- `1 <= candies[i] <= 107`
- `1 <= k <= 1012`

## Hints

- For a fixed number of candies c, how can you check if each child can get c candies?
- Use binary search to find the maximum c as the answer.

## Similar Questions

- [爱吃香蕉的珂珂](https://leetcode.cn/problems/koko-eating-bananas/) (Medium)
- [袋子里最少数目的球](https://leetcode.cn/problems/minimum-limit-of-balls-in-a-bag/) (Medium)
- [准时到达的列车最小时速](https://leetcode.cn/problems/minimum-speed-to-arrive-on-time/) (Medium)
- [可移除字符的最大数目](https://leetcode.cn/problems/maximum-number-of-removable-characters/) (Medium)
- [分配给商店的最多商品的最小值](https://leetcode.cn/problems/minimized-maximum-of-products-distributed-to-any-store/) (Medium)
- [完成旅途的最少时间](https://leetcode.cn/problems/minimum-time-to-complete-trips/) (Medium)
- [最小化数组中的最大值](https://leetcode.cn/problems/minimize-maximum-of-array/) (Medium)
- [幸福值最大化的选择方案](https://leetcode.cn/problems/maximize-happiness-of-selected-children/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximumCandies(self, candies: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumCandies(vector<int>& candies, long long k) {
        
    }
};
```
