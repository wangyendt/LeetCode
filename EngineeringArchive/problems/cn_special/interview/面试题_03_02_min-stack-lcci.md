---
id: "面试题 03.02"
slug: "min-stack-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["stack","design"]
ac_rate: 63.13069754450115
likes: 109
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/min-stack-lcci/"
leetcode_com_url: "https://leetcode.com/problems/min-stack-lcci/"
---

# 面试题 03.02. 栈的最小值 / Min Stack LCCI

## 中文题目

请设计一个栈，除了常规栈支持的pop与push函数以外，还支持min函数，该函数返回栈元素中的最小值。执行push、pop和min操作的时间复杂度必须为O(1)。

**示例：**

```
MinStack minStack = new MinStack();
minStack.push(-2);
minStack.push(0);
minStack.push(-3);
minStack.getMin();   --> 返回 -3.
minStack.pop();
minStack.top();      --> 返回 0.
minStack.getMin();   --> 返回 -2.
```

## English Statement

How would you design a stack which, in addition to push and pop, has a function min which returns the minimum element? Push, pop and min should all operate in 0(1) time.

**Example:**

```
MinStack minStack = new MinStack();
minStack.push(-2);
minStack.push(0);
minStack.push(-3);
minStack.getMin();   --> return -3.
minStack.pop();
minStack.top();      --> return 0.
minStack.getMin();   --> return -2.
```

## Hints

- 注意最小的元素不会经常变化。它只在添加更小的元素或最小的元素被弹出时才发生变化。
- 如果保持追踪每个栈节点的额外数据会怎么样？什么样的数据可能更容易解决这个问题呢？
- 考虑让每个节点知道它“子栈”的最小值（包括它下面的所有元素，以及它本身）。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class MinStack:

    def __init__(self):
        """
        initialize your data structure here.
        """
        

    def push(self, x: int) -> None:
        

    def pop(self) -> None:
        

    def top(self) -> int:
        

    def getMin(self) -> int:
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(x)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
```

## C++ Starter Code

```cpp
class MinStack {
public:
    /** initialize your data structure here. */
    MinStack() {
        
    }
    
    void push(int x) {
        
    }
    
    void pop() {
        
    }
    
    int top() {
        
    }
    
    int getMin() {
        
    }
};

/**
 * Your MinStack object will be instantiated and called as such:
 * MinStack* obj = new MinStack();
 * obj->push(x);
 * obj->pop();
 * int param_3 = obj->top();
 * int param_4 = obj->getMin();
 */
```
