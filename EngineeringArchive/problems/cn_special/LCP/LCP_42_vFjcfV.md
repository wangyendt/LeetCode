---
id: "LCP 42"
slug: "vFjcfV"
difficulty: "Hard"
category: "Algorithms"
tags: ["geometry","array","hash-table","math","binary-search","sorting"]
ac_rate: 30.440018527095877
likes: 18
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/vFjcfV/"
leetcode_com_url: "https://leetcode.com/problems/vFjcfV/"
---

# LCP 42. 玩具套圈

## 中文题目

「力扣挑战赛」场地外，小力组织了一个套玩具的游戏。所有的玩具摆在平地上，\`toys\[i\]\` 以 \`\[xi,yi,ri\]\` 的形式记录了第 \`i\` 个玩具的坐标 \`(xi,yi)\` 和半径 \`ri\`。小扣试玩了一下，他扔了若干个半径均为 \`r\` 的圈，\`circles\[j\]\` 记录了第 \`j\` 个圈的坐标 \`(xj,yj)\`。套圈的规则如下： - 若一个玩具被某个圈完整覆盖了（即玩具的任意部分均在圈内或者圈上），则该玩具被套中。 - 若一个玩具被多个圈同时套中，最终仅计算为套中一个玩具 请帮助小扣计算，他成功套中了多少玩具。 \*\*注意：\*\* - 输入数据保证任意两个玩具的圆心不会重合，但玩具之间可能存在重叠。 \*\*示例 1：\*\* > 输入：\`toys = \[\[3,3,1\],\[3,2,1\]\], circles = \[\[4,3\]\], r = 2\` > > 输出：\`1\` > > 解释： 如图所示，仅套中一个玩具 !\[image.png\](https://pic.leetcode.cn/1629194140-ydKiGF-image.png) \*\*示例 2：\*\* > 输入：\`toys = \[\[1,3,2\],\[4,3,1\],\[7,1,2\]\], circles = \[\[1,0\],\[3,3\]\], r = 4\` > > 输出：\`2\` > > 解释： 如图所示，套中两个玩具 !\[image.png\](https://pic.leetcode.cn/1629194157-RiOAuy-image.png){:width="400px"} \*\*提示：\*\* - \`1 <= toys.length <= 10^4\` - \`0 <= toys\[i\]\[0\], toys\[i\]\[1\] <= 10^9\` - \`1 <= circles.length <= 10^4\` - \`0 <= circles\[i\]\[0\], circles\[i\]\[1\] <= 10^9\` - \`1 <= toys\[i\]\[2\], r <= 10\`

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def circleGame(self, toys: List[List[int]], circles: List[List[int]], r: int) -> int:
```

## C++ Starter Code

```cpp
class Solution {
public:
    int circleGame(vector<vector<int>>& toys, vector<vector<int>>& circles, int r) {

    }
};
```
