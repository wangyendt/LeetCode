---
id: "275"
slug: "h-index-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search"]
ac_rate: 44.524393332056896
likes: 413
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/h-index-ii/"
leetcode_com_url: "https://leetcode.com/problems/h-index-ii/"
---

# 275. H 指数 II / H-Index II

## 中文题目

给你一个整数数组 `citations` ，其中 `citations[i]` 表示研究者的第 `i` 篇论文被引用的次数，`citations` 已经按照 **非降序排列** 。计算并返回该研究者的 h 指数。

[h 指数的定义](https://baike.baidu.com/item/h-index/3991452?fr=aladdin)：h 代表“高引用次数”（high citations），给定研究者至少发表了 `h` 篇论文，且每篇论文至少被引用了 `h` 次的最大的 `h` 值。

请你设计并实现对数时间复杂度的算法解决此问题。

**示例 1：**

```
输入：citations = [0,1,3,5,6]
输出：3
解释：给定数组表示研究者总共有 5 篇论文，每篇论文相应的被引用了 0, 1, 3, 5, 6 次。
     由于研究者有3篇论文每篇 至少 被引用了 3 次，其余两篇论文每篇被引用 不多于 3 次，所以她的 h 指数是 3 。
```

**示例 2：**

```
输入：citations = [1,2,100]
输出：2
```

**提示：**

- `n == citations.length`
- `1 <= n <= 105`
- `0 <= citations[i] <= 1000`
- `citations` 按 **升序排列**

## English Statement

Given an array of integers `citations` where `citations[i]` is the number of citations a researcher received for their `ith` paper and `citations` is sorted in **non-descending order**, return *the researcher's h-index*.

According to the [definition of h-index on Wikipedia](https://en.wikipedia.org/wiki/H-index): The h-index is defined as the maximum value of `h` such that the given researcher has published at least `h` papers that have each been cited at least `h` times.

You must write an algorithm that runs in logarithmic time.

**Example 1:**

```
Input: citations = [0,1,3,5,6]
Output: 3
Explanation: [0,1,3,5,6] means the researcher has 5 papers in total and each of them had received 0, 1, 3, 5, 6 citations respectively.
Since the researcher has 3 papers with at least 3 citations each and the remaining two with no more than 3 citations each, their h-index is 3.
```

**Example 2:**

```
Input: citations = [1,2,100]
Output: 2
```

**Constraints:**

- `n == citations.length`
- `1 <= n <= 105`
- `0 <= citations[i] <= 1000`
- `citations` is sorted in **ascending order**.

## Hints

- Expected runtime complexity is in *O*(log *n*) and the input is sorted.

## Similar Questions

- [H 指数](https://leetcode.cn/problems/h-index/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def hIndex(self, citations: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int hIndex(vector<int>& citations) {
        
    }
};
```
