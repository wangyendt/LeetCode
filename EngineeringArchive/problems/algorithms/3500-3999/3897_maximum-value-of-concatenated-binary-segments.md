---
id: "3897"
slug: "maximum-value-of-concatenated-binary-segments"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","sorting"]
ac_rate: 39.43270300333704
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-value-of-concatenated-binary-segments/"
leetcode_com_url: "https://leetcode.com/problems/maximum-value-of-concatenated-binary-segments/"
---

# 3897. 连接二进制片段得到的最大值 / Maximum Value of Concatenated Binary Segments

## 中文题目

给你两个整数数组 `nums1` 和 `nums0`，每个数组的大小均为 `n`。

- `nums1[i]` 表示第 `i` 个片段中 `'1'` 的数量。
- `nums0[i]` 表示第 `i` 个片段中 `'0'` 的数量。

对于每个下标 `i`，构造一个由以下组成的二进制片段：

- `nums1[i]` 个 `'1'`，后跟
- `nums0[i]` 个 `'0'`。

你可以以任何方式 **重新排列** 这些 **片段** 的先后顺序。重新排列后，将所有片段 **连接** 起来形成一个单一的二进制字符串。

返回连接后的二进制字符串可能表示的 **最大** 整数值。

由于结果可能非常大，请返回对 `109 + 7` **取余** 后的结果。

**示例 1：**

**输入：** nums1 = \[1,2\], nums0 = \[1,0\]

**输出：** 14

**解释：**

- 在下标 0 处，`nums1[0] = 1` 且 `nums0[0] = 1`，因此形成的片段为 `"10"`。
- 在下标 1 处，`nums1[1] = 2` 且 `nums0[1] = 0`，因此形成的片段为 `"11"`。
- 将片段重新排序为 `"11"` 后跟 `"10"`，生成二进制字符串 `"1110"`。
- 二进制数 `"1110"` 的值为 14，这是可能的最大值。

**示例 2：**

**输入：** nums1 = \[3,1\], nums0 = \[0,3\]

**输出：** 120

**解释：**

- 在下标 0 处，`nums1[0] = 3` 且 `nums0[0] = 0`，因此形成的片段为 `"111"`。
- 在下标 1 处，`nums1[1] = 1` 且 `nums0[1] = 3`，因此形成的片段为 `"1000"`。
- 将片段重新排序为 `"111"` 后跟 `"1000"`，生成二进制字符串 `"1111000"`。
- 二进制数 `"1111000"` 的值为 120，这是可能的最大值。

**提示：**

- `1 <= n == nums1.length == nums0.length <= 105`
- `0 <= nums1[i], nums0[i] <= 104`
- `nums1[i] + nums0[i] > 0`
- `nums1` 和 `nums0` 中所有元素的总和不超过 2 \* 10<sup>5</sup>。

## English Statement

You are given two integer arrays `nums1` and `nums0`, each of size `n`.

- `nums1[i]` represents the number of `'1'`s in the `ith` segment.
- `nums0[i]` represents the number of `'0'`s in the `ith` segment.

For each index `i`, construct a binary segment consisting of:

- `nums1[i]` occurrences of `'1'` followed by
- `nums0[i]` occurrences of `'0'`.

You may **rearrange** the order of these **segments** in any way. After rearranging, **concatenate** all segments to form a single binary string.

Return the **maximum** possible integer value of the concatenated binary string.

Since the result can be very large, return the answer **modulo** `109 + 7`.

**Example 1:**

**Input:** nums1 = \[1,2\], nums0 = \[1,0\]

**Output:** 14

**Explanation:**

- At index 0, `nums1[0] = 1` and `nums0[0] = 1`, so the segment formed is `"10"`.
- At index 1, `nums1[1] = 2` and `nums0[1] = 0`, so the segment formed is `"11"`.
- Reordering the segments as `"11"` followed by `"10"` produces the binary string `"1110"`.
- The binary number `"1110"` has value 14 which is the maximum possible value.

**Example 2:**

**Input:** nums1 = \[3,1\], nums0 = \[0,3\]

**Output:** 120

**Explanation:**

- At index 0, `nums1[0] = 3` and `nums0[0] = 0`, so the segment formed is `"111"`.
- At index 1, `nums1[1] = 1` and `nums0[1] = 3`, so the segment formed is `"1000"`.
- Reordering the segments as `"111"` followed by `"1000"` produces the binary string `"1111000"`.
- The binary number `"1111000"` has value 120 which is the maximum possible value.

**Constraints:**

- `1 <= n == nums1.length == nums0.length <= 105`
- `0 <= nums1[i], nums0[i] <= 104`
- `nums1[i] + nums0[i] > 0`
- The total sum of all elements in `nums1` and `nums0` does not exceed 2 \* 10<sup>5</sup>.

## Hints

- It is optimal for the segments with more leading ones to come first.
- Sort the segments by the number of ones in their prefix (in descending order).
- Start with segments that contain the most ones first.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxValue(self, nums1: list[int], nums0: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxValue(vector<int>& nums1, vector<int>& nums0) {
        
    }
};
```
