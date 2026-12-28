# 十分钟，给零分留个位置

[码途首页](https://github.com/SiriZhao/code-trail) · [打开学习台](https://sirizhao.github.io/code-trail/?lang=zh) · [选课与选卷](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md) · [English](https://github.com/SiriZhao/code-trail/blob/showcase/start-en.md) · [看新手图解](https://sirizhao.github.io/code-trail/guides/) · [做第一课小测](https://sirizhao.github.io/code-trail/guides/first-program/#try)

**第一次来？** [先改一句问候](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/first-program.md) · [按目标选课](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/choose.md) · [41 科自测卡](https://github.com/SiriZhao/code-trail/blob/showcase/cards-zh.md) · [下载实验册](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-zh.pdf)

[下载 40 页图解手册](https://raw.githubusercontent.com/SiriZhao/code-trail/ac3dd7ab8780e82cf78283f901b9cd501abbf7ba/handbooks/codetrail-handbook-zh.pdf) · [翻看样页](https://github.com/SiriZhao/code-trail/blob/showcase/handbooks/README.md)　在手册第 3 页选主题，第 38–39 页核对小测答案。

正考 63 分，补考 0 分。登记时要用最新一次有记录的成绩。**如果程序给出了 63 分，错在哪儿？** 打开浏览器，跟着下面四步查明原因。每一步都可以单独练。

## 1 分钟 · 先猜输出

打开 [Python 自测](https://sirizhao.github.io/code-trail/learn/python/)。第一行分别查找 `a` 和 `c`，两次都提供了默认值 `-1`。把你的预测写下来，再选 A、B 或 C。猜错了也可以重选，这一步不计分。

## 2 分钟 · 算清每一行

[打开三步推演](https://sirizhao.github.io/code-trail/?lang=zh#/exams/python?task=pen-python-truth)。前两格都要填两个整数，用空格隔开。最后一格只填一个数。点「批改并看解析」，看看哪一步与你的判断不同。

<details>
<summary>填完再看，三行分别在判断什么？</summary>

- 第一行得到 `0 -1`。`get` 看键是否存在，`a` 存在，`c` 不存在。
- 第二行得到 `-1 -1`。`or` 会检查左边的真假，`0` 和 `None` 都会让它取右边的值。
- 第三行得到 `1`。字典里只有一个值不是 `None`，它恰好是零。

</details>

## 2 分钟 · 补一处判断

[补全这一行](https://sirizhao.github.io/code-trail/?lang=zh#/practice/python-read-3)，让程序保留分数 0。依次把 0、9、`None` 放进你选的条件里想一遍，只有哪一个值应该触发替补分数？选好后点「检查答案」。想复习概念，可以回到[第 3 章](https://sirizhao.github.io/code-trail/?lang=zh#/courses/python-3)。

## 5 分钟 · 交一次本地测试

打开[补考登记里的零分](https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-python-attempts)。输入和输出已经写好，只需在 `solve` 里替换 `return ""` 那一行。两个变量 `original` 和 `resit` 分别代表正考和补考。输入中的短横线会被转成 `None`。

| 输入 | 应当输出 | 你在检查什么 |
| --- | --- | --- |
| `63 0` | `0` | 补考为零也要采用 |
| `0 -` | `0` | 没有补考就沿用正考 |
| `- 72` | `72` | 只参加了补考 |
| `- -` | `ABS` | 两次都缺考 |

先点「运行样例」，再点「提交本地测试」。想亲眼看看一个容易漏掉的错误，可以试填 `return resit or original or "ABS"`。这行只通过 **5/8** 组测试。展开第一组，输入 `63 0` 时，程序把有效的 0 跳过去，输出了 63。

<details>
<summary>卡住时看一种写法</summary>

在函数里按顺序判断补考、正考。两个 `if` 和最后一行 `return` 左侧对齐。哪一项先有记录，就先返回那一项。

~~~python
if resit is not None:
    return resit
if original is None:
    return "ABS"
return original
~~~

重新提交，这次应通过 **8/8** 组测试。再想想，为什么 `resit != 0` 不能表达「参加了补考」？

</details>

## 再试四道不同的题

**[Python · 复制两组名单](https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-python-roster-copy)**　用 `ABC/DE` 试一次。第一份应该保留 `ABC/DE`，第二份应该变成 `AB/CDE`。如果两份一起变了，检查内层列表是否仍然共用。展开后能看到参考写法。

<details>
<summary>看深色编辑器和 8 组本地测试</summary>

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-python-roster-copy"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/lab-zh.png" width="100%" alt="Python 双份名单上机题。深色编辑器显示参考写法和通过的本地测试"></a>

</details>

**[SQL · 两个社团会抢到同一间教室吗？](https://sirizhao.github.io/code-trail/?lang=zh#/practice/sql-rooms-clashes)**　前一场 10 点结束，后一场 10 点开始，算不算冲突？先画两段时间线，再写查询。

<details>
<summary>看建表输入、查询和测试结果</summary>

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/sql-rooms-clashes"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/sql-zh.png" width="100%" alt="在本机运行 SQL 查询，检查有重叠的教室预约"></a>

</details>

**[CSS · 只给数据行隔行上色](https://sirizhao.github.io/code-trail/?lang=zh#/practice/css-lab-campus-stripes)**　保留白色表头，观察预览里的第二行和第四行。点「检查页面」查看 5 项结果。

<details>
<summary>看编辑器和页面预览</summary>

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/css-lab-campus-stripes"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/work-zh.png" width="100%" alt="CSS 编辑器与表格预览，5 项页面检查全部通过"></a>

</details>

**[算法 · 绕路反而更近？](https://sirizhao.github.io/code-trail/?lang=zh#/courses/dsa-17)**　从 0 到 1 的直达费用是 9。点「下一步」观察距离表，找出什么时候经 2 中转，费用变成了 3。

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/courses/dsa-17"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/path-zh.png" width="100%" alt="数据结构与算法第 17 章，逐步观察最短路的距离表"></a>

## 给老师的一节短练习

1. 课前打印[六张自测卡](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/cards-zh.pdf)。沿虚线剪开，每组领一张，也可以在投影上直接点答案。
2. 先让同学圈出选项，再两人互相解释。选了同一个答案，也要说出判断依据。
3. 扫卡片上的码，点原来选的答案看反馈。再做完整推演，写下最容易出错的那一步。
4. 用[练习册](https://sirizhao.github.io/code-trail/worksheets/zh.pdf)挑一页留作课后练习，或从[模拟卷目录](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md)选同一科目的另一套卷。学生自己保留学习记录。

<p align="center"><a href="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/quiz-zh.png"><img width="45%" src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/quiz-zh.png" alt="发到班群的 Python 猜输出挑战图"></a>　<a href="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/poster-zh.png"><img width="45%" src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/poster-zh.png" alt="教室里张贴的六科自测海报"></a></p>

[保存挑战图](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/quiz-zh.png) · [保存选科海报](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/poster-zh.png) · [英文自测卡](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/cards-en.pdf)

## 下次从哪儿继续？

[学习台](https://sirizhao.github.io/code-trail/?lang=zh)可以接着上次的进度练。[错题本](https://sirizhao.github.io/code-trail/?lang=zh#/review?tab=mistakes)里找做过却丢分的题。换设备前，在设置里导出记录。代码、学习记录和个人信息都不用发到公开仓库。

<a href="https://sirizhao.github.io/code-trail/?lang=zh"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/home-zh.png" width="100%" alt="从学习台进入当前课程、备考中心和算法练习"></a>

[选一门新课](https://sirizhao.github.io/code-trail/learn/) · [从编程第一周开始](https://sirizhao.github.io/code-trail/?lang=zh#/plans/first-week?language=python) · [获取程序和打印材料](https://github.com/SiriZhao/code-trail)

[新手指南](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/index.md) · [带一节上机课](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/teach.md)
