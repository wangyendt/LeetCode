---
id: "4122"
slug: "earliest-signal-activation-times"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 50.91445427728613
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/earliest-signal-activation-times/"
leetcode_com_url: "https://leetcode.com/problems/earliest-signal-activation-times/"
---

# 4122. 信号激活的最早时刻 / Earliest Signal Activation Times

## 中文题目

给你一个整数 `n` 和一张包含 `n` 个节点的 **有向** 图，节点编号从 0 到 `n - 1`。该图用二维数组 `edges` 表示，其中 `edges[i] = [ui, vi, delayi]` 表示一条从节点 `ui` 指向节点 `vi` 的边，信号沿这条边传播需要 `delayi` 个时间单位。

如果存在一条从节点 `u` 指向节点 `v` 的边，则称节点 `u` 是节点 `v` 的一个 **入邻居**。

节点 0 在时刻 0 处于 **激活** 状态，其余节点初始时均未激活。

当一个节点在时刻 `t` 激活时，它会 **立即** 沿每条 **出边** 各发送一个信号。节点一旦激活，就会保持激活状态，不会再次发送这些信号。沿一条延迟为 `d` 的边发送的信号会在时刻 `t + d` 到达。

另给你一个长度为 `n` 的整数数组 `requiredSignals`，其中 `requiredSignals[i]` 表示节点 `i` 在激活之前 **必须** 从多少个 **不同的入邻居** 收到信号。

对于尚未激活的节点 `i`，它会在收到来自 **至少** `requiredSignals[i]` 个 **不同的入邻居** 的信号的 **最早** 时刻 `t` 激活。

返回一个长度为 `n` 的数组 `ans`，其中 `ans[i]` 是节点 `i` 激活的 **最早** 时刻。如果节点 `i` **永远不会** 激活，则 `ans[i]` 应为 -1。

**注意：** `requiredSignals[0]` 的值不影响结果，因为节点 0 在时刻 0 就已激活，并在该时刻沿出边发送信号。

**示例 1：**

**输入：** n = 3, edges = \[\[0,1,1\],\[0,2,1\]\], requiredSignals = \[1,1,2\]

**输出：** \[0,1,-1\]

**解释：**

- 节点 0 在时刻 0 处于激活状态，向节点 1 和节点 2 发送信号。
- 在时刻 1，两个信号均已到达。节点 1 收到了所需的 1 个信号，因此激活。
- 节点 2 需要收到来自 2 个不同入邻居的信号，但它只有一个入邻居，因此永远不会激活。
- 因此，`ans = [0, 1, -1]`。

**示例 2：**

**输入：** n = 4, edges = \[\[0,1,1\],\[0,2,1\],\[1,3,2\],\[2,3,2\]\], requiredSignals = \[3,1,1,2\]

**输出：** \[0,1,1,3\]

**解释：**

- 尽管 `requiredSignals[0] = 3`，节点 0 在时刻 0 仍处于激活状态，并向节点 1 和节点 2 发送信号。
- 在时刻 1，节点 1 和节点 2 各自收到所需的 1 个信号并激活，随后各自立即向节点 3 发送一个信号。
- 两个信号都在时刻 `1 + 2 = 3` 到达节点 3。它们来自两个不同的入邻居，因此节点 3 在时刻 3 激活。
- 因此，`ans = [0, 1, 1, 3]`。

**示例 3：**

**输入：** n = 4, edges = \[\[0,1,2\],\[1,2,3\],\[0,2,5\],\[2,3,1\]\], requiredSignals = \[3,1,2,1\]

**输出：** \[0,2,5,6\]

**解释：**

- 节点 0 在时刻 0 处于激活状态，向节点 1 和节点 2 发送信号。
- 节点 1 在时刻 2 收到信号，随即激活并向节点 2 发送一个信号。
- 在时刻 5，节点 2 收到来自节点 0 和节点 1 的信号，其中来自节点 1 的信号到达时刻为 `2 + 3 = 5`。节点 2 已收到来自 2 个不同入邻居的信号，满足激活条件，于是激活并向节点 3 发送一个信号。
- 节点 3 在时刻 `5 + 1 = 6` 收到该信号并激活。
- 因此，`ans = [0, 2, 5, 6]`。

**示例 4：**

**输入：** n = 4, edges = \[\[0,1,2\],\[1,0,1\],\[1,2,1\],\[2,3,1\],\[3,2,1\]\], requiredSignals = \[3,1,2,1\]

**输出：** \[0,2,-1,-1\]

**解释：**

- 节点 0 在时刻 0 处于激活状态，向节点 1 发送一个信号。
- 节点 1 在时刻 2 激活，并向节点 0 和节点 2 发送信号。这两个信号都在时刻 3 到达。
- 节点 0 已经激活，因此收到另一个信号后不会再次发送信号。
- 节点 2 必须收到节点 1 和节点 3 各自发出的信号，但它只收到了节点 1 发出的信号。节点 3 正在等待来自节点 2 的信号，因此节点 2 和节点 3 都不会激活。
- 因此，`ans = [0, 2, -1, -1]`。

**提示：**

- `2 <= n == requiredSignals.length <= 105`
- `0 <= edges.length <= 105`
- `edges[i] = [ui, vi, delayi]`
- `0 <= ui, vi <= n - 1`
- `ui != vi`
- `1 <= delayi <= 109`
- 从任意节点 `ui` 到任意节点 `vi` 至多有一条有向边。
- `1 <= requiredSignals[i] <= n - 1`

## English Statement

You are given an integer `n` and a **directed** graph with `n` nodes labeled from 0 to `n - 1`. The graph is represented by a 2D array `edges`, where `edges[i] = [ui, vi, delayi]` indicates an edge from node `ui` to `vi` along which a signal takes `delayi` units of time to arrive.

Node `u` is an **incoming neighbor** of node `v` if there is an edge from `u` to `v`.

Node 0 is **active** at time 0, and all other nodes are initially inactive.

When a node becomes active at time `t`, it **immediately** sends one signal along each of its **outgoing** edges. Once active, a node remains active and does not send its signals again. A signal sent along an edge with delay `d` arrives at time `t + d`.

You are also given an integer array `requiredSignals` of length `n`, where `requiredSignals[i]` is the number of **distinct incoming** neighbors of node `i` from which a signal **must** arrive before node `i` can activate.

An inactive node `i` becomes active at the **earliest** time `t` at which signals have arrived from **at least** `requiredSignals[i]` **distinct incoming** neighbors.

Return an array `ans` of length `n` where `ans[i]` is the **earliest** time node `i` becomes active. If node `i` **never** becomes active, `ans[i]` should be -1.

**Note:** The value of `requiredSignals[0]` is irrelevant, since node 0 is active at time 0 and sends its outgoing signals at that time.

**Example 1:**

**Input:** n = 3, edges = \[\[0,1,1\],\[0,2,1\]\], requiredSignals = \[1,1,2\]

**Output:** \[0,1,-1\]

**Explanation:**

- Node 0 is active at time 0 and sends signals to nodes 1 and 2.
- At time 1, both signals arrive. Node 1 has received its required 1 signal, so it activates.
- Node 2 requires signals from 2 distinct incoming neighbors, but it has only one incoming neighbor. It never activates.
- Therefore, `ans = [0, 1, -1]`.

**Example 2:**

**Input:** n = 4, edges = \[\[0,1,1\],\[0,2,1\],\[1,3,2\],\[2,3,2\]\], requiredSignals = \[3,1,1,2\]

**Output:** \[0,1,1,3\]

**Explanation:**

- Node 0 is active at time 0, regardless of `requiredSignals[0] = 3`, and sends signals to nodes 1 and 2.
- At time 1, nodes 1 and 2 each receive their required 1 signal and activate. Each immediately sends a signal to node 3.
- Both signals reach node 3 at time `1 + 2 = 3`. They come from two distinct incoming neighbors, so node 3 activates at time 3.
- Therefore, `ans = [0, 1, 1, 3]`.

**Example 3:**

**Input:** n = 4, edges = \[\[0,1,2\],\[1,2,3\],\[0,2,5\],\[2,3,1\]\], requiredSignals = \[3,1,2,1\]

**Output:** \[0,2,5,6\]

**Explanation:**

- Node 0 is active at time 0 and sends signals to nodes 1 and 2.
- Node 1 receives its signal at time 2, activates, and sends a signal to node 2.
- At time 5, node 2 receives the signal from node 0 and the signal from node 1, whose arrival time is `2 + 3 = 5`. Its requirement of 2 distinct incoming neighbors is met, so it activates and sends a signal to node 3.
- Node 3 receives that signal at time `5 + 1 = 6` and activates.
- Therefore, `ans = [0, 2, 5, 6]`.

**Example 4:**

**Input:** n = 4, edges = \[\[0,1,2\],\[1,0,1\],\[1,2,1\],\[2,3,1\],\[3,2,1\]\], requiredSignals = \[3,1,2,1\]

**Output:** \[0,2,-1,-1\]

**Explanation:**

- Node 0 is active at time 0 and sends a signal to node 1.
- Node 1 activates at time 2 and sends signals to nodes 0 and 2, which arrive at time 3.
- Node 0 is already active, so receiving another signal does not cause it to send its signals again.
- Node 2 requires signals from both nodes 1 and 3. It receives only the signal from node 1. Node 3 is waiting for a signal from node 2, so neither node activates.
- Therefore, `ans = [0, 2, -1, -1]`.

**Constraints:**

- `2 <= n == requiredSignals.length <= 105`
- `0 <= edges.length <= 105`
- `edges[i] = [ui, vi, delayi]`
- `0 <= ui, vi <= n - 1`
- `ui != vi`
- `1 <= delayi <= 109`
- There is at most one directed edge from any node `ui` to any node `vi`.
- `1 <= requiredSignals[i] <= n - 1`

## Hints

- Simulate signal arrivals in chronological order rather than advancing time one unit at a time.
- Use a min-heap of arrival events `(time, destination)`. Activate node 0 at time 0 and insert the arrivals along its outgoing edges.
- For each inactive node, count the signals that have arrived. Each incoming neighbor contributes at most once because it activates only once and parallel directed edges are forbidden.
- When a node receives its required number of signals, activate it at the current event time and insert all of its outgoing arrivals. Ignore later arrivals to an already active node.
- Nodes still inactive when the heap becomes empty have answer -1. Each edge generates at most one event; use 64-bit integers for arrival times.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def earliestActivationTimes(self, n: int, edges: list[list[int]], requiredSignals: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<long long> earliestActivationTimes(int n, vector<vector<int>>& edges, vector<int>& requiredSignals) {
        
    }
};
```
