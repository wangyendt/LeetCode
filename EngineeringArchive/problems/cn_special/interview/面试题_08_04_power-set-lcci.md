---
id: "面试题 08.04"
slug: "power-set-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["bit-manipulation","array","backtracking"]
ac_rate: 82.20850925625203
likes: 117
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/power-set-lcci/"
leetcode_com_url: "https://leetcode.com/problems/power-set-lcci/"
---

# 面试题 08.04. 幂集 / Power Set LCCI

## 中文题目

幂集。编写一种方法，返回某集合的所有子集。集合中 **不包含重复的元素**。

说明：解集不能包含重复的子集。

**示例：**

```
 输入：nums = [1,2,3]
 输出：
[
  [3],
  [1],
  [2],
  [1,2,3],
  [1,3],
  [2,3],
  [1,2],
  []
]
```

## English Statement

Write a method to return all subsets of a set. The elements in a set are pairwise distinct.

Note: The result set should not contain duplicated subsets.

**Example:**

```
 Input:  nums = [1,2,3]
 Output: 
[
  [3],
  [1],
  [2],
  [1,2,3],
  [1,3],
  [2,3],
  [1,2],
  []
]
```

## Hints

- 如何从子集{a, b}中构建{a, b, c}的所有子集？
- 任何属于{a, b}的子集都是{a, b, c}的子集。哪个集合是{a, b, c}的子集却不是{a, b}的子集。
- 包含c的子集是{a, b, c}，而非{a, b}。你能使用子集{a, b}构建这些子集吗？
- 通过把c加到所有{a, b}的子集里，你可以构建剩余的子集。
- 你也可以将每个子集映射成二进制数。第i位可以表示元素是否在集合中的“布尔”标志。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> subsets(vector<int>& nums) {
        
    }
};
```
