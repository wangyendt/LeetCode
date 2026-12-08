---
id: "3971"
slug: "maximum-total-value"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","math","binary-search"]
ac_rate: 58.81815412732257
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-total-value/"
leetcode_com_url: "https://leetcode.com/problems/maximum-total-value/"
---

# 3971. 最大总价值 / Maximum Total Value

## 中文题目

给你两个整数数组 `value` 和 `decay`，以及一个整数 `m`。

- `value[i]` 表示下标 `i` 的初始价值。
- `decay[i]` 表示每次选择下标 `i` 后，该下标的价值会减少的数值。

你可以多次 **选择** 任意下标。所有下标的总选择次数不得超过 `m`。

如果重复选择下标 `i`，第 `t` 次（从 1 开始计数）获得的价值为 `value[i] - decay[i] * (t - 1)`。

返回你能够获得的 **最大** 总价值。由于答案可能很大，请返回其对 `109 + 7` 取模后的结果。

**示例 1：**

**输入：** value = \[6,5,4\], decay = \[2,1,1\], m = 4

**输出：** 19

**解释：**

一种最优选择序列如下：

- 选择下标 0，获得的价值为 6。
- 选择下标 1，获得的价值为 5。
- 选择下标 2，获得的价值为 4。
- 再次选择下标 0，获得的价值为 `6 - 2 = 4`。

总价值为 `6 + 5 + 4 + 4 = 19`。在至多 4 次选择中，没有其他选择序列能获得更高的总价值。

**示例 2：**

**输入：** value = \[7,2,2\], decay = \[3,2,1\], m = 2

**输出：** 11

**解释：**

一种最优选择序列如下：

- 选择下标 0，获得的价值为 7。
- 再次选择下标 0，获得的价值为 `7 - 3 = 4`。

总价值为 `7 + 4 = 11`。

**示例 3：**

**输入：** value = \[4,3\], decay = \[5,4\], m = 5

**输出：** 7

**解释：**

一种最优选择序列如下：

- 选择下标 0，获得的价值为 4。
- 选择下标 1，获得的价值为 3。

总价值为 `4 + 3 = 7`。

**提示：**

- `1 <= value.length == decay.length <= 105`
- `1 <= value[i], decay[i] <= 109`
- `1 <= m <= 109`

## English Statement

You are given two integer arrays `value` and `decay`, and an integer `m`.

- `value[i]` represents the initial value at index `i`.
- `decay[i]` represents how much the value decreases after each selection of index `i`.

You may select any index **multiple** times. The total number of selections across all indices must not exceed `m`.

If you select index `i` for the `tth` time, where `t` is 1-indexed, the value gained is `value[i] - decay[i] * (t - 1)`.

Return the **maximum** total value you can obtain. Since the answer may be large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** value = \[6,5,4\], decay = \[2,1,1\], m = 4

**Output:** 19

**Explanation:**

One optimal sequence of selections is as follows:

- By selecting index 0, the value gained is 6.
- By selecting index 1, the value gained is 5.
- By selecting index 2, the value gained is 4.
- By selecting index 0 again, the value gained is `6 - 2 = 4`.

The total value is `6 + 5 + 4 + 4 = 19`. No other sequence of at most 4 selections gives a higher total value.

**Example 2:**

**Input:** value = \[7,2,2\], decay = \[3,2,1\], m = 2

**Output:** 11

**Explanation:**

One optimal sequence of selections is as follows:

- By selecting index 0, the value gained is 7.
- By selecting index 0 again, the value gained is `7 - 3 = 4`.

The total value is `7 + 4 = 11`.

**Example 3:**

**Input:** value = \[4,3\], decay = \[5,4\], m = 5

**Output:** 7

**Explanation:**

One optimal sequence of selections is as follows:

- By selecting index 0, the value gained is 4.
- By selecting index 1, the value gained is 3.

The total value is `4 + 3 = 7`.

**Constraints:**

- `1 <= value.length == decay.length <= 105`
- `1 <= value[i], decay[i] <= 109​​​​​​​`
- `1 <= m <= 109`

## Hints

- For each index, the gained values form a decreasing arithmetic sequence: `value[i]`, `value[i] - decay[i]`, `value[i] - 2 * decay[i]`, and so on.
- Since you may use fewer than `m` selections, never take a non-positive gain.
- Binary search the minimum gain threshold that should be included among the selected values.
- For a fixed threshold `g`, compute how many terms in each arithmetic sequence are at least `g`, and also compute their sum using the arithmetic progression formula.
- If more than `m` terms are counted at the final threshold, subtract the extra copies of that threshold value.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxTotalValue(self, value: list[int], decay: list[int], m: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxTotalValue(vector<int>& value, vector<int>& decay, int m) {
        
    }
};
```
