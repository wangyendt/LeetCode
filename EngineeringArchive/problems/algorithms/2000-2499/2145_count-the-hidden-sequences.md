---
id: "2145"
slug: "count-the-hidden-sequences"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","prefix-sum"]
ac_rate: 46.789258043845514
likes: 63
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-the-hidden-sequences/"
leetcode_com_url: "https://leetcode.com/problems/count-the-hidden-sequences/"
---

# 2145. 统计隐藏数组数目 / Count the Hidden Sequences

## 中文题目

给你一个下标从 **0** 开始且长度为 `n` 的整数数组 `differences` ，它表示一个长度为 `n + 1` 的 **隐藏** 数组 **相邻** 元素之间的 **差值** 。更正式的表述为：我们将隐藏数组记作 `hidden` ，那么 `differences[i] = hidden[i + 1] - hidden[i]` 。

同时给你两个整数 `lower` 和 `upper` ，它们表示隐藏数组中所有数字的值都在 **闭** 区间 `[lower, upper]` 之间。

- 比方说，`differences = [1, -3, 4]` ，`lower = 1` ，`upper = 6` ，那么隐藏数组是一个长度为 `4` 且所有值都在 `1` 和 `6` （包含两者）之间的数组。

  - `[3, 4, 1, 5]` 和 `[4, 5, 2, 6]` 都是符合要求的隐藏数组。
  - `[5, 6, 3, 7]` 不符合要求，因为它包含大于 `6` 的元素。
  - `[1, 2, 3, 4]` 不符合要求，因为相邻元素的差值不符合给定数据。

请你返回 **符合** 要求的隐藏数组的数目。如果没有符合要求的隐藏数组，请返回 `0` 。

**示例 1：**

```
输入：differences = [1,-3,4], lower = 1, upper = 6
输出：2
解释：符合要求的隐藏数组为：
- [3, 4, 1, 5]
- [4, 5, 2, 6]
所以返回 2 。
```

**示例 2：**

```
输入：differences = [3,-4,5,1,-2], lower = -4, upper = 5
输出：4
解释：符合要求的隐藏数组为：
- [-3, 0, -4, 1, 2, 0]
- [-2, 1, -3, 2, 3, 1]
- [-1, 2, -2, 3, 4, 2]
- [0, 3, -1, 4, 5, 3]
所以返回 4 。
```

**示例 3：**

```
输入：differences = [4,-7,2], lower = 3, upper = 6
输出：0
解释：没有符合要求的隐藏数组，所以返回 0 。
```

**提示：**

- `n == differences.length`
- `1 <= n <= 105`
- `-105 <= differences[i] <= 105`
- `-105 <= lower <= upper <= 105`

## English Statement

You are given a **0-indexed** array of `n` integers `differences`, which describes the **differences** between each pair of **consecutive** integers of a **hidden** sequence of length `(n + 1)`. More formally, call the hidden sequence `hidden`, then we have that `differences[i] = hidden[i + 1] - hidden[i]`.

You are further given two integers `lower` and `upper` that describe the **inclusive** range of values `[lower, upper]` that the hidden sequence can contain.

- For example, given `differences = [1, -3, 4]`, `lower = 1`, `upper = 6`, the hidden sequence is a sequence of length `4` whose elements are in between `1` and `6` (**inclusive**).

  - `[3, 4, 1, 5]` and `[4, 5, 2, 6]` are possible hidden sequences.
  - `[5, 6, 3, 7]` is not possible since it contains an element greater than `6`.
  - `[1, 2, 3, 4]` is not possible since the differences are not correct.

Return *the number of **possible** hidden sequences there are.* If there are no possible sequences, return `0`.

**Example 1:**

```
Input: differences = [1,-3,4], lower = 1, upper = 6
Output: 2
Explanation: The possible hidden sequences are:
- [3, 4, 1, 5]
- [4, 5, 2, 6]
Thus, we return 2.
```

**Example 2:**

```
Input: differences = [3,-4,5,1,-2], lower = -4, upper = 5
Output: 4
Explanation: The possible hidden sequences are:
- [-3, 0, -4, 1, 2, 0]
- [-2, 1, -3, 2, 3, 1]
- [-1, 2, -2, 3, 4, 2]
- [0, 3, -1, 4, 5, 3]
Thus, we return 4.
```

**Example 3:**

```
Input: differences = [4,-7,2], lower = 3, upper = 6
Output: 0
Explanation: There are no possible hidden sequences. Thus, we return 0.
```

**Constraints:**

- `n == differences.length`
- `1 <= n <= 105`
- `-105 <= differences[i] <= 105`
- `-105 <= lower <= upper <= 105`

## Hints

- Fix the first element of the hidden sequence to any value x and ignore the given bounds. Notice that we can then determine all the other elements of the sequence by using the differences array.
- We will also be able to determine the difference between the minimum and maximum elements of the sequence. Notice that the value of x does not affect this.
- We now have the ‘range’ of the sequence (difference between min and max element), we can then calculate how many ways there are to fit this range into the given range of lower to upper.
- Answer is (upper - lower + 1) - (range of sequence)

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numberOfArrays(self, differences: List[int], lower: int, upper: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfArrays(vector<int>& differences, int lower, int upper) {
        
    }
};
```
