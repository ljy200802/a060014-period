# 排列阶之和取模后的最短周期

**The least eventual period of the sum of permutation orders modulo m**

[中文证明](A060014-period.md) · [Python 验证程序](verify_period.py) · [OEIS A060014](https://oeis.org/A060014)

一个排列反复执行多少次，才会第一次回到原状？把所有 n 个元素的排列的这个次数加起来，得到数列 A060014。前七项从下标 0 开始，依次为 1、1、3、13、67、471、3271。

模 6 时，余数从头开始就是 **1, 1, 3** 循环。模 4 时，开头两个 1 之后才进入 **3, 1, 3, 3** 的循环。为什么有时周期只有模数的一半？

## 结论

记 $o(\sigma)$ 为排列的阶，令 $A(n)=\sum_{\sigma\in S_n}o(\sigma)$，并取 $A(0)=1$。对任意正整数 $m$，使 $A(n+T)\equiv A(n)\pmod m$ 对充分大的 $n$ 恒成立的最小正整数为

$$
T(m)=
\begin{cases}
m/2, & m\equiv 2\pmod 4,\\
m, & \text{otherwise}.
\end{cases}
$$

[证明](A060014-period.md) 还给出了保证循环开始的下标上界。证明先按素数幂分别讨论，再用中国剩余定理合并。关键在于排除较短周期。对于奇素数 $p$，由 $p$ 个互不相交的对换构成的排列提供了决定性的一项。

## 复算

在仓库根目录使用 Python 3.9 或更新版本运行，无需安装第三方库。

```bash
python verify_period.py
```

程序按包含元素 1 的循环长度递推，计算前 101 项，检查模数 2 至 47 的周期，并核对证明中若干素数幂同余式。所有断言通过后，最后一行会显示 `All finite checks passed.`。

## 背景与验证范围

[OEIS 条目](https://oeis.org/A060014) 记录了 Isaac Saffold 关于最终周期存在性的猜想，并指向 Natalia L. Skirrow 的[证明笔记](https://oeis.org/wiki/User:Natalia_L._Skirrow/A060014)。本文讨论最短周期的精确值。整理时未能核对该笔记全文，本文不主张首创。

本研究笔记的推导、写作和验证程序由 OpenAI Codex 生成，尚未经同行评审或形式化验证。欢迎通过 Issues 提供相关文献或指出证明中的问题。

## English abstract

Let A(n) be the sum of the orders of all permutations of n letters. This note gives an argument that the least eventual period of A(n) modulo m is m/2 when m is congruent to 2 modulo 4, and m otherwise. It also gives an upper bound on the starting index of periodicity. The [proof in Chinese](A060014-period.md) uses conjugation by disjoint cycles and a binomial expansion indexed by the number of moved points.

This AI-generated research note has not been peer-reviewed or formally verified. The Python checks cover finite examples. No priority claim is made.
