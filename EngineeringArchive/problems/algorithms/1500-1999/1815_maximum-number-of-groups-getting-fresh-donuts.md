---
id: "1815"
slug: "maximum-number-of-groups-getting-fresh-donuts"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","memoization","array","dynamic-programming","bitmask"]
ac_rate: 52.662315355547925
likes: 119
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-number-of-groups-getting-fresh-donuts/"
leetcode_com_url: "https://leetcode.com/problems/maximum-number-of-groups-getting-fresh-donuts/"
---

# 1815. 得到新鲜甜甜圈的最多组数 / Maximum Number of Groups Getting Fresh Donuts

## 中文题目

有一个甜甜圈商店，每批次都烤 `batchSize` 个甜甜圈。这个店铺有个规则，就是在烤一批新的甜甜圈时，之前 **所有** 甜甜圈都必须已经全部销售完毕。给你一个整数 `batchSize` 和一个整数数组 `groups` ，数组中的每个整数都代表一批前来购买甜甜圈的顾客，其中 `groups[i]` 表示这一批顾客的人数。每一位顾客都恰好只要一个甜甜圈。

当有一批顾客来到商店时，他们所有人都必须在下一批顾客来之前购买完甜甜圈。如果一批顾客中第一位顾客得到的甜甜圈不是上一组剩下的，那么这一组人都会很开心。

你可以随意安排每批顾客到来的顺序。请你返回在此前提下，**最多** 有多少组人会感到开心。

**示例 1：**

```
输入：batchSize = 3, groups = [1,2,3,4,5,6]
输出：4
解释：你可以将这些批次的顾客顺序安排为 [6,2,4,5,1,3] 。那么第 1，2，4，6 组都会感到开心。
```

**示例 2：**

```
输入：batchSize = 4, groups = [1,3,2,5,2,2,1,6]
输出：4
```

**提示：**

- `1 <= batchSize <= 9`
- `1 <= groups.length <= 30`
- `1 <= groups[i] <= 109`

## English Statement

There is a donuts shop that bakes donuts in batches of `batchSize`. They have a rule where they must serve **all** of the donuts of a batch before serving any donuts of the next batch. You are given an integer `batchSize` and an integer array `groups`, where `groups[i]` denotes that there is a group of `groups[i]` customers that will visit the shop. Each customer will get exactly one donut.

When a group visits the shop, all customers of the group must be served before serving any of the following groups. A group will be happy if they all get fresh donuts. That is, the first customer of the group does not receive a donut that was left over from the previous group.

You can freely rearrange the ordering of the groups. Return *the **maximum** possible number of happy groups after rearranging the groups.*

**Example 1:**

```
Input: batchSize = 3, groups = [1,2,3,4,5,6]
Output: 4
Explanation: You can arrange the groups as [6,2,4,5,1,3]. Then the 1st, 2nd, 4th, and 6th groups will be happy.
```

**Example 2:**

```
Input: batchSize = 4, groups = [1,3,2,5,2,2,1,6]
Output: 4
```

**Constraints:**

- `1 <= batchSize <= 9`
- `1 <= groups.length <= 30`
- `1 <= groups[i] <= 109`

## Hints

- The maximum number of happy groups is the maximum number of partitions you can split the groups into such that the sum of group sizes in each partition is 0 mod batchSize. At most one partition is allowed to have a different remainder (the first group will get fresh donuts anyway).
- Suppose you have an array freq of length k where freq\[i\] = number of groups of size i mod batchSize. How can you utilize this in a dp solution?
- Make a DP state dp\[freq\]\[r\] that represents "the maximum number of partitions you can form given the current freq and current remainder r". You can hash the freq array to store it more easily in the dp table.
- For each i from 0 to batchSize-1, the next DP state is dp\[freq\`\]\[(r+i)%batchSize\] where freq\` is freq but with freq\[i\] decremented by 1. Take the largest of all of the next states and store it in ans. If r == 0, then return ans+1 (because you can form a new partition), otherwise return ans (continuing the current partition).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxHappyGroups(self, batchSize: int, groups: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxHappyGroups(int batchSize, vector<int>& groups) {
        
    }
};
```
