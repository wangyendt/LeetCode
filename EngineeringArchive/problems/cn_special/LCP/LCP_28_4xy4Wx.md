---
id: "LCP 28"
slug: "4xy4Wx"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","two-pointers","binary-search","sorting"]
ac_rate: 36.104718778610845
likes: 71
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/4xy4Wx/"
leetcode_com_url: "https://leetcode.com/problems/4xy4Wx/"
---

# LCP 28. 采购方案

## 中文题目

小力将 N 个零件的报价存于数组 \`nums\`。小力预算为 \`target\`，假定小力仅购买两个零件，要求购买零件的花费不超过预算，请问他有多少种采购方案。 注意：答案需要以 \`1e9 + 7 (1000000007)\` 为底取模，如：计算初始结果为：\`1000000008\`，请返回 \`1\` \*\*示例 1：\*\* >输入：\`nums = \[2,5,3,5\], target = 6\` > >输出：\`1\` > >解释：预算内仅能购买 nums\[0\] 与 nums\[2\]。 \*\*示例 2：\*\* >输入：\`nums = \[2,2,1,9\], target = 10\` > >输出：\`4\` > >解释：符合预算的采购方案如下： >nums\[0\] + nums\[1\] = 4 >nums\[0\] + nums\[2\] = 3 >nums\[1\] + nums\[2\] = 3 >nums\[2\] + nums\[3\] = 10 \*\*提示：\*\* - \`2 <= nums.length <= 10^5\` - \`1 <= nums\[i\], target <= 10^5\`

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def purchasePlans(self, nums: List[int], target: int) -> int:
```

## C++ Starter Code

```cpp
class Solution {
public:
    int purchasePlans(vector<int>& nums, int target) {

    }
};
```
