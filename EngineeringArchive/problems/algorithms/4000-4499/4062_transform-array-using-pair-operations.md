---
id: "4062"
slug: "transform-array-using-pair-operations"
difficulty: "Medium"
category: "Algorithms"
tags: ["brainteaser","array"]
ac_rate: 68.68764389869531
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/transform-array-using-pair-operations/"
leetcode_com_url: "https://leetcode.com/problems/transform-array-using-pair-operations/"
---

# 4062. 成对操作转化数组 / Transform Array Using Pair Operations

## 中文题目

给你两个整数数组 `source` 和 `target`。

在一次 **操作** 中，你可以选择 `source` 中两个 **不同** 的下标 `i` 和 `j`，以及任何整数 `delta`。然后按如下方式更新 `source`：

- `source[i] = source[i] + source[j] - delta`
- `source[j] = delta`

如果在执行该操作 **任意** 次（包括零次）后能够使 `source` 等于 `target`，则返回 `true`。否则，返回 `false`。

**示例 1：**

**输入：** source = \[1,2,3\], target = \[0,2,4\]

**输出：** true

**解释：**

- 选择下标 `i = 0` 和 `j = 2`，并设置 `delta = 4`。
- 操作前，`source[0] = 1` 且 `source[2] = 3`。
- 操作后，

  - `source[0] = 1 + 3 - 4 = 0`
  - `source[2] = 4`
- 因此，`source` 变为 `[0, 2, 4]`，这与 `target` 相等。
- 因此，答案为 `true`。

**示例 2：**

**输入：** source = \[-5,-5\], target = \[-15,5\]

**输出：** true

**解释：**

- 选择下标 `i = 1` 和 `j = 0`，并设置 `delta = -15`。
- 操作前，`source[1] = -5` 且 `source[0] = -5`。
- 操作后，

  - `source[1] = -5 + (-5) - (-15) = 5`
  - `source[0] = -15`
- 因此，`source` 变为 `[-15, 5]`，这与 `target` 相等。
- 因此，答案为 `true`。

**示例 3：**

**输入：** source = \[1,2,1\], target = \[0,2,5\]

**输出：** false

**解释：**

可以证明，无论执行什么操作，都无法使 `source` 等于 `target`。因此，答案为 `false`。

**提示：**

- `2 <= source.length == target.length <= 105`
- `-109 <= source[i], target[i] <= 109`

## English Statement

You are given two integer arrays `source` and `target`.

In one **operation**, you may choose two **distinct** indices `i` and `j` in `source`, along with any integer `delta`. Then update `source` as follows:

- `source[i] = source[i] + source[j] - delta`
- `source[j] = delta`

Return `true` if it is possible to make `source` equal to `target` after performing the operation **any** (including zero) number of times. Otherwise, return `false`.

**Example 1:**

**Input:** source = \[1,2,3\], target = \[0,2,4\]

**Output:** true

**Explanation:**

- Choose indices `i = 0` and `j = 2`, and set `delta = 4`.
- Before operation, `source[0] = 1` and `source[2] = 3`.
- After the operation,

  - `source[0] = 1 + 3 - 4 = 0`
  - `source[2] = 4`
- Hence, `source` becomes `[0, 2, 4]`, which is equal to `target`.
- Therefore, the answer is `true`.

**Example 2:**

**Input:** source = \[-5,-5\], target = \[-15,5\]

**Output:** true

**Explanation:**

- Choose indices `i = 1` and `j = 0`, and set `delta = -15`.
- Before operation, `source[1] = -5` and `source[0] = -5`.
- After the operation,

  - `source[1] = -5 + (-5) - (-15) = 5`
  - `source[0] = -15`
- Hence, `source` becomes `[-15, 5]`, which is equal to `target`.
- Therefore, the answer is `true`.

**Example 3:**

**Input:** source = \[1,2,1\], target = \[0,2,5\]

**Output:** false

**Explanation:**

It can be shown that no matter what operations are performed, `source` can never be made equal to `target`. Therefore, the answer is `false`.

**Constraints:**

- `2 <= source.length == target.length <= 105`
- `-109 <= source[i], target[i] <= 109`

## Hints

- Notice that an operation preserves the sum of `source`.
- If both arrays have the same sum, keep one index as an anchor and use it to set every other element to its target value. What must the anchor's final value be?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def canTransform(self, source: list[int], target: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canTransform(vector<int>& source, vector<int>& target) {
        
    }
};
```
