---
id: "4098"
slug: "minimize-the-maximum-value-of-gcd-connected-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","math","number-theory"]
ac_rate: 24.804956402019275
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimize-the-maximum-value-of-gcd-connected-array/"
leetcode_com_url: "https://leetcode.com/problems/minimize-the-maximum-value-of-gcd-connected-array/"
---

# 4098. 最小化 GCD 连通数组的最大值 / Minimize the Maximum Value of GCD-Connected Array

## 中文题目

给你三个整数 `n`、`index` 和 `value`。

如果长度为 `n` 的整数数组 `nums` 满足以下条件，则称其为 **GCD 连通数组**：

- 对于 `0 <= i <= n - 1`，有 `nums[i] > 0`。
- 对于 `0 <= i <= n - 2`，有 `nums[i] < nums[i + 1]`。
- `nums[index] = value`。
- 对于 `0 <= i <= n - 2`，有 `gcd(nums[i], nums[i + 1]) > 1`。

在所有 GCD 连通数组 `nums` 中，返回最大元素 `nums[n - 1]` 可能的**最小值**。如果不存在这样的数组，返回 -1。

其中，`gcd(a, b)` 表示 `a` 和 `b` 的**最大公约数**。

**示例 1：**

**输入：** n = 4, index = 2, value = 8

**输出：** 10

**解释：**

- 由于 `nums[2] = 8`，GCD 连通数组的形式为：`nums = [?, ?, 8, ?]`。
- 由于 `nums[3] > 8` 且 `gcd(8, 9) = 1`，所有合法的 GCD 连通数组都必须满足 `nums[3] >= 10`。
- 一个满足所有条件的最优数组是 `[2, 4, 8, 10]`。
- 因此，`nums[3]` 可能的最小值为 10。

**示例 2：**

**输入：** n = 2, index = 1, value = 3

**输出：** -1

**解释：**

- 由于 `nums[1] = 3`，GCD 连通数组的形式为：`nums = [?, 3]`。
- 由于需要满足 `0 < nums[0] < nums[1] = 3`，只有两个可能的数组：`[1, 3]` 和 `[2, 3]`。它们都不满足 `gcd(nums[0], nums[1]) > 1`。
- 因此，不存在合法的 GCD 连通数组，答案为 -1。

**示例 3：**

**输入：** n = 2, index = 0, value = 3

**输出：** 6

**解释：**

- 由于 `nums[0] = 3`，GCD 连通数组的形式为：`nums = [3, ?]`。
- 由于 `nums[1] > 3` 且 `gcd(3, 4) = gcd(3, 5) = 1`，所有合法的 GCD 连通数组都必须满足 `nums[1] >= 6`。
- 一个最优数组是 `[3, 6]`。
- 因此，`nums[1]` 可能的最小值为 6。

**提示：**

- `2 <= n <= 109`
- `1 <= value <= 109`
- `0 <= index <= n - 1`

## English Statement

You are given three integers `n`, `index`, and `value`.

An integer array `nums` of length `n` is called **GCD-Connected** if:

- `nums[i] > 0` for `0 <= i <= n - 1`.
- `nums[i] < nums[i + 1]` for `0 <= i <= n - 2`.
- `nums[index] = value`.
- `gcd(nums[i], nums[i + 1]) > 1` for `0 <= i <= n - 2`.

Return the **minimum** possible maximum value, `nums[n - 1]`, among all GCD-Connected arrays `nums`. If no such array exists, return -1.

**Example 1:**

**Input:** n = 4, index = 2, value = 8

**Output:** 10

**Explanation:**

- The GCD-Connected array will look like: ​​​​​​​`nums = [?, ?, 8, ?]` since `nums[2] = 8`.
- Since `nums[3] > 8` and `gcd(8, 9) = 1`, every valid GCD-Connected array must have `nums[3] >= 10`.
- One optimal array satisfying all conditions is `[2, 4, 8, 10]`.
- Thus, the minimum possible value of `nums[3]` is 10.

**Example 2:**

**Input:** n = 2, index = 1, value = 3

**Output:** -1

**Explanation:**

- The GCD-Connected array will look like: `nums = [?, 3]` since `nums[1] = 3`.
- Since we need `0 < nums[0] < nums[1] = 3`, there are only two possible arrays: `[1, 3]` and `[2, 3]`. Neither of them satisfies `gcd(nums[0], nums[1]) > 1`.
- Therefore, no valid GCD-Connected array exists, and the answer is -1.

**Example 3:**

**Input:** n = 2, index = 0, value = 3

**Output:** 6

**Explanation:**

- The GCD-Connected array will look like: `nums = [3, ?]` since `nums[0] = 3`.
- Since `nums[1] > 3` and `gcd(3, 4) = gcd(3, 5) = 1`, every valid GCD-Connected array must have `nums[1] >= 6`.
- One optimal array is `[3, 6]`.
- Thus, the minimum possible value of `nums[1]` is 6.

**Constraints:**

- `2 <= n <= 109`
- `1 <= value <= 109`
- `0 <= index <= n - 1`

## Hints

- If `value == 1`, no valid array exists. Otherwise, let `p` be the smallest prime factor of `value`. Any predecessor of `value` is at most `value - p`, and any successor is at least `value + p`. Both expressions are even.
- Consecutive valid elements differ by at least two, and the first element must be at least two. Thus, the left side is feasible exactly when `value - p >= 2 * index`; positive even numbers achieve this bound.
- Let `t = n - index - 1`. If `t == 0`, the answer is `value`. Otherwise, use `value + p` followed by even numbers increasing by two, giving `value + p + 2 * (t - 1)`. Use 64-bit arithmetic.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumMaxValue(self, n: int, index: int, value: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minimumMaxValue(int n, int index, int value) {
        
    }
};
```
