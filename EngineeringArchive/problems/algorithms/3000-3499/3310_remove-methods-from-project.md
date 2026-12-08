---
id: "3310"
slug: "remove-methods-from-project"
difficulty: "Medium"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","graph"]
ac_rate: 58.24897818862447
likes: 37
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/remove-methods-from-project/"
leetcode_com_url: "https://leetcode.com/problems/remove-methods-from-project/"
---

# 3310. 移除可疑的方法 / Remove Methods From Project

## 中文题目

你正在维护一个项目，该项目有 `n` 个方法，编号从 `0` 到 `n - 1`。

给你两个整数 `n` 和 `k`，以及一个二维整数数组 `invocations`，其中 `invocations[i] = [ai, bi]` 表示方法 `ai` 调用了方法 `bi`。

已知如果方法 `k` 存在一个已知的 bug。那么方法 `k` 以及它直接或间接调用的任何方法都被视为 **可疑方法** ，我们需要从项目中移除这些方法。

只有当一组方法没有被这组之外的任何方法调用时，这组方法才能被移除。

返回一个数组，包含移除所有 **可疑方法** 后剩下的所有方法。你可以以任意顺序返回答案。如果无法移除 **所有** 可疑方法，则 **不** 移除任何方法。

**示例 1:**

**输入:** n = 4, k = 1, invocations = \[\[1,2\],\[0,1\],\[3,2\]\]

**输出:** \[0,1,2,3\]

**解释:**

![](https://assets.leetcode.com/uploads/2024/07/18/graph-2.png)

方法 2 和方法 1 是可疑方法，但它们分别直接被方法 3 和方法 0 调用。由于方法 3 和方法 0 不是可疑方法，我们无法移除任何方法，故返回所有方法。

**示例 2:**

**输入:** n = 5, k = 0, invocations = \[\[1,2\],\[0,2\],\[0,1\],\[3,4\]\]

**输出:** \[3,4\]

**解释:**

![](https://assets.leetcode.com/uploads/2024/07/18/graph-3.png)

方法 0、方法 1 和方法 2 是可疑方法，且没有被任何其他方法直接调用。我们可以移除它们。

**示例 3:**

**输入:** n = 3, k = 2, invocations = \[\[1,2\],\[0,1\],\[2,0\]\]

**输出:** \[\]

**解释:**

![](https://assets.leetcode.com/uploads/2024/07/20/graph.png)

所有方法都是可疑方法。我们可以移除它们。

**提示:**

- `1 <= n <= 105`
- `0 <= k <= n - 1`
- `0 <= invocations.length <= 2 * 105`
- `invocations[i] == [ai, bi]`
- `0 <= ai, bi <= n - 1`
- `ai != bi`
- `invocations[i] != invocations[j]`

## English Statement

You are maintaining a project that has `n` methods numbered from `0` to `n - 1`.

You are given two integers `n` and `k`, and a 2D integer array `invocations`, where `invocations[i] = [ai, bi]` indicates that method `ai` invokes method `bi`.

There is a known bug in method `k`. Method `k`, along with any method invoked by it, either **directly** or **indirectly**, are considered **suspicious** and we aim to remove them.

A group of methods can only be removed if no method **outside** the group invokes any methods **within** it.

Return an array containing all the remaining methods after removing all the **suspicious** methods. You may return the answer in *any order*. If it is not possible to remove **all** the suspicious methods, **none** should be removed.

**Example 1:**

**Input:** n = 4, k = 1, invocations = \[\[1,2\],\[0,1\],\[3,2\]\]

**Output:** \[0,1,2,3\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/07/18/graph-2.png)

Method 2 and method 1 are suspicious, but they are directly invoked by methods 3 and 0, which are not suspicious. We return all elements without removing anything.

**Example 2:**

**Input:** n = 5, k = 0, invocations = \[\[1,2\],\[0,2\],\[0,1\],\[3,4\]\]

**Output:** \[3,4\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/07/18/graph-3.png)

Methods 0, 1, and 2 are suspicious and they are not directly invoked by any other method. We can remove them.

**Example 3:**

**Input:** n = 3, k = 2, invocations = \[\[1,2\],\[0,1\],\[2,0\]\]

**Output:** \[\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/07/20/graph.png)

All methods are suspicious. We can remove them.

**Constraints:**

- `1 <= n <= 105`
- `0 <= k <= n - 1`
- `0 <= invocations.length <= 2 * 105`
- `invocations[i] == [ai, bi]`
- `0 <= ai, bi <= n - 1`
- `ai != bi`
- `invocations[i] != invocations[j]`

## Hints

- Use DFS from node `k`.
- Mark all the nodes visited from node `k`, and then check if they can be visited from the other nodes.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def remainingMethods(self, n: int, k: int, invocations: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> remainingMethods(int n, int k, vector<vector<int>>& invocations) {
        
    }
};
```
