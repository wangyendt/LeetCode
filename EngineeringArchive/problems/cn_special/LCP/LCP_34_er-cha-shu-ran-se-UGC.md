---
id: "LCP 34"
slug: "er-cha-shu-ran-se-UGC"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","dynamic-programming","binary-tree"]
ac_rate: 58.07327900351156
likes: 121
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/er-cha-shu-ran-se-UGC/"
leetcode_com_url: "https://leetcode.com/problems/er-cha-shu-ran-se-UGC/"
---

# LCP 34. 二叉树染色

## 中文题目

小扣有一个根结点为 \`root\` 的二叉树模型，初始所有结点均为白色，可以用蓝色染料给模型结点染色，模型的每个结点有一个 \`val\` 价值。小扣出于美观考虑，希望最后二叉树上每个蓝色相连部分的结点个数不能超过 \`k\` 个，求所有染成蓝色的结点价值总和最大是多少？ \*\*示例 1：\*\* > 输入：\`root = \[5,2,3,4\], k = 2\` > > 输出：\`12\` > > 解释：\`结点 5、3、4 染成蓝色，获得最大的价值 5+3+4=12\` !\[image.png\](https://pic.leetcode.cn/1616126267-BqaCRj-image.png) \*\*示例 2：\*\* > 输入：\`root = \[4,1,3,9,null,null,2\], k = 2\` > > 输出：\`16\` > > 解释：结点 4、3、9 染成蓝色，获得最大的价值 4+3+9=16 !\[image.png\](https://pic.leetcode.cn/1616126301-gJbhba-image.png) \*\*提示：\*\* + \`1 <= k <= 10\` + \`1 <= val <= 10000\` + \`1 <= 结点数量 <= 10000\`

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def maxValue(self, root: TreeNode, k: int) -> int:
```

## C++ Starter Code

```cpp
/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode(int x) : val(x), left(NULL), right(NULL) {}
 * };
 */
class Solution {
public:
    int maxValue(TreeNode* root, int k) {

    }
};
```
