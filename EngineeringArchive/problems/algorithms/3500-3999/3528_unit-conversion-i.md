---
id: "3528"
slug: "unit-conversion-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","graph"]
ac_rate: 48.89513860988349
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/unit-conversion-i/"
leetcode_com_url: "https://leetcode.com/problems/unit-conversion-i/"
---

# 3528. 单位转换 I / Unit Conversion I

## 中文题目

有 `n` 种单位，编号从 `0` 到 `n - 1`。给你一个二维整数数组 `conversions`，长度为 `n - 1`，其中 `conversions[i] = [sourceUniti, targetUniti, conversionFactori]` ，表示一个 `sourceUniti` 类型的单位等于 `conversionFactori` 个 `targetUniti` 类型的单位。

请你返回一个长度为 `n` 的数组 `baseUnitConversion`，其中 `baseUnitConversion[i]` 表示 **一个** 0 类型单位等于多少个 i 类型单位。由于结果可能很大，请返回每个 `baseUnitConversion[i]` 对 `109 + 7` 取模后的值。

**示例 1：**

**输入：** conversions = \[\[0,1,2\],\[1,2,3\]\]

**输出：** \[1,2,6\]

**解释：**

- 使用 `conversions[0]`：将一个 0 类型单位转换为 2 个 1 类型单位。
- 使用 `conversions[0]` 和 `conversions[1]` 将一个 0 类型单位转换为 6 个 2 类型单位。

![](https://pic.leetcode.cn/1745660099-FZhVTM-example1.png)

**示例 2：**

**输入：** conversions = \[\[0,1,2\],\[0,2,3\],\[1,3,4\],\[1,4,5\],\[2,5,2\],\[4,6,3\],\[5,7,4\]\]

**输出：** \[1,2,3,8,10,6,30,24\]

**解释：**

- 使用 `conversions[0]` 将一个 0 类型单位转换为 2 个 1 类型单位。
- 使用 `conversions[1]` 将一个 0 类型单位转换为 3 个 2 类型单位。
- 使用 `conversions[0]` 和 `conversions[2]` 将一个 0 类型单位转换为 8 个 3 类型单位。
- 使用 `conversions[0]` 和 `conversions[3]` 将一个 0 类型单位转换为 10 个 4 类型单位。
- 使用 `conversions[1]` 和 `conversions[4]` 将一个 0 类型单位转换为 6 个 5 类型单位。
- 使用 `conversions[0]`、`conversions[3]` 和 `conversions[5]` 将一个 0 类型单位转换为 30 个 6 类型单位。
- 使用 `conversions[1]`、`conversions[4]` 和 `conversions[6]` 将一个 0 类型单位转换为 24 个 7 类型单位。

**提示：**

- `2 <= n <= 105`
- `conversions.length == n - 1`
- `0 <= sourceUniti, targetUniti < n`
- `1 <= conversionFactori <= 109`
- 保证单位 0 可以通过 **唯一** 的转换路径（不需要反向转换）转换为任何其他单位。

## English Statement

There are `n` types of units indexed from `0` to `n - 1`. You are given a 2D integer array `conversions` of length `n - 1`, where `conversions[i] = [sourceUniti, targetUniti, conversionFactori]`. This indicates that a single unit of type `sourceUniti` is equivalent to `conversionFactori` units of type `targetUniti`.

Return an array `baseUnitConversion` of length `n`, where `baseUnitConversion[i]` is the number of units of type `i` equivalent to a single unit of type 0. Since the answer may be large, return each `baseUnitConversion[i]` **modulo** `109 + 7`.

**Example 1:**

**Input:** conversions = \[\[0,1,2\],\[1,2,3\]\]

**Output:** \[1,2,6\]

**Explanation:**

- Convert a single unit of type 0 into 2 units of type 1 using `conversions[0]`.
- Convert a single unit of type 0 into 6 units of type 2 using `conversions[0]`, then `conversions[1]`.

![](https://assets.leetcode.com/uploads/2025/03/12/example1.png)

**Example 2:**

**Input:** conversions = \[\[0,1,2\],\[0,2,3\],\[1,3,4\],\[1,4,5\],\[2,5,2\],\[4,6,3\],\[5,7,4\]\]

**Output:** \[1,2,3,8,10,6,30,24\]

**Explanation:**

- Convert a single unit of type 0 into 2 units of type 1 using `conversions[0]`.
- Convert a single unit of type 0 into 3 units of type 2 using `conversions[1]`.
- Convert a single unit of type 0 into 8 units of type 3 using `conversions[0]`, then `conversions[2]`.
- Convert a single unit of type 0 into 10 units of type 4 using `conversions[0]`, then `conversions[3]`.
- Convert a single unit of type 0 into 6 units of type 5 using `conversions[1]`, then `conversions[4]`.
- Convert a single unit of type 0 into 30 units of type 6 using `conversions[0]`, `conversions[3]`, then `conversions[5]`.
- Convert a single unit of type 0 into 24 units of type 7 using `conversions[1]`, `conversions[4]`, then `conversions[6]`.

**Constraints:**

- `2 <= n <= 105`
- `conversions.length == n - 1`
- `0 <= sourceUniti, targetUniti < n`
- `1 <= conversionFactori <= 109`
- It is guaranteed that unit 0 can be converted into any other unit through a **unique** combination of conversions without using any conversions in the opposite direction.

## Hints

- The input is a weighted directed tree rooted at 0.
- Launch a BFS from node 0 and multiply the weights on the path.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def baseUnitConversions(self, conversions: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> baseUnitConversions(vector<vector<int>>& conversions) {
        
    }
};
```
