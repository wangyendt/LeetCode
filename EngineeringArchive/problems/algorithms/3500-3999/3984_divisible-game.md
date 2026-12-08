---
id: "3984"
slug: "divisible-game"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","dynamic-programming","enumeration","number-theory"]
ac_rate: 49.57041464325738
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/divisible-game/"
leetcode_com_url: "https://leetcode.com/problems/divisible-game/"
---

# 3984. 可整除游戏 / Divisible Game

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`。

Alice 和 Bob 正在玩一个游戏。Alice 会选择：

- 一个整数 `k`，满足 `k > 1`。
- 两个整数 `l` 和 `r`，满足 `0 <= l <= r < n`。

初始时，Alice 和 Bob 的分数都为 0。

对于区间 `[l, r]`（包含两端）中的每个下标 `i`：

- 如果 `nums[i]` 能被 `k` 整除，则 Alice 的分数 **增加** `nums[i]`。
- 否则，Bob 的分数 **增加** `nums[i]`。

**分数差** 定义为 Alice 的分数 **减去** Bob 的分数。

Alice 希望 **最大化** 分数差。如果有多个 `k` 可以达到 **最大** 分数差，她会选择其中 **最小** 的 `k`。

返回 **最大** 分数差与所选 `k` 的 **乘积** 。由于结果可能很大，请返回其对 `109 + 7` 取余数后的结果。

**示例 1：**

**输入：** nums = \[1,4,6,8\]

**输出：** 36

**解释：**

- Alice 可以选择 `k = 2`、`l = 1` 和 `r = 3`。
- `nums[1..3]` 中的所有值都能被 2 整除，因此 Alice 的分数为 `4 + 6 + 8 = 18`，Bob 的分数为 0。
- 分数差为 18，这是可能达到的最大值。在所有能达到该分数差的 `k` 中，最小的是 2。
- 因此，答案为 `18 * 2 = 36`。

**示例 2：**

**输入：** nums = \[2,1,2\]

**输出：** 6

**解释：**

- Alice 可以选择 `k = 2`、`l = 0` 和 `r = 2`。
- `nums[0]` 和 `nums[2]` 能被 2 整除，因此 Alice 的分数为 `2 + 2 = 4`。`nums[1]` 不能被 2 整除，因此 Bob 的分数为 1。
- 分数差为 `4 - 1 = 3`，这是可能达到的最大值。在所有能达到该分数差的 `k` 中，最小的是 2。
- 因此，答案为 `3 * 2 = 6`。

**示例 3：**

**输入：** nums = \[1\]

**输出：** 1000000005

**解释：**

- Alice 必须选择某个 `k > 1`。最小可选值为 `k = 2`。
- 由于 `nums[0]` 不能被 2 整除，Alice 的分数为 0，而 Bob 的分数为 1。
- 分数差为 -1，这是可能达到的最大值。
- 因此，答案为 `-1 * 2 = -2`。对 `109 + 7` 取余数后等于 1000000005。

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 106`

## English Statement

You are given an integer array `nums` of length `n`.

Alice and Bob are playing a game. Alice chooses:

- An integer `k` such that `k > 1`.
- Two integers `l` and `r` such that `0 <= l <= r < n`.

Initially, both Alice's and Bob's scores are 0.

For each index `i` in the range `[l, r]` (inclusive):

- If `nums[i]` is divisible by `k`, Alice's score **increases** by `nums[i]`.
- Otherwise, Bob's score **increases** by `nums[i]`.

The **score difference** is Alice's score **minus** Bob's score.

Alice wants to **maximize** the score difference. If there are multiple values of `k` that achieve the **maximum** score difference, she chooses the **smallest** such `k`.

Return the **product** of the **maximum** score difference and the chosen value of `k`. Since the result can be large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** nums = \[1,4,6,8\]

**Output:** 36

**Explanation:**

- Alice can choose `k = 2`, `l = 1`, and `r = 3`.
- All values in `nums[1..3]` are divisible by 2, so Alice's score is `4 + 6 + 8 = 18`, while Bob's score is 0.
- The score difference is 18, which is the maximum possible. Among all values of `k` that achieve this score difference, the smallest is 2.
- Therefore, the answer is `18 * 2 = 36`.

**Example 2:**

**Input:** nums = \[2,1,2\]

**Output:** 6

**Explanation:**

- Alice can choose `k = 2`, `l = 0`, and `r = 2`.
- The values `nums[0]` and `nums[2]` are divisible by 2, so Alice's score is `2 + 2 = 4`. The value `nums[1]` is not divisible by 2, so Bob's score is 1.
- The score difference is `4 - 1 = 3`, which is the maximum possible. Among all values of `k` that achieve this score difference, the smallest is 2.
- Therefore, the answer is `3 * 2 = 6`.

**Example 3:**

**Input:** nums = \[1\]

**Output:** 1000000005

**Explanation:**

- Alice must choose some `k > 1`. The smallest possible choice is `k = 2`.
- Since `nums[0]` is not divisible by 2, Alice's score is 0, while Bob's score is 1.
- The score difference is -1, which is the maximum possible.
- Therefore, the answer is `-1 * 2 = -2`. Modulo `109 + 7`, this equals 1000000005.

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 106`

## Hints

- For a fixed `k`, transform each `nums[i]` into `nums[i]` if it is divisible by `k`, and into `-nums[i]` otherwise.
- After this transformation, the best range `[l, r]` is the maximum subarray sum of the transformed array.
- It is enough to check values of `k` that divide at least one element of `nums`. Also handle `k = 2` for cases where no element is divisible by any chosen `k`.
- Enumerate all divisors greater than one from the elements of `nums`, and run Kadane's algorithm for each candidate `k`.
- When comparing candidates, maximize the score difference first, then choose the smaller `k` in case of a tie.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def divisibleGame(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int divisibleGame(vector<int>& nums) {
        
    }
};
```
