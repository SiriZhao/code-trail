# CodeTrail 码途

[开始练习](https://sirizhao.github.io/code-trail/learn/) · [打开学习台](https://sirizhao.github.io/code-trail/) · [Study in English](https://sirizhao.github.io/code-trail/learn/en/) · [下载 2.2.0-rc.1 预发行版](https://github.com/SiriZhao/code-trail/releases/tag/v2.2.0-rc.1)

从一道题开始。先在纸上写出结果，再打开同一章的编程练习运行验证。中英文共用题号、测试和本机学习进度。无需注册。

**41 条学习路径 · 944 章 · 3,064 道练习 · 166 套模拟卷**

## 课堂与自学

| 材料 | 中文 | English |
| --- | --- | --- |
| 课堂练习册 · Workbook | [打开 PDF](https://sirizhao.github.io/code-trail/worksheets/zh.pdf) | [Open PDF](https://sirizhao.github.io/code-trail/worksheets/en.pdf) |
| 空白模拟卷 · Mock exams | [下载中文试卷 ZIP](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0-rc.1/code-trail-v2.2.0-rc.1-exams-zh.zip) | [Download English exams ZIP](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0-rc.1/code-trail-v2.2.0-rc.1-exams-en.zip) |

解压试卷后打开目录页，可离线打印。扫描卷上的二维码回到对应练习。模拟卷用于自测，浏览器可查看答案和判分规则，本机分数不能证明考试身份或防止作弊。

C、C++、Python、JavaScript、TypeScript、SQL、Ruby 和 PHP 在浏览器内运行。另 30 门语言需要第三方运行服务。只有你在界面确认后才会发送代码和输入。第三方可能保留提交，服务也可能暂时不可用，请勿提交个人资料。

## 在本机使用

1. 下载 [站点 ZIP](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0-rc.1/code-trail-v2.2.0-rc.1-pages.zip)，按 [SHA256SUMS](SHA256SUMS) 核对。也可以用[站点清单](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0-rc.1/code-trail-v2.2.0-rc.1-pages.json)逐个验证文件。
2. 将 ZIP 解压到空的 `code-trail/` 目录，确认其中直接包含 `index.html`。在它的上一级目录执行以下命令。

```sh
python -m http.server 8000 --bind 127.0.0.1
```

3. 打开[本机学习台](http://127.0.0.1:8000/code-trail/)。直接双击 HTML 无法加载模块。不同域名或端口的进度彼此独立，切换前请在设置中导出记录。

GitHub 自动生成的 Source code 压缩包仅含本仓的发行说明、校验文件和部署流程。运行学习台请使用上面的站点 ZIP。此版本为预发行版，反馈请附上题号、界面语言、浏览器版本和复现步骤。

## 版本与许可

这里提供静态发行、下载校验和[问题反馈](https://github.com/SiriZhao/code-trail/issues)。完整开发工程在私有仓库维护。旧版 v2.0.0 和 v2.1.0 的既有许可不变。浏览器收到的程序和教材仍可查看。请查阅 [MIT 许可](LICENSE)、[第三方声明](THIRD_PARTY.txt)和[反馈指南](CONTRIBUTING.md)。

## English

[Open the workspace](https://sirizhao.github.io/code-trail/?lang=en) or use the English workbook and mock exams above. For local study, download the [site ZIP](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0-rc.1/code-trail-v2.2.0-rc.1-pages.zip), compare its SHA-256 with [SHA256SUMS](SHA256SUMS), and extract it into `code-trail/`. Run the command above from the parent directory. Export progress before switching origins.

Eight runtimes run locally. Online runners require your confirmation, may retain submissions and can be unavailable. Practice answers and local scores are visible in the browser. This repository distributes the static product. Development takes place privately. Earlier versions retain their original MIT terms and third-party notices.
