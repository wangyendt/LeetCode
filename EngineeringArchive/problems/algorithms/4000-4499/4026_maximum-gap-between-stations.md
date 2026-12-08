---
id: "4026"
slug: "maximum-gap-between-stations"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","two-pointers","string"]
ac_rate: 51.400607492406344
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-gap-between-stations/"
leetcode_com_url: "https://leetcode.com/problems/maximum-gap-between-stations/"
---

# 4026. 工位的最大间隔 / Maximum Gap Between Stations

## 中文题目

给你两个长度分别为 `n` 和 `m` 的字符串 `skill` 和 `station`。

`skill[i]` 表示工人 `i` 的技能，`station[j]` 表示工位 `j` 所支持的技能。

你必须将**每一名**工人分配到一个**互不相同**的工位。令 `ji` 表示分配给工人 `i` 的工位下标。有效的分配方案必须满足：

- 对于每个 `0 <= i < n`，都有 `station[ji] == skill[i]`。
- 按照工人的顺序，分配的工位下标必须**严格**递增，即 `j0 < j1 < ... < jn - 1`。

分配方案的**间隔**是分配给两名**相邻**工人的工位下标之间的**最大差值**。换句话说，它等于所有 `1 <= i < n` 中 `ji - ji - 1` 的最大值。

如果只有一名工人，则间隔为 0。

返回所有有效分配方案中可能得到的**最大**间隔。题目保证**至少**存在一种有效的分配方案。

**示例 1：**

**输入：** skill = "aa", station = "aaaa"

**输出：** 3

**解释：**

- 必须将两名工人分配到两个不同的 `'a'` 工位。
- 将他们分配到工位 `[0, 3]`，得到的间隔为 3。

**示例 2：**

**输入：** skill = "xyz", station = "xyzz"

**输出：** 2

**解释：**

- 将工人 0 分配到工位 `j = 0`，将工人 1 分配到工位 `j = 1`。
- 为了最大化间隔，将工人 2 分配到工位 `j = 3`。
- 由此得到分配方案 `[0, 1, 3]`，相邻工位下标的差值为 `[1, 2]`，因此间隔为 2。

**示例 3：**

**输入：** skill = "cbc", station = "cbcdbc"

**输出：** 4

**解释：**

- 将工人 0 分配到工位 `j = 0`，将工人 1 分配到工位 `j = 1`。
- 为了最大化间隔，将工人 2 分配到工位 `j = 5`。
- 由此得到分配方案 `[0, 1, 5]`，相邻工位下标的差值为 `[1, 4]`，因此间隔为 4。

**提示：**

- `skill.length == n`
- `station.length == m`
- `1 <= n <= m <= 105`
- `skill` 和 `station` 仅由小写英文字母组成。
- 题目保证所有工人都存在一种有效的分配方案。

## English Statement

You are given two strings `skill` and `station` of lengths `n` and `m`, respectively.

`skill[i]` represents the skill of worker `i`, and `station[j]` represents the skill supported by station `j`.

You must assign **every** worker to a **distinct** station. Let `ji` be the index of the station assigned to worker `i`. A valid assignment must satisfy:

- `station[ji] == skill[i]` for every `0 <= i < n`.
- The assigned station indices must be **strictly** increasing in worker order, meaning `j0 < j1 < ... < jn - 1`.

The **gap** of an assignment is the **maximum difference** between the station indices assigned to two **consecutive** workers. In other words, it is `max(ji - ji - 1)` over all `1 <= i < n`.

If there is only one worker, the gap is 0.

Return the **maximum** possible gap among all valid assignments. It is guaranteed that **at least** one valid assignment exists.

**Example 1:**

**Input:** skill = "aa", station = "aaaa"

**Output:** 3

**Explanation:**

- The two workers must be assigned to two different `'a'` stations.
- Assigning them to stations `[0, 3]` gives a gap of 3.

**Example 2:**

**Input:** skill = "xyz", station = "xyzz"

**Output:** 2

**Explanation:**

- Assign worker 0 to station `j = 0`, and worker 1 to station `j = 1`.
- To maximize the gap, assign worker 2 to station `j = 3`.
- This gives the assignment `[0, 1, 3]` with gaps `[1, 2]`, so the gap is 2.

**Example 3:**

**Input:** skill = "cbc", station = "cbcdbc"

**Output:** 4

**Explanation:**

- Assign worker 0 to station `j = 0`, and worker 1 to station `j = 1`.
- To maximize the gap, assign worker 2 to station `j = 5`.
- This gives the assignment `[0, 1, 5]` with gaps `[1, 4]`, so the gap is 4.

**Constraints:**

- `skill.length == n`
- `station.length == m`
- `1 <= n <= m <= 105`
- `skill` and `station` consist of lowercase English letters.
- It is guaranteed that a valid assignment exists for every worker.

## Hints

- For each adjacent pair of workers `i - 1` and `i`, try to maximize the distance between their assigned stations while still allowing all earlier and later workers to be matched.
- Compute the earliest possible station index for every worker by greedily matching `skill` from left to right.
- Compute the latest possible station index for every worker by greedily matching `skill` from right to left.
- For each `1 <= i < n`, workers before `i` can use their earliest possible positions and workers from `i` onward can use their latest possible positions. The largest possible gap between workers `i - 1` and `i` is `latest[i] - earliest[i - 1]`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumGap(self, skill: str, station: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumGap(string skill, string station) {
        
    }
};
```
