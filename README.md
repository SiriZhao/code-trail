<h1 align="center"><a href="https://sirizhao.github.io/code-trail/learn/"><picture><source media="(max-width: 640px), (min-width: 768px) and (max-width: 899px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/compact-zh.png"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/cover-zh.png" width="100%" alt="CodeTrail 码途 · 课后练代码，考前做整卷。选一门课试试，免注册"></picture></a></h1>

<p align="center">
  <a href="https://sirizhao.github.io/code-trail/learn/"><strong>选科</strong></a> ·
  <a href="https://sirizhao.github.io/code-trail/?lang=zh#/bank">题库</a> ·
  <a href="https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md">试卷</a> ·
  <a href="https://github.com/SiriZhao/code-trail/blob/showcase/start-zh.md">导览</a> ·
  <a href="https://github.com/SiriZhao/code-trail/blob/showcase/README.md"><strong>English</strong></a>
</p>

用 **CodeTrail 码途** 在浏览器里写代码、跑测试、做限时模拟卷。看看哪一步丢了分，改完再试。免注册，中英文共用进度。

## Python 会把零分改成 -1 吗？

`a` 的成绩是 0，`c` 还没录入。猜猜程序会打印什么，**点一个答案看讲解**。

~~~python
marks = {"a": 0,
         "b": None}
x = marks.get("a", -1)
y = marks.get("c", -1)
print(x, y)
~~~

<p align="center"><a href="https://sirizhao.github.io/code-trail/learn/python/#pick-a"><picture><source media="(max-width: 640px), (min-width: 768px) and (max-width: 899px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/choice-a.png"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/answer-a.png" width="31%" alt="A -1 -1"></picture></a> <a href="https://sirizhao.github.io/code-trail/learn/python/#pick-b"><picture><source media="(max-width: 640px), (min-width: 768px) and (max-width: 899px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/choice-b.png"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/answer-b.png" width="31%" alt="B 0 -1"></picture></a> <a href="https://sirizhao.github.io/code-trail/learn/python/#pick-c"><picture><source media="(max-width: 640px), (min-width: 768px) and (max-width: 899px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/choice-c.png"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/answer-c.png" width="31%" alt="C 0 None"></picture></a></p>

如果换成 `marks["a"] or -1`，结果还一样吗？[继续做三步推演](https://sirizhao.github.io/code-trail/?lang=zh#/exams/python?task=pen-python-truth)，再帮老师写个[补考登记程序](https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-python-attempts)，别把考了零分的同学漏掉。

**换一科试试** [C 指针](https://sirizhao.github.io/code-trail/learn/c/) · [C++ 引用](https://sirizhao.github.io/code-trail/learn/cpp/) · [Java 集合](https://sirizhao.github.io/code-trail/learn/java/) · [SQL 左连接](https://sirizhao.github.io/code-trail/learn/sql/) · [数据结构](https://sirizhao.github.io/code-trail/learn/dsa/)

## 顺序排对了，为什么只有 7 分？

把 7 插进顺序表 `[3, 5, 8, 9, 12]` 的下标 2。最后一行写对能拿 4 分，另外 6 分要看你先挪了谁、一共挪了几个。下面是一次真实作答。

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/exams/dsa?task=pen-dsa-insert"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: reduce), (min-width: 768px) and (max-width: 899px) and (prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-compact-zh.png"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-zh.png"><source media="(max-width: 640px), (min-width: 768px) and (max-width: 899px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-compact-zh.gif"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-zh.gif" width="100%" alt="顺序表插入实录。把移动次数从 5 改成 3，得分从 7 分变为 10 分。点开做同一道题"></picture></a>

**[自己做一遍](https://sirizhao.github.io/code-trail/?lang=zh#/exams/dsa?task=pen-dsa-insert)** · [试试树的三种遍历](https://sirizhao.github.io/code-trail/?lang=zh#/exams/dsa?task=pen-dsa-traversal) · [回到错题本](https://sirizhao.github.io/code-trail/?lang=zh#/review?tab=mistakes)

<details>
<summary>查看图文讲解和得分变化</summary>

第一次填了 5 次移动，第二步得 0 分。下标 0 和 1 的元素不用动，只有 12、9、8 依次向右挪。把 5 改成 3，另外两步原样保留，重新提交从 **7/10** 变成 **10/10**，这一题随即移出错题本。

[看第 2 步的批改截图](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-zh.png) · [读顺序表所在章节](https://sirizhao.github.io/code-trail/?lang=zh#/courses/dsa-1)

</details>

## 这周在学什么？

[课程目录](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md)覆盖 41 门课、944 章。可以先挑一道和作业相似的题。全站共 **3,064 道独立练习**，同一题的多种语言写法只算一次。

| 先自测 | 再练一道 | 做整卷 |
| --- | --- | --- |
| [C 指针](https://sirizhao.github.io/code-trail/learn/c/) | [交换两个数](https://sirizhao.github.io/code-trail/?lang=zh#/practice/orig-pointer-swap) | [期中 A](https://sirizhao.github.io/code-trail/?lang=zh#/exams/c?paper=c.mid-a) |
| [Python 字典](https://sirizhao.github.io/code-trail/learn/python/) | [补考登记里的零分](https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-python-attempts) | [期中 A](https://sirizhao.github.io/code-trail/?lang=zh#/exams/python?paper=python.mid-a) |
| [C++ 引用](https://sirizhao.github.io/code-trail/learn/cpp/) | [给及格名单盖章](https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-cpp-counters) | [期末 B](https://sirizhao.github.io/code-trail/?lang=zh#/exams/cpp?paper=cpp.end-b) |
| [Java 集合](https://sirizhao.github.io/code-trail/learn/java/) | [按学号退课](https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-java-unregister) | [期末 A](https://sirizhao.github.io/code-trail/?lang=zh#/exams/java?paper=java.end-a) |
| [SQL 连接](https://sirizhao.github.io/code-trail/learn/sql/) | [教室预约冲突](https://sirizhao.github.io/code-trail/?lang=zh#/practice/sql-rooms-clashes) | [期中 B](https://sirizhao.github.io/code-trail/?lang=zh#/exams/sql?paper=sql.mid-b) |
| [数据结构](https://sirizhao.github.io/code-trail/learn/dsa/) | [三种树遍历](https://sirizhao.github.io/code-trail/?lang=zh#/exams/dsa?task=pen-dsa-traversal) | [期末 A](https://sirizhao.github.io/code-trail/?lang=zh#/exams/dsa?paper=dsa.end-a) |
| [JavaScript](https://sirizhao.github.io/code-trail/learn/javascript/) | [零分钟算提交吗](https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-javascript-duration) | [期中 B](https://sirizhao.github.io/code-trail/?lang=zh#/exams/javascript?paper=javascript.mid-b) |
| [CSS 盒模型](https://sirizhao.github.io/code-trail/learn/css/) | [给表格隔行上色](https://sirizhao.github.io/code-trail/?lang=zh#/practice/css-lab-campus-stripes) | [期末 B](https://sirizhao.github.io/code-trail/?lang=zh#/exams/css?paper=css.end-b) |
| [R 缺失值](https://sirizhao.github.io/code-trail/learn/r/) | [累计读数遇到缺测](https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-r-gaps) | [期末 A](https://sirizhao.github.io/code-trail/?lang=zh#/exams/r?paper=r.end-a) |

<details>
<summary><strong>展开全部 41 门课，点科目做一分钟自测</strong></summary>

**浏览器内运行** [C](https://sirizhao.github.io/code-trail/learn/c/) · [C++](https://sirizhao.github.io/code-trail/learn/cpp/) · [Python](https://sirizhao.github.io/code-trail/learn/python/) · [JavaScript](https://sirizhao.github.io/code-trail/learn/javascript/) · [TypeScript](https://sirizhao.github.io/code-trail/learn/typescript/) · [Ruby](https://sirizhao.github.io/code-trail/learn/ruby/) · [PHP](https://sirizhao.github.io/code-trail/learn/php/) · [SQL](https://sirizhao.github.io/code-trail/learn/sql/)

**网页实作与算法** [HTML](https://sirizhao.github.io/code-trail/learn/html/) · [CSS](https://sirizhao.github.io/code-trail/learn/css/) · [数据结构](https://sirizhao.github.io/code-trail/learn/dsa/)

**在线运行 · B 到 H** [Bash](https://sirizhao.github.io/code-trail/learn/bash/) · [Clojure](https://sirizhao.github.io/code-trail/learn/clojure/) · [COBOL](https://sirizhao.github.io/code-trail/learn/cobol/) · [C#](https://sirizhao.github.io/code-trail/learn/csharp/) · [D](https://sirizhao.github.io/code-trail/learn/d/) · [Dart](https://sirizhao.github.io/code-trail/learn/dart/) · [Elixir](https://sirizhao.github.io/code-trail/learn/elixir/) · [Erlang](https://sirizhao.github.io/code-trail/learn/erlang/) · [Fortran](https://sirizhao.github.io/code-trail/learn/fortran/) · [F#](https://sirizhao.github.io/code-trail/learn/fsharp/) · [Go](https://sirizhao.github.io/code-trail/learn/go/) · [Groovy](https://sirizhao.github.io/code-trail/learn/groovy/) · [Haskell](https://sirizhao.github.io/code-trail/learn/haskell/)

**在线运行 · J 到 Z** [Java](https://sirizhao.github.io/code-trail/learn/java/) · [Julia](https://sirizhao.github.io/code-trail/learn/julia/) · [Kotlin](https://sirizhao.github.io/code-trail/learn/kotlin/) · [Common Lisp](https://sirizhao.github.io/code-trail/learn/lisp/) · [Lua](https://sirizhao.github.io/code-trail/learn/lua/) · [Nim](https://sirizhao.github.io/code-trail/learn/nim/) · [Objective-C](https://sirizhao.github.io/code-trail/learn/objc/) · [OCaml](https://sirizhao.github.io/code-trail/learn/ocaml/) · [GNU Octave](https://sirizhao.github.io/code-trail/learn/octave/) · [Pascal](https://sirizhao.github.io/code-trail/learn/pascal/) · [Perl](https://sirizhao.github.io/code-trail/learn/perl/) · [R](https://sirizhao.github.io/code-trail/learn/r/) · [Rust](https://sirizhao.github.io/code-trail/learn/rust/) · [Scala](https://sirizhao.github.io/code-trail/learn/scala/) · [Swift](https://sirizhao.github.io/code-trail/learn/swift/) · [Visual Basic .NET](https://sirizhao.github.io/code-trail/learn/vb/) · [Zig](https://sirizhao.github.io/code-trail/learn/zig/)

自测无需发送程序。在线运行代码需要额外确认，第三方服务可能不可用。

</details>

### 想先跑一段代码？

[一份名单，两个版本](https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-python-roster-copy)里有两组同学。复制名单，把第一组最后一人调到第二组开头。打印新旧两份名单时，原件也跟着变了吗？

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-python-roster-copy"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/lab-zh.png" width="100%" alt="Python 双份名单上机题。深色编辑器显示参考写法和通过的本地测试"></a>

[打开这道 Python 上机题](https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-python-roster-copy) · [查找教室预约冲突](https://sirizhao.github.io/code-trail/?lang=zh#/practice/sql-rooms-clashes) · [给实验表隔行上色](https://sirizhao.github.io/code-trail/?lang=zh#/practice/css-lab-campus-stripes)

第一次上机？跟着[十分钟导览](https://github.com/SiriZhao/code-trail/blob/showcase/start-zh.md)把一份只通过 5 组测试的程序改到 8 组全过。想每周接着练，可以选[12 套计划](https://sirizhao.github.io/code-trail/?lang=zh#/plans)中的 [C 语言十二讲](https://sirizhao.github.io/code-trail/?lang=zh#/plans/c?language=c)或[校园数据库十二周](https://sirizhao.github.io/code-trail/?lang=zh#/plans/sql-campus?language=sql)。

## 考前做一套，课上发一张

**[Python 期中 A 卷](https://sirizhao.github.io/code-trail/?lang=zh#/exams/python?paper=python.mid-a)** 有 8 题、100 分。刚才的零分判断也在里面。可以计时 60 分钟，也可以不限时。交卷后看每一步的得分，再从错题本重练。

<details>
<summary>预览试卷结构和手机选卷界面</summary>

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/exams/python?paper=python.mid-a"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/exam-zh.png" width="100%" alt="Python 期中 A 卷的题型、分值和计时选项"></a>

<p align="center"><a href="https://sirizhao.github.io/code-trail/?lang=zh#/exams/python"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/mobile-zh.png" width="318" alt="在手机上选 Python 模拟卷"></a></p>

</details>

| 用途 | 中文 | English |
| --- | --- | --- |
| 一张 A4 剪成 6 张随堂自测卡 | [题卡 PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/cards-zh.pdf) | [Quiz cards](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/cards-en.pdf) |
| 41 科各一页，带可点击目录 | [练习册 PDF](https://sirizhao.github.io/code-trail/worksheets/zh.pdf) | [Workbook](https://sirizhao.github.io/code-trail/worksheets/en.pdf) |
| 166 套空白模拟卷，按科打印 | [中文卷 ZIP](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0-rc.1/code-trail-v2.2.0-rc.1-exams-zh.zip) | [Exams ZIP](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0-rc.1/code-trail-v2.2.0-rc.1-exams-en.zip) |

把[猜输出挑战图](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/quiz-zh.png)发到班群，或在教室贴一张[选科海报](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/poster-zh.png)。题卡可以直接点选答案，打印后扫码做题。试卷 ZIP 解压后打开 `index.html` 选卷。

[打开学习台](https://sirizhao.github.io/code-trail/?lang=zh) · [按科挑一套卷](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md) · [课堂活动和实机截图](https://github.com/SiriZhao/code-trail/blob/showcase/start-zh.md)

## 使用与下载

**代码在哪儿运行？** C、C++、Python、JavaScript、TypeScript、Ruby、PHP 和 SQL 在浏览器内运行，HTML 和 CSS 可直接预览。另 30 门语言需要第三方服务，只有确认后才会发送代码和输入。服务可能不可用，也可能保留提交，请勿输入个人资料。

**换设备怎么接着练？** 进度保存在当前浏览器。换设备、域名或端口前，在设置里导出记录，再到新环境导入。答案和评分规则可以在浏览器查看，模拟卷用于自测，本机成绩不能证明考试身份。

<details>
<summary><strong>下载 2.2.0-rc.1 预发行版，在本机打开学习台</strong></summary>

1. 下载[站点 ZIP](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0-rc.1/code-trail-v2.2.0-rc.1-pages.zip)，用 [SHA256SUMS](https://github.com/SiriZhao/code-trail/blob/main/SHA256SUMS) 核对文件，也可以按[站点清单](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0-rc.1/code-trail-v2.2.0-rc.1-pages.json)逐项验证。
2. 解压到空的 `code-trail/` 目录，确认目录下直接有 `index.html`。在它的上一级目录运行 `python -m http.server 8000 --bind 127.0.0.1`。
3. 打开[本机学习台](http://127.0.0.1:8000/code-trail/)。直接双击 HTML 无法加载模块。GitHub 自动生成的 Source code 压缩包仅含发行说明、校验文件和部署流程。

</details>

此仓库用于产品发行和反馈。完整开发工程在私有仓库维护，浏览器收到的程序和教材仍可查看。旧版 v2.0.0 和 v2.1.0 的既有许可不变。纠错时请附上题号、界面语言、浏览器版本与复现步骤，隐去个人信息。

[预发行版与下载](https://github.com/SiriZhao/code-trail/releases/tag/v2.2.0-rc.1) · [问题反馈](https://github.com/SiriZhao/code-trail/issues) · [反馈指南](https://github.com/SiriZhao/code-trail/blob/main/CONTRIBUTING.md) · [MIT 许可](https://github.com/SiriZhao/code-trail/blob/main/LICENSE) · [第三方声明](https://github.com/SiriZhao/code-trail/blob/main/THIRD_PARTY.txt) · [English](https://github.com/SiriZhao/code-trail/blob/showcase/README.md)
