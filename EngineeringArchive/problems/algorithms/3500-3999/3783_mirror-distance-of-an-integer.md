---
id: "3783"
slug: "mirror-distance-of-an-integer"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 87.81904959535173
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/mirror-distance-of-an-integer/"
leetcode_com_url: "https://leetcode.com/problems/mirror-distance-of-an-integer/"
---

# 3783. 整数的镜像距离 / Mirror Distance of an Integer

## 中文题目

给你一个整数 `n`。

定义它的 **镜像距离** 为：`abs(n - reverse(n))`​​​​​​​，其中 `reverse(n)` 表示将 `n` 的数字反转后形成的整数。

返回表示 `n` 的镜像距离的整数。

其中，`abs(x)` 表示 `x` 的绝对值。

**示例 1：**

**输入：** n = 25

**输出：** 27

**解释：**

- `reverse(25) = 52`。
- 因此，答案为 `abs(25 - 52) = 27`。

**示例 2：**

**输入：** n = 10

**输出：** 9

**解释：**

- `reverse(10) = 01`，即 1。
- 因此，答案为 `abs(10 - 1) = 9`。

**示例 3：**

**输入：** n = 7

**输出：** 0

**解释：**

- `reverse(7) = 7`。
- 因此，答案为 `abs(7 - 7) = 0`。

**提示：**

- `1 <= n <= 109`

## English Statement

You are given an integer `n`.

Define its **mirror distance** as: `abs(n - reverse(n))`​​​​​​​ where `reverse(n)` is the integer formed by reversing the digits of `n`.

Return an integer denoting the mirror distance of `n`​​​​​​​.

`abs(x)` denotes the absolute value of `x`.

**Example 1:**

**Input:** n = 25

**Output:** 27

**Explanation:**

- `reverse(25) = 52`.
- Thus, the answer is `abs(25 - 52) = 27`.

**Example 2:**

**Input:** n = 10

**Output:** 9

**Explanation:**

- `reverse(10) = 01` which is 1.
- Thus, the answer is `abs(10 - 1) = 9`.

**Example 3:**

**Input:** n = 7

**Output:** 0

**Explanation:**

- `reverse(7) = 7`.
- Thus, the answer is `abs(7 - 7) = 0`.

**Constraints:**

- `1 <= n <= 109`

## Hints

- Simulate as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def mirrorDistance(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int mirrorDistance(int n) {
        
    }
};
```
