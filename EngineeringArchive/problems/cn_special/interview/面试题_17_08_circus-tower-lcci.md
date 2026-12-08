---
id: "面试题 17.08"
slug: "circus-tower-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["array","binary-search","dynamic-programming","sorting"]
ac_rate: 28.57873297768991
likes: 120
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/circus-tower-lcci/"
leetcode_com_url: "https://leetcode.com/problems/circus-tower-lcci/"
---

# 面试题 17.08. 马戏团人塔 / Circus Tower LCCI

## 中文题目

有个马戏团正在设计叠罗汉的表演节目，一个人要站在另一人的肩膀上。出于实际和美观的考虑，在上面的人要比下面的人矮一点且轻一点。已知马戏团每个人的身高和体重，请编写代码计算叠罗汉最多能叠几个人。

**示例：**

```
输入：height = [65,70,56,75,60,68] weight = [100,150,90,190,95,110]
输出：6
解释：从上往下数，叠罗汉最多能叠 6 层：(56,90), (60,95), (65,100), (68,110), (70,150), (75,190)
```

**提示：**

- `height.length == weight.length <= 10000`

## English Statement

A circus is designing a tower routine consisting of people standing atop one anoth­er's shoulders. For practical and aesthetic reasons, each person must be both shorter and lighter than the person below him or her. Given the heights and weights of each person in the circus, write a method to compute the largest possible number of people in such a tower.

**Example:**

```
Input: height = [65,70,56,75,60,68] weight = [100,150,90,190,95,110]
Output: 6
Explanation: The longest tower is length 6 and includes from top to bottom: (56,90), (60,95), (65,100), (68,110), (70,150), (75,190)
```

Note:

- `height.length == weight.length <= 10000`

## Hints

- 这个问题要求我们找出可以构建的最长的序列对，使其每个序列都在不断增长。如果你只需要一个元素不断增长呢?
- 如果你只需要序列对中的一个元素为递增序列，那么只对该序列排序就好了。你的最长序列实际上是所有序列对(而不是重复的序列，因为最长序列是需要严格递增的)。对于最初的问题，这说明了什么?
- 如果你根据高度对值进行排序，那么这将告诉你最后序列对的排序。最长序列必定符合这个相对顺序(但不一定包含所有的序列对)。现在只需要找到权重尺度上的最长递增子序列，并保持这些项的相对顺序不变。这本质上与下面的问题相同:对于一个整数数组找到最长的序列(不重新排序)。
- 尝试用递归方法来评估所有的可能性。
- 另一种思考这个问题的方法是:如果有结束于 A\[0\]到 A\[n-1\]每个元素的最长序列，你能用它来找出结束于元素 A\[n\]的最长序列吗?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def bestSeqAtIndex(self, height: List[int], weight: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int bestSeqAtIndex(vector<int>& height, vector<int>& weight) {
        
    }
};
```
