# 专题深研一：从单调队列到 SWAG 双栈半群与滑窗统计统一理论

> 在穿戴 IMU / EMG / PPG / 音频实时流处理中，滑动窗口算法是最常被反复重写的一类原语。本报告将各类滑窗算法统一抽象为 **4 个代数层级**，并以“IMU 滑窗最大净旋角与摆幅”为例，展示如何用 **SWAG 双栈半群**把复杂的多队列维护坍缩为 30 行通用代码，最后给出可直接搬进 C++/Python/Swift 工程的泛型模板。

---

## 1. 滑窗问题的 4 个代数层级（从弱假设到强结构）

实时传感器流 $x_0, x_1, \dots, x_t$ 在长度为 $W$ 的窗口 $[t-W+1, t]$ 上做在线聚合 $f(x_{l}, \dots, x_{r})$ 时，复杂度本质上取决于聚合算子 $\oplus$ 满足什么**代数性质**：

| 层级 | 代数结构 | 典型工程聚合 | 均摊复杂度 | 核心数据结构 | 代表 LeetCode 题 |
|---|---|---|---:|---|---|
| **L1：群（Group）** | 结合律 + **有逆元** | 滑动均值、滑动方差（Welford 修正）、滑动能量 $\sum x^2$、滑动 XOR | $O(1)$ | 环形缓冲区 + 前缀/增量维护 | [#209](../problems/algorithms/0001-0499/0209_minimum-size-subarray-sum.md), [#560](../problems/algorithms/0500-0999/0560_subarray-sum-equals-k.md) |
| **L2：全序极值 / 幂等偏序** | $\max/\min$ 支配淘汰 | 滑窗最大值/最小值、无序摆幅 $\max-\min$、单调前缀和净增量 | $O(1)$ | 单调队列（Monotonic Deque） | [#239](../problems/algorithms/0001-0499/0239_sliding-window-maximum.md)（已刷）, [#862](../problems/algorithms/0500-0999/0862_shortest-subarray-with-sum-at-least-k.md)（未刷）, [#1438](../problems/algorithms/1000-1499/1438_longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit.md)（已刷）, [#3578](../problems/algorithms/3500-3999/3578_count-partitions-with-max-min-difference-at-most-k.md)（2023+） |
| **L3：任意半群（Semigroup）** | **只需结合律**（无逆元、无交换律、无幂等性） | 按位 OR/AND、GCD、**有序最大净增量（买卖股票）**、**矩阵连乘**、**四元数/$SE(3)$ 相对变换连乘**、最大子段和 | **$O(1)$ 均摊** | **SWAG 双栈队列（Two-Stack Queue）** | [#155](../problems/algorithms/0001-0499/0155_min-stack.md)+[#232](../problems/algorithms/0001-0499/0232_implement-queue-using-stacks.md) → [#3097](../problems/algorithms/3000-3499/3097_shortest-subarray-with-or-at-least-k-ii.md), [#3171](../problems/algorithms/3000-3499/3171_find-subarray-with-bitwise-or-closest-to-k.md), [#3209](../problems/algorithms/3000-3499/3209_number-of-subarrays-with-and-value-of-k.md), [#3845](../problems/algorithms/3500-3999/3845_maximum-subarray-xor-with-bounded-range.md)（全为 2023+） |
| **L4：顺序统计量（Order Statistics）** | 非半群，依赖全局排序 | 滑窗中位数、滑窗分位数、截尾均值（MK Average）、滑窗 Top-K 能量和 / 高频 X-Sum | $O(\log W)$ | 双堆 + 懒删除 / 双有序集合（Treap / `SortedList` / `std::multiset`） | [#295](../problems/algorithms/0001-0499/0295_find-median-from-data-stream.md)（已刷）, [#480](../problems/algorithms/0001-0499/0480_sliding-window-median.md)（未刷）, [#1825](../problems/algorithms/1500-1999/1825_finding-mk-average.md)（已刷）, [#2653](../problems/algorithms/2500-2999/2653_sliding-subarray-beauty.md)（已刷）, [#3013](../problems/algorithms/3000-3499/3013_divide-an-array-into-subarrays-with-minimum-cost-ii.md)（2023+）, [#3321](../problems/algorithms/3000-3499/3321_find-x-sum-of-all-k-long-subarrays-ii.md)（2023+）, [#3505](../problems/algorithms/3500-3999/3505_minimum-operations-to-make-elements-within-k-subarrays-equal.md)（2023+） |

---

## 2. 核心洞察：用 SWAG 统一“滑窗摆幅 + 有序最大净旋角”

在穿戴微手势处理中，一个非常经典的滑窗需求是同时输出：
1. 窗口内无序摆幅：$\max(\theta) - \min(\theta)$（常规写法需要 `minDeque` + `maxDeque`）
2. 窗口内有序最大顺时针净旋角：$\max_{l \le i < j \le r} (\theta_j - \theta_i)$（常规写法还需要额外维护前缀最小队列和利润队列）

如果把每一帧的累积角 $\theta_t$ 包装成一个**半群元素**（三元组）：

$$S(a, b) = \big(\text{min},\; \text{max},\; \text{best\_cw}\big)$$

其中单帧元素是 $(\theta_t, \theta_t, 0)$，两个相邻时间段 $L$（较早）和 $R$（较晚）的**非交换结合律合并算子** $\oplus$ 定义为：

$$L \oplus R = \Big(\min(L.\text{min}, R.\text{min}),\; \max(L.\text{max}, R.\text{max}),\; \max(L.\text{best\_cw}, R.\text{best\_cw}, R.\text{max} - L.\text{min})\Big)$$

**神奇的事情发生了**：
1. 这个三元组算子 $\oplus$ 满足严格的**结合律** $(A \oplus B) \oplus C = A \oplus (B \oplus C)$（即使它不满足交换律，也没有逆元）。
2. 把它直接塞进 **SWAG 双栈队列**（左栈 `front` 存从栈顶到栈底的**后缀聚合**，右栈 `back` 存从栈底到栈顶的**前缀聚合**）：
   - 入队：压入 `back`，更新 `back` 栈顶聚合为 `back_agg ⊕ x`（注意左右顺序不可颠倒）。
   - 出队：若 `front` 为空，将 `back` 逐个弹出并压入 `front`，同时反向累计 `x ⊕ front_agg`；再弹出 `front` 栈顶。
   - 查询全窗：直接返回 `front.top.agg ⊕ back.top.agg`。
3. **原本需要手工维护过期下标的 4 个双端队列，瞬间坍缩成 1 个不到 30 行的通用 SWAG 结构**：每个元素最多进 `back` 一次、搬到 `front` 一次、弹出一次，严格均摊 $O(1)$，而且内存是连续数组（无指针跳跃，端侧 CPU 缓存命中率极高）。

### 更进一步：无漂移的滑窗四元数 / $SE(3)$ 相对变换聚合

在 IMU / VIO 中，直接用累加乘积并除以过期帧 $q_{l-1}^{-1} q_{r}$ 容易在长时运行中累积浮点误差或遇到奇异矩阵；而用 SWAG 维护 $\Delta q_t$ 或 $\Delta T_t \in SE(3)$：
- **从不做逆运算**（无需矩阵求逆或共轭相除）；
- 每次查询只做一次 $Q_{\text{front}} \cdot Q_{\text{back}}$，数值误差严格有界于窗口长度 $W$ 内，不会随系统运行数小时而漂移；
- 同理可用于：
  - **滑窗最大子段和 / 最大净能量脉冲**（用 Kadane 4 元组 `(sum, pref, suff, best)` 作半群）
  - **滑窗线性递推 / 因果状态转移矩阵连乘**（$2\times 2$ 或 $4\times 4$ 矩阵半群）
  - **滑窗位掩码状态联合**（如多通道 EMG 过去 500ms 内哪些通道触发过门限：按位 OR 半群，对应 `#3097`/`#3171`）

---

## 3. 通用泛型 SWAG 模板（支持非交换半群，Python / C++ 可直接复用）

### Python 版

```python
from typing import Callable, Generic, List, Optional, Tuple, TypeVar

T = TypeVar("T")

class SWAGQueue(Generic[T]):
    """Two-Stack Sliding Window Aggregation for ANY associative (not necessarily commutative) semigroup."""

    def __init__(self, op: Callable[[T, T], T]) -> None:
        self.op = op
        # front_stack stores (val, suffix_agg) where top is the oldest element in the window
        self._front: List[Tuple[T, T]] = []
        # back_stack stores (val, prefix_agg) where top is the newest element in the window
        self._back: List[Tuple[T, T]] = []

    def __len__(self) -> int:
        return len(self._front) + len(self._back)

    def push(self, x: T) -> None:
        agg = x if not self._back else self.op(self._back[-1][1], x)
        self._back.append((x, agg))

    def pop(self) -> T:
        if not self._front:
            while self._back:
                val, _ = self._back.pop()
                agg = val if not self._front else self.op(val, self._front[-1][1])
                self._front.append((val, agg))
        val, _ = self._front.pop()
        return val

    def query(self) -> Optional[T]:
        if not self._front and not self._back:
            return None
        if not self._front:
            return self._back[-1][1]
        if not self._back:
            return self._front[-1][1]
        # Crucial order for non-commutative op (e.g. SE(3), Quaternion, TwistProfit):
        # older half (front) on the LEFT, newer half (back) on the RIGHT!
        return self.op(self._front[-1][1], self._back[-1][1])


# 示例：6 行代码等价替代“滑窗摆幅 + 有序最大净旋角”的 4 个双端队列
def combine_twist(left: Tuple[float, float, float], right: Tuple[float, float, float]) -> Tuple[float, float, float]:
    l_min, l_max, l_cw = left
    r_min, r_max, r_cw = right
    return (min(l_min, r_min), max(l_max, r_max), max(l_cw, r_cw, r_max - l_min))
```

### C++ 嵌入式端侧注意要点（针对硬实时可穿戴/眼镜固件）
- **最坏单帧延迟抖动（Worst-case Latency Spike）**：标准双栈在 `front` 清空时会有一次 $O(W)$ 的搬运（虽然均摊 $O(1)$，但单帧可能出现瞬时尖峰）。
- 若在硬实时 ISR / 音频中断中不能容忍单帧 $O(W)$ 尖峰，可在固定窗长 $W$ 下使用 **前缀-后缀分块法（Fixed-Window Prefix/Suffix Block，每 $W$ 帧切一块，块内左扫后缀、右扫前缀）**——单帧**最坏严格 $O(1)$**，零搬运抖动，极简 15 行代码。

---

## 4. 2023+ 新题中的 L3 / L4 进阶演练路线

1. **SWAG 半群三连击**：
   - [3097. 或值至少为 K 的最短子数组 II](../problems/algorithms/3000-3499/3097_shortest-subarray-with-or-at-least-k-ii.md) → 直接用 `SWAGQueue(lambda a, b: a | b)` 一把秒杀。
   - [3171. 找到按位或最接近 K 的子数组](../problems/algorithms/3000-3499/3171_find-subarray-with-bitwise-or-closest-to-k.md) → 体验 SWAG 窗口单调扩张/收缩逼近目标值。
   - [3209. 子数组按位与值为 K 的数目](../problems/algorithms/3000-3499/3209_number-of-subarrays-with-and-value-of-k.md) → 体验两个 SWAG 指针做“精确等于 $K$”的窗口差计数。
2. **极差窗口 + 复合结构**：
   - [3578. 统计极差最大为 K 的分割方式数](../problems/algorithms/3500-3999/3578_count-partitions-with-max-min-difference-at-most-k.md) → 极差窗口 + 前缀和 DP。
   - [3845. 最大子数组异或值](../problems/algorithms/3500-3999/3845_maximum-subarray-xor-with-bounded-range.md) → 极差窗口驱动 01-Trie 的窗口同步删点。
3. **L4 滑窗高阶统计升级**：
   - [480. 滑动窗口中位数](../problems/algorithms/0001-0499/0480_sliding-window-median.md)（补齐经典双堆懒删除）→ [3013. 最小总代价子数组 II](../problems/algorithms/3000-3499/3013_divide-an-array-into-subarrays-with-minimum-cost-ii.md)（滑窗 Top-K 小之和）→ [3321. 子数组 x-sum II](../problems/algorithms/3000-3499/3321_find-x-sum-of-all-k-long-subarrays-ii.md)（滑窗高频 Top-X 能量和）→ [3505. 使 K 个子数组内元素相等的最少操作数](../problems/algorithms/3500-3999/3505_minimum-operations-to-make-elements-within-k-subarrays-equal.md)（滑窗中位数 $L_1$ 代价 + 分段 DP）。
