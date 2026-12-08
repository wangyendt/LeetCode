---
id: "3594"
slug: "minimum-time-to-transport-all-individuals"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","graph","array","bitmask","shortest-path","heap-priority-queue"]
ac_rate: 41.41546526867628
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-time-to-transport-all-individuals/"
leetcode_com_url: "https://leetcode.com/problems/minimum-time-to-transport-all-individuals/"
---

# 3594. 所有人渡河所需的最短时间 / Minimum Time to Transport All Individuals

## 中文题目

有 `n` 名人员在一个营地，他们需要使用一艘船过河到达目的地。这艘船一次最多可以承载 `k` 人。渡河过程受到环境条件的影响，这些条件以 **周期性** 的方式在 `m` 个阶段内变化。

每个阶段 `j` 都有一个速度倍率 `mul[j]`：

- 如果 `mul[j] > 1`，渡河时间会变长。
- 如果 `mul[j] < 1`，渡河时间会缩短。

每个人 `i` 都有一个划船能力，用 `time[i]` 表示，即在中性条件下（倍率为 1 时）单独渡河所需的时间（以分钟为单位）。

**规则：**

- 从阶段 `j` 出发的一组人 `g` 渡河所需的时间（以分钟为单位）为组内成员的 **最大** `time[i]`，乘以 `mul[j]` 。
- 该组人渡河所需的时间为 `d`，阶段会前进 `floor(d) % m` 步。
- 如果还有人留在营地，则必须有一人带着船返回。设返回人的索引为 `r`，返回所需时间为 `time[r] × mul[current_stage]`，记为 `return_time`，阶段会前进 `floor(return_time) % m` 步。

返回将所有人渡河所需的 **最少总时间** 。如果无法将所有人渡河，则返回 `-1`。

**示例 1：**

**输入：** n = 1, k = 1, m = 2, time = \[5\], mul = \[1.0,1.3\]

**输出：** 5.00000

**解释：**

- 第 0 个人从阶段 0 出发，渡河时间 = `5 × 1.00 = 5.00` 分钟。
- 所有人已经到达目的地，因此总时间为 `5.00` 分钟。

**示例 2：**

**输入：** n = 3, k = 2, m = 3, time = \[2,5,8\], mul = \[1.0,1.5,0.75\]

**输出：** 14.50000

**解释：**

最佳策略如下：

- 第 0 和第 2 个人从阶段 0 出发渡河，时间为 `max(2, 8) × mul[0] = 8 × 1.00 = 8.00` 分钟。阶段前进 `floor(8.00) % 3 = 2` 步，下一个阶段为 `(0 + 2) % 3 = 2`。
- 第 0 个人从阶段 2 独自返回营地，返回时间为 `2 × mul[2] = 2 × 0.75 = 1.50` 分钟。阶段前进 `floor(1.50) % 3 = 1` 步，下一个阶段为 `(2 + 1) % 3 = 0`。
- 第 0 和第 1 个人从阶段 0 出发渡河，时间为 `max(2, 5) × mul[0] = 5 × 1.00 = 5.00` 分钟。阶段前进 `floor(5.00) % 3 = 2` 步，最终阶段为 `(0 + 2) % 3 = 2`。
- 所有人已经到达目的地，总时间为 `8.00 + 1.50 + 5.00 = 14.50` 分钟。

**示例 3：**

**输入：** n = 2, k = 1, m = 2, time = \[10,10\], mul = \[2.0,2.0\]

**输出：** -1.00000

**解释：**

- 由于船每次只能载一人，因此无法将两人全部渡河，总会有一人留在营地。因此答案为 `-1.00`。

**提示：**

- `1 <= n == time.length <= 12`
- `1 <= k <= 5`
- `1 <= m <= 5`
- `1 <= time[i] <= 100`
- `m == mul.length`
- `0.5 <= mul[i] <= 2.0`

## English Statement

You are given `n` individuals at a base camp who need to cross a river to reach a destination using a single boat. The boat can carry at most `k` people at a time. The trip is affected by environmental conditions that vary **cyclically** over `m` stages.

Each stage `j` has a speed multiplier `mul[j]`:

- If `mul[j] > 1`, the trip slows down.
- If `mul[j] < 1`, the trip speeds up.

Each individual `i` has a rowing strength represented by `time[i]`, the time (in minutes) it takes them to cross alone in neutral conditions.

**Rules:**

- A group `g` departing at stage `j` takes time equal to the **maximum** `time[i]` among its members, multiplied by `mul[j]` minutes to reach the destination.
- After the group crosses the river in time `d`, the stage advances by `floor(d) % m` steps.
- If individuals are left behind, one person must return with the boat. Let `r` be the index of the returning person, the return takes `time[r] × mul[current_stage]`, defined as `return_time`, and the stage advances by `floor(return_time) % m`.

Return the **minimum** total time required to transport all individuals. If it is not possible to transport all individuals to the destination, return `-1`.

**Example 1:**

**Input:** n = 1, k = 1, m = 2, time = \[5\], mul = \[1.0,1.3\]

**Output:** 5.00000

**Explanation:**

- Individual 0 departs from stage 0, so crossing time = `5 × 1.00 = 5.00` minutes.
- All team members are now at the destination. Thus, the total time taken is `5.00` minutes.

**Example 2:**

**Input:** n = 3, k = 2, m = 3, time = \[2,5,8\], mul = \[1.0,1.5,0.75\]

**Output:** 14.50000

**Explanation:**

The optimal strategy is:

- Send individuals 0 and 2 from the base camp to the destination from stage 0. The crossing time is `max(2, 8) × mul[0] = 8 × 1.00 = 8.00` minutes. The stage advances by `floor(8.00) % 3 = 2`, so the next stage is `(0 + 2) % 3 = 2`.
- Individual 0 returns alone from the destination to the base camp from stage 2. The return time is `2 × mul[2] = 2 × 0.75 = 1.50` minutes. The stage advances by `floor(1.50) % 3 = 1`, so the next stage is `(2 + 1) % 3 = 0`.
- Send individuals 0 and 1 from the base camp to the destination from stage 0. The crossing time is `max(2, 5) × mul[0] = 5 × 1.00 = 5.00` minutes. The stage advances by `floor(5.00) % 3 = 2`, so the final stage is `(0 + 2) % 3 = 2`.
- All team members are now at the destination. The total time taken is `8.00 + 1.50 + 5.00 = 14.50` minutes.

**Example 3:**

**Input:** n = 2, k = 1, m = 2, time = \[10,10\], mul = \[2.0,2.0\]

**Output:** -1.00000

**Explanation:**

- Since the boat can only carry one person at a time, it is impossible to transport both individuals as one must always return. Thus, the answer is `-1.00`.

**Constraints:**

- `1 <= n == time.length <= 12`
- `1 <= k <= 5`
- `1 <= m <= 5`
- `1 <= time[i] <= 100`
- `m == mul.length`
- `0.5 <= mul[i] <= 2.0`

## Hints

- Use dynamic programming.
- The states are `mask` of people left and `current_stage`.
- The states form a cycle.
- Consider the transitions as edges and the entire DP problem as a graph; all edge weights are positive.
- We can use Dijkstra's algorithm.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minTime(self, n: int, k: int, m: int, time: List[int], mul: List[float]) -> float:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    double minTime(int n, int k, int m, vector<int>& time, vector<double>& mul) {
        
    }
};
```
