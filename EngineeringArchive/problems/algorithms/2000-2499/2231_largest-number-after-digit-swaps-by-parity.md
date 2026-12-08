---
id: "2231"
slug: "largest-number-after-digit-swaps-by-parity"
difficulty: "Easy"
category: "Algorithms"
tags: ["sorting","heap-priority-queue"]
ac_rate: 65.94692400482509
likes: 35
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/largest-number-after-digit-swaps-by-parity/"
leetcode_com_url: "https://leetcode.com/problems/largest-number-after-digit-swaps-by-parity/"
---

# 2231. 按奇偶性交换后的最大数字 / Largest Number After Digit Swaps by Parity

## 中文题目

给你一个正整数 `num` 。你可以交换 `num` 中 **奇偶性** 相同的任意两位数字（即，都是奇数或者偶数）。

返回交换 **任意** 次之后 `num` 的 **最大** 可能值*。*

**示例 1：**

```
输入：num = 1234
输出：3412
解释：交换数字 3 和数字 1 ，结果得到 3214 。
交换数字 2 和数字 4 ，结果得到 3412 。
注意，可能存在其他交换序列，但是可以证明 3412 是最大可能值。
注意，不能交换数字 4 和数字 1 ，因为它们奇偶性不同。
```

**示例 2：**

```
输入：num = 65875
输出：87655
解释：交换数字 8 和数字 6 ，结果得到 85675 。
交换数字 5 和数字 7 ，结果得到 87655 。
注意，可能存在其他交换序列，但是可以证明 87655 是最大可能值。
```

**提示：**

- `1 <= num <= 109`

## English Statement

You are given a positive integer `num`. You may swap any two digits of `num` that have the same **parity** (i.e. both odd digits or both even digits).

Return *the **largest** possible value of* `num` *after **any** number of swaps.*

**Example 1:**

```
Input: num = 1234
Output: 3412
Explanation: Swap the digit 3 with the digit 1, this results in the number 3214.
Swap the digit 2 with the digit 4, this results in the number 3412.
Note that there may be other sequences of swaps but it can be shown that 3412 is the largest possible number.
Also note that we may not swap the digit 4 with the digit 1 since they are of different parities.
```

**Example 2:**

```
Input: num = 65875
Output: 87655
Explanation: Swap the digit 8 with the digit 6, this results in the number 85675.
Swap the first digit 5 with the digit 7, this results in the number 87655.
Note that there may be other sequences of swaps but it can be shown that 87655 is the largest possible number.
```

**Constraints:**

- `1 <= num <= 109`

## Hints

- The bigger digit should appear first (more to the left) because it contributes more to the value of the number.
- Get all the even digits, as well as odd digits. Sort them separately.
- Reconstruct the number by giving the earlier digits the highest available digit of the same parity.

## Similar Questions

- [至少是其他数字两倍的最大数](https://leetcode.cn/problems/largest-number-at-least-twice-of-others/) (Easy)
- [按奇偶排序数组](https://leetcode.cn/problems/sort-array-by-parity/) (Easy)
- [按奇偶排序数组 II](https://leetcode.cn/problems/sort-array-by-parity-ii/) (Easy)
- [交换字符串中的元素](https://leetcode.cn/problems/smallest-string-with-swaps/) (Medium)
- [按符号重排数组](https://leetcode.cn/problems/rearrange-array-elements-by-sign/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def largestInteger(self, num: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int largestInteger(int num) {
        
    }
};
```
