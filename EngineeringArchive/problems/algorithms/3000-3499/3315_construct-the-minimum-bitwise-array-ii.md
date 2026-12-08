---
id: "3315"
slug: "construct-the-minimum-bitwise-array-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array"]
ac_rate: 77.2559543777256
likes: 26
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/construct-the-minimum-bitwise-array-ii/"
leetcode_com_url: "https://leetcode.com/problems/construct-the-minimum-bitwise-array-ii/"
---

# 3315. 构造最小位运算数组 II / Construct the Minimum Bitwise Array II

## 中文题目

给你一个长度为 `n` 的 质数 数组 `nums` 。你的任务是返回一个长度为 `n` 的数组 `ans` ，对于每个下标 `i` ，以下 **条件** 均成立：

- `ans[i] OR (ans[i] + 1) == nums[i]`

除此以外，你需要 **最小化** 结果数组里每一个 `ans[i]` 。

如果没法找到符合 **条件** 的 `ans[i]` ，那么 `ans[i] = -1` 。

**质数** 指的是一个大于 1 的自然数，且它只有 1 和自己两个因数。

**示例 1：**

**输入：**nums = \[2,3,5,7\]

**输出：**\[-1,1,4,3\]

**解释：**

- 对于 `i = 0` ，不存在 `ans[0]` 满足 `ans[0] OR (ans[0] + 1) = 2` ，所以 `ans[0] = -1` 。
- 对于 `i = 1` ，满足 `ans[1] OR (ans[1] + 1) = 3` 的最小 `ans[1]` 为 `1` ，因为 `1 OR (1 + 1) = 3` 。
- 对于 `i = 2` ，满足 `ans[2] OR (ans[2] + 1) = 5` 的最小 `ans[2]` 为 `4` ，因为 `4 OR (4 + 1) = 5` 。
- 对于 `i = 3` ，满足 `ans[3] OR (ans[3] + 1) = 7` 的最小 `ans[3]` 为 `3` ，因为 `3 OR (3 + 1) = 7` 。

**示例 2：**

**输入：**nums = \[11,13,31\]

**输出：**\[9,12,15\]

**解释：**

- 对于 `i = 0` ，满足 `ans[0] OR (ans[0] + 1) = 11` 的最小 `ans[0]` 为 `9` ，因为 `9 OR (9 + 1) = 11` 。
- 对于 `i = 1` ，满足 `ans[1] OR (ans[1] + 1) = 13` 的最小 `ans[1]` 为 `12` ，因为 `12 OR (12 + 1) = 13` 。
- 对于 `i = 2` ，满足 `ans[2] OR (ans[2] + 1) = 31` 的最小 `ans[2]` 为 `15` ，因为 `15 OR (15 + 1) = 31` 。

**提示：**

- `1 <= nums.length <= 100`
- `2 <= nums[i] <= 109`
- `nums[i]` 是一个质数。

## English Statement

You are given an array `nums` consisting of `n` prime integers.

You need to construct an array `ans` of length `n`, such that, for each index `i`, the bitwise `OR` of `ans[i]` and `ans[i] + 1` is equal to `nums[i]`, i.e. `ans[i] OR (ans[i] + 1) == nums[i]`.

Additionally, you must **minimize** each value of `ans[i]` in the resulting array.

If it is *not possible* to find such a value for `ans[i]` that satisfies the **condition**, then set `ans[i] = -1`.

**Example 1:**

**Input:** nums = \[2,3,5,7\]

**Output:** \[-1,1,4,3\]

**Explanation:**

- For `i = 0`, as there is no value for `ans[0]` that satisfies `ans[0] OR (ans[0] + 1) = 2`, so `ans[0] = -1`.
- For `i = 1`, the smallest `ans[1]` that satisfies `ans[1] OR (ans[1] + 1) = 3` is `1`, because `1 OR (1 + 1) = 3`.
- For `i = 2`, the smallest `ans[2]` that satisfies `ans[2] OR (ans[2] + 1) = 5` is `4`, because `4 OR (4 + 1) = 5`.
- For `i = 3`, the smallest `ans[3]` that satisfies `ans[3] OR (ans[3] + 1) = 7` is `3`, because `3 OR (3 + 1) = 7`.

**Example 2:**

**Input:** nums = \[11,13,31\]

**Output:** \[9,12,15\]

**Explanation:**

- For `i = 0`, the smallest `ans[0]` that satisfies `ans[0] OR (ans[0] + 1) = 11` is `9`, because `9 OR (9 + 1) = 11`.
- For `i = 1`, the smallest `ans[1]` that satisfies `ans[1] OR (ans[1] + 1) = 13` is `12`, because `12 OR (12 + 1) = 13`.
- For `i = 2`, the smallest `ans[2]` that satisfies `ans[2] OR (ans[2] + 1) = 31` is `15`, because `15 OR (15 + 1) = 31`.

**Constraints:**

- `1 <= nums.length <= 100`
- `2 <= nums[i] <= 109`
- `nums[i]` is a prime number.

## Hints

- Consider the binary representation of `nums[i]`.
- Answer is -1 for even `nums[i]`.
- Try unsetting a single bit from `nums[i]`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minBitwiseArray(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> minBitwiseArray(vector<int>& nums) {
        
    }
};
```
