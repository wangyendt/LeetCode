---
id: "LCP 77"
slug: "W2ZX4X"
difficulty: "Easy"
category: "Algorithms"
tags: []
ac_rate: 69.12546517809676
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/W2ZX4X/"
leetcode_com_url: "https://leetcode.com/problems/W2ZX4X/"
---

# LCP 77. 符文储备

## 中文题目

远征队在出发前需要携带一些「符文」，作为后续的冒险储备。\`runes\[i\]\` 表示第 \`i\` 枚符文的魔力值。 他们将从中选取若干符文进行携带，并对这些符文进行重新排列，以确保任意相邻的两块符文之间的魔力值相差不超过 \`1\`。 请返回他们能够携带的符文 \*\*最大数量\*\*。 \*\*示例 1：\*\* >输入：\`runes = \[1,3,5,4,1,7\]\` > >输出：\`3\` > >解释：最佳的选择方案为\[3,5,4\] >将其排列为 \[3,4,5\] 后，任意相邻的两块符文魔力值均不超过 \`1\`，携带数量为 \`3\` >其他满足条件的方案为 \[1,1\] 和 \[7\]，数量均小于 3。 >因此返回可携带的最大数量 \`3\`。 \*\*示例 2：\*\* >输入：\`runes = \[1,1,3,3,2,4\]\` > >输出：\`6\` > >解释：排列为 \[1,1,2,3,3,4\]，可携带所有的符文 \*\*提示：\*\* - \`1 <= runes.length <= 10^4\` - \`0 <= runes\[i\] <= 10^4\`

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def runeReserve(self, runes: List[int]) -> int:
```

## C++ Starter Code

```cpp
class Solution {
public:
    int runeReserve(vector<int>& runes) {

    }
};
```
