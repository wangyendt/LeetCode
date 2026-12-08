---
id: "4116"
slug: "assign-umbrella-on-rainy-days"
difficulty: "Easy"
category: "Algorithms"
tags: []
ac_rate: 66.88888888888889
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/assign-umbrella-on-rainy-days/"
leetcode_com_url: "https://leetcode.com/problems/assign-umbrella-on-rainy-days/"
---

# 4116. 下雨天安排伞 / Assign Umbrella on Rainy Days

## 中文题目

给你一个长度为 `n` 的 **二进制数组** `rain`，其中 `rain[i] == 1` 表示第 `i` 天下雨，`rain[i] == 0` 表示第 `i` 天不下雨。

Alice 和 Bob 在这 `n` 天里共用 **一把伞**。在每一天 `i`：

- 对于 `0 <= i < n - 1`，如果 `rain[i] == rain[i + 1] == 1`，则 Alice 在第 `i` 天需要伞。
- 如果 `rain[i] == 1`，则 Bob 需要伞。
- 他们之中 **至多一人** 可以得到伞。
- 如果只有一个人需要伞，则由这个人得到伞。
- 如果 **两人** 都需要伞，则伞归目前为止得到伞次数 **较少** 的人。如果次数 **相同**，则伞归 Alice。
- 如果两人都不需要伞，则没有人得到伞。

一个人的计数只有在其得到伞的那一天才会 **增加**。初始时，两人的计数均为 0。

返回一个长度为 `n` 的字符串数组 `answer`，其中 `answer[i]` 为 `"Alice"`、`"Bob"` 或 `"None"`，表示第 `i` 天得到伞的人。

**二进制数组** 是只包含 0 和 1 的数组。

**示例 1：**

**输入：** rain = \[1,1,0,1,1\]

**输出：** \["Alice","Bob","None","Alice","Bob"\]

**解释：**

- 第 0 天：`rain[0] == 1` 且 `rain[1] == 1`，所以两人都需要伞。计数相同，所以 Alice 得到伞。
- 第 1 天：`rain[1] == 1`，所以 Bob 需要伞，但 `rain[2] == 0`，所以 Alice 不需要伞。因此 Bob 得到伞。
- 第 2 天：没有下雨，所以没有人得到伞。
- 第 3 天：`rain[3] == 1` 且 `rain[4] == 1`，所以两人都需要伞。计数均为 1，相同，所以 Alice 得到伞。
- 第 4 天：最后一天，所以只有 Bob 需要伞，由他得到伞。
- 因此，`answer = ["Alice", "Bob", "None", "Alice", "Bob"]`。

**示例 2：**

**输入：** rain = \[0,1,0,1\]

**输出：** \["None","Bob","None","Bob"\]

**解释：**

- 从未出现连续两天下雨的情况，所以 Alice 从不需要伞。
- Bob 在第 1 天和第 3 天得到伞，第 0 天和第 2 天没有人得到伞。
- 因此，`answer = ["None", "Bob", "None", "Bob"]`。

**提示：**

- `1 <= n == rain.length <= 100`
- `rain[i]` 为 0 或 1。

## English Statement

You are given a **binary array** `rain` of length `n`, where `rain[i] == 1` means it rains on day `i`, and `rain[i] == 0` means it does not.

Alice and Bob share a **single umbrella** over these `n` days. On each day `i`:

- Alice needs the umbrella on day `i` if `rain[i] == rain[i + 1] == 1` for `0 <= i < n - 1`.
- Bob needs the umbrella if `rain[i] == 1`.
- **At most one** of them can receive the umbrella.
- If only one person needs it, that person receives it.
- If **both** need it, it goes to whoever has received it **fewer** times so far. If they are **tied**, it goes to Alice.
- If neither needs it, no one receives it.

A person's count **increases** only on a day they receive the umbrella. Initially, both counts are 0.

Return a string array `answer` of length `n`, where `answer[i]` is `"Alice"`, `"Bob"`, or `"None"`, denoting who receives the umbrella on day `i`.

A **binary array** is an array that contains only 0 and 1.

**Example 1:**

**Input:** rain = \[1,1,0,1,1\]

**Output:** \["Alice","Bob","None","Alice","Bob"\]

**Explanation:**

- Day 0: `rain[0] == 1` and `rain[1] == 1`, so both need it. Counts are tied, so Alice receives it.
- Day 1: `rain[1] == 1`, so Bob needs it, but `rain[2] == 0`, so Alice does not need it. Therefore Bob receives it.
- Day 2: No rain, so no one receives it.
- Day 3: `rain[3] == 1` and `rain[4] == 1`, so both need it. Counts are tied at 1, so Alice receives it.
- Day 4: Last day, so only Bob needs it, and he receives it.
- Therefore, `answer = ["Alice", "Bob", "None", "Alice", "Bob"]`.

**Example 2:**

**Input:** rain = \[0,1,0,1\]

**Output:** \["None","Bob","None","Bob"\]

**Explanation:**

- It never rains on two consecutive days, so Alice never needs the umbrella.
- Bob receives it on days 1 and 3, and no one receives it on days 0 and 2.
- Therefore, `answer = ["None", "Bob", "None", "Bob"]`.

**Constraints:**

- `1 <= n == rain.length <= 100`
- `rain[i]` is either 0 or 1.

## Hints

- Simulate the days from left to right, keeping the number of times each person has received the umbrella.
- If it does not rain, neither person receives it. Otherwise, Bob needs it, and Alice also needs it only if the next day exists and is rainy.
- When both need it, compare their counts and give ties to Alice. Increment only the recipient's count.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def assignUmbrella(self, rain: list[int]) -> list[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> assignUmbrella(vector<int>& rain) {
        
    }
};
```
