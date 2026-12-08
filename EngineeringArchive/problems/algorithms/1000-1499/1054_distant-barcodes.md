---
id: "1054"
slug: "distant-barcodes"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table","counting","sorting","heap-priority-queue"]
ac_rate: 46.395194564726125
likes: 215
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/distant-barcodes/"
leetcode_com_url: "https://leetcode.com/problems/distant-barcodes/"
---

# 1054. 距离相等的条形码 / Distant Barcodes

## 中文题目

在一个仓库里，有一排条形码，其中第 `i` 个条形码为 `barcodes[i]`。

请你重新排列这些条形码，使其中任意两个相邻的条形码不能相等。 你可以返回任何满足该要求的答案，此题保证存在答案。

**示例 1：**

```
输入：barcodes = [1,1,1,2,2,2]
输出：[2,1,2,1,2,1]
```

**示例 2：**

```
输入：barcodes = [1,1,1,1,2,2,3,3]
输出：[1,3,1,3,2,1,2,1]
```

**提示：**

- `1 <= barcodes.length <= 10000`
- `1 <= barcodes[i] <= 10000`

## English Statement

In a warehouse, there is a row of barcodes, where the `ith` barcode is `barcodes[i]`.

Rearrange the barcodes so that no two adjacent barcodes are equal. You may return any answer, and it is guaranteed an answer exists.

**Example 1:**

```
Input: barcodes = [1,1,1,2,2,2]
Output: [2,1,2,1,2,1]
```

**Example 2:**

```
Input: barcodes = [1,1,1,1,2,2,3,3]
Output: [1,3,1,3,1,2,1,2]
```

**Constraints:**

- `1 <= barcodes.length <= 10000`
- `1 <= barcodes[i] <= 10000`

## Hints

- We want to always choose the most common or second most common element to write next. What data structure allows us to query this effectively?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def rearrangeBarcodes(self, barcodes: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> rearrangeBarcodes(vector<int>& barcodes) {
        
    }
};
```
