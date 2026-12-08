---
id: "LCR 180"
slug: "he-wei-sde-lian-xu-zheng-shu-xu-lie-lcof"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","two-pointers","enumeration"]
ac_rate: 70.330860100599
likes: 587
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/he-wei-sde-lian-xu-zheng-shu-xu-lie-lcof/"
leetcode_com_url: "https://leetcode.com/problems/he-wei-sde-lian-xu-zheng-shu-xu-lie-lcof/"
---

# LCR 180. 文件组合

## 中文题目

待传输文件被切分成多个部分，按照原排列顺序，每部分文件编号均为一个 **正整数**（至少含有两个文件）。传输要求为：连续文件编号总和为接收方指定数字 `target` 的所有文件。请返回所有符合该要求的文件传输组合列表。

**注意**，返回时需遵循以下规则：

- 每种组合按照文件编号 **升序** 排列；
- 不同组合按照第一个文件编号 **升序** 排列。

**示例 1：**

```
输入：target = 12
输出：[[3, 4, 5]]
解释：在上述示例中，存在一个连续正整数序列的和为 12，为 [3, 4, 5]。
```

**示例 2：**

```
输入：target = 18
输出：[[3,4,5,6],[5,6,7]]
解释：在上述示例中，存在两个连续正整数序列的和分别为 18，分别为 [3, 4, 5, 6] 和 [5, 6, 7]。
```

**提示：**

- `1 <= target <= 10^5`

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def fileCombination(self, target: int) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> fileCombination(int target) {
        
    }
};
```
