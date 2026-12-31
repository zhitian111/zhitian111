<p><picture>
  <source media="(max-width: 767px)" srcset="./assets/mobile.svg">
  <img width="100%" src="./assets/overview.svg" alt="zhitian111 · Systems programming · fastfetch · WaterOS · RISC-V64 / LoongArch64 · Neovim · Tokyo Night">
</picture></p>

<p>你好，我是 zhitian。我在山东大学学的是人工智能。我把本科期间做过的一部分<a href="https://github.com/zhitian111/SDUCS-experiment-homework-reference-answer">实验和作业</a>放在了这里，像计算机视觉、自然语言处理这几门课，除了代码之外还附了当时写的报告。</p>

<p>我平时玩游戏比较多，偶尔也会写点<a href="https://github.com/zhitian111/GamesIvePlayed">评测</a>。有的游戏玩完好几年了还会回来补一篇，比如<a href="https://github.com/zhitian111/GamesIvePlayed/blob/main/%F0%9F%94%B4%E3%80%90%E7%A5%9E%E4%BD%9C%E3%80%91%E6%AD%A4%E7%94%9F%E5%BF%85%E7%8E%A9%E2%AD%90%E2%AD%90%E2%AD%90%E2%AD%90%E2%AD%90/Hollow%20Knight.md">《空洞骑士》</a>，我就是在通关了它的续作《丝之歌》之后才想起来写的。</p>

<p><strong><code>❯ ls ~/projects</code></strong>　我做过的几个项目</p>

<p><strong><a href="https://github.com/zhitian111/WaterOS">WaterOS</a></strong>　我和队友参加 2026 年全国大学生操作系统设计赛时，用 Rust 写了一个操作系统内核。比如你同时开了好几个程序，给每个程序分多少内存、让哪个程序先运行，这些事都归内核管。 <sub><a href="https://github.com/zhitian111/WaterOS/blob/main/os/src/main.rs">内核入口 ↗</a></sub></p>

<p><strong><a href="https://github.com/zhitian111/os_cookbook">OS Cookbook</a></strong>　山东大学操作系统课的 11 个实验，用 C 或者 Rust 都能做。举个例子，最后一个实验里有个现成的文本编辑器。你在里面打几个字，按一下保存。至于怎么把这几个字写到硬盘上，下次打开文件还能读出来，就得你自己写代码实现了。 <sub><a href="https://github.com/zhitian111/os_cookbook/blob/main/docs/lab-manual.pdf">实验指导书 ↗</a></sub></p>

<p><strong><a href="https://github.com/zhitian111/Armischestra">Armischestra</a></strong>　我给机械臂写了个动作编辑器，可以在电脑上安排它什么时候去拿什么东西，放到哪儿。我用它排了一出纸偶戏，讲一只猫和一条龙打架。连血条都是纸做的，掉一格血，机械臂就得过去吸走一个红方块。 <sub><a href="https://github.com/zhitian111/Armischestra/blob/main/docs/%E4%BF%AE%E9%9B%B7%E5%BE%B7%E7%9A%84%E6%9C%80%E5%90%8E%E4%B8%80%E4%B8%B2%E5%9B%A2%E5%AD%90.md">剧本 ↗</a></sub></p>

<p><strong><a href="https://github.com/zhitian111/CardNH">CardNH</a></strong>　我做的一个网页集卡游戏。卡片上的物品、方块和生物都来自《我的世界》的模组，也就是玩家给游戏做的扩展。抽到哪个模组的卡，就能解锁那个模组的专属卡包。玩这个不用装《我的世界》。 <sub><a href="https://github.com/zhitian111/CardNH/blob/main/docs/mod-covers.png">卡包封面 ↗</a></sub></p>

<p><picture>
  <source media="(max-width: 767px)" srcset="./assets/languages-sm.svg">
  <img width="100%" src="./assets/languages.svg" alt="语言分布（共 19 个仓库） · Python ×12, Shell ×10, Java ×7, JavaScript ×6, HTML ×5, CSS ×5, Rust ×3, C ×3, CMake ×2, C++ ×1, Lua ×1, Vue ×1">
</picture><br><sub>每种语言旁边的数字，是我用到这门语言的公开仓库数。</sub></p>

<details>
<summary><code>tree ~</code>　其他 10 个项目和课程资料</summary>

<p><strong><code>❯ ls ~/systems</code>　内核与实验</strong></p>
<p><strong><a href="https://github.com/zhitian111/wateros_user_mode_program">WaterOS 用户态</a></strong>　WaterOS 是我和队友参加比赛写的操作系统内核。这里放的是早期在它上面跑的一些小程序，比如故意让程序去访问一块不属于它的内存，看看内核会怎么处理。 <sub><a href="https://github.com/zhitian111/wateros_user_mode_program/blob/main/src/bin/009_user_shell.rs">命令行程序 ↗</a></sub></p>
<p><strong><a href="https://github.com/zhitian111/handout-for-wateros">WaterOS 讲义</a></strong>　我和队友准备参加操作系统设计赛的时候，大家之前接触过的东西不太一样，我就写了这份讲义。从怎么用 Linux 命令行、怎么用 Git 一起写代码讲起，后面才讲怎么把内核运行起来。练习题也是我自己出的。 <sub><a href="https://github.com/zhitian111/handout-for-wateros/blob/main/10-%E6%9C%80%E5%B0%8F%E5%8F%AF%E8%BF%90%E8%A1%8C%E5%86%85%E6%A0%B8-%E5%9C%A8QEMU%E9%87%8C%E8%B7%91%E8%B5%B7%E6%9D%A5.md">第 10 讲 ↗</a></sub></p>
<p><strong><code>❯ ls ~/lab</code>　开发工具与实验项目</strong></p>
<p><strong><a href="https://github.com/zhitian111/nvim-configs-of-zhitian111">Neovim</a></strong>　我平时用 Neovim 写代码。把配置放在这儿，一是换电脑的时候不用重新配一遍，二是方便把我觉得好用的一些插件和设置分享给朋友。 <sub><a href="https://github.com/zhitian111/nvim-configs-of-zhitian111/blob/main/lua/plugins/plugins-setup.lua">插件列表 ↗</a></sub></p>
<p><strong><a href="https://github.com/zhitian111/Not-a-Diagnosis">Not-a-Diagnosis</a></strong>　这是我做的一次课程大作业。给模型看一小块包含肺结节的三维 CT 图像，让它判断这个结节更可能是良性的还是恶性的。仓库里有训练和测试用的代码，也写了个界面看结果。</p>
<p><strong><a href="https://github.com/zhitian111/VistionTextCrossModelRetrivelByGAT">图文检索</a></strong>　给一张照片，从一堆句子里找出描述这张照片的那几句，反过来也可以拿一句话找照片。我试着用图神经网络来做这件事，报告里有实际搜出来的结果。 <sub><a href="https://github.com/zhitian111/VistionTextCrossModelRetrivelByGAT/blob/main/docs/reports/multimodal-final-report.md">实验报告 ↗</a></sub></p>
<p><strong><a href="https://github.com/zhitian111/VisualizationGroupWork">山大青岛校区地图</a></strong>　这是我们上数据可视化课做的小组作业。选一栋山东大学青岛校区的楼，就能在地图上看到从这栋楼到各个人防工程的路线。其中两条路我们还配了沿途拍的照片。</p>
<p><strong><code>❯ cd ~/games &amp;&amp; ls</code>　Minecraft 与游戏</strong></p>
<p><strong><a href="https://github.com/zhitian111/me-reshuffle">ME Reshuffle</a></strong>　《我的世界》有个叫 Applied Energistics 2 的模组，可以把游戏里的物品存在盘上。同一种物品经常分散在好几张盘上。我给游戏加了两个整理存储盘的工具，一个管物品，一个管流体。整理之前可以先看看能腾出来几张盘。 <sub><a href="https://github.com/zhitian111/me-reshuffle/blob/main/src/reshuffle284/Packing.java">整理算法 ↗</a></sub></p>
<p><strong><a href="https://github.com/zhitian111/gtnh-ae2-patch">GTNH AE2 Patch</a></strong>　GT New Horizons 是《我的世界》的一个整合包，里面装了很多玩家给游戏写的扩展。其中有套仓储系统，每次自动补货都要反复查库存，东西多了服务器就容易卡。我给它写了个补丁，减少重复查询。 <sub><a href="https://github.com/zhitian111/gtnh-ae2-patch/blob/main/src/GTNH284AutoSnapshot.java">库存查询代码 ↗</a></sub></p>
<p><strong><a href="https://github.com/zhitian111/chat-bubble">Chat Bubble</a></strong>　我用 Godot 做的一个模拟回消息的小游戏。好几个人同时给你发消息，你得选先回谁、回哪句话。每个聊天窗口都在倒计时，回晚了有可能被拉黑。 <sub><a href="https://github.com/zhitian111/chat-bubble/blob/main/chat_board.gd">聊天界面代码 ↗</a></sub></p>
<p><strong><a href="https://github.com/zhitian111/GamesIvePlayed">游戏评测</a></strong>　这里存的是我玩过的一些游戏的评测和体会。我会记一下玩了多长时间、玩到了哪儿，再写写我自己觉得好玩和不好玩的地方。主观性极强。</p>
<p><strong><code>❯ ls ~/os_cookbook/docs</code>　山东大学操作系统实验</strong></p>
<p><a href="https://github.com/zhitian111/os_cookbook/blob/main/docs/lab-manual.pdf">实验指导书</a> · <a href="https://github.com/zhitian111/os_cookbook/blob/main/docs/lab-requirements.pdf">实验任务书</a> · <a href="https://github.com/zhitian111/os_cookbook/blob/main/docs/spec.pdf">内核功能规范</a></p>

</details>

<details>
<summary><code>cat stack.toml</code>　工具、架构和语言统计</summary>

<p><code>操作系统</code>　WaterOS 用 Rust 编写，支持 RISC-V64 和 LoongArch64 两种处理器架构。</p>
<p><code>调试</code>　用 QEMU 在电脑上模拟目标机器，用 GDB 一步一步跟着内核的代码跑。</p>
<p><code>编辑器</code>　Neovim，配置用 Lua 写，插件用 packer 管理。</p>
<p><code>游戏</code>　用 Godot 和 GDScript 做小游戏，用 Java 给《我的世界》写模组。</p>
<p><code>机器学习</code>　用 Python 做过三维图像分类和图文检索实验。</p>
<p><sub>2026-12-31 · GitHub 语言统计，数字为包含该语言的公开仓库数。排除了 Fork 和主页仓库。</sub></p>
<p><code>Python ×12</code> <code>Shell ×10</code> <code>Java ×7</code> <code>JavaScript ×6</code> <code>HTML ×5</code> <code>CSS ×5</code> <code>Batchfile ×3</code> <code>Rust ×3</code> <code>C ×3</code> <code>Makefile ×3</code> <code>METAFONT ×2</code> <code>Assembly ×2</code> <code>Linker Script ×2</code> <code>CMake ×2</code> <code>Vue ×1</code> <code>TypeScript ×1</code> <code>GDScript ×1</code> <code>PowerShell ×1</code> <code>Lua ×1</code> <code>TeX ×1</code> <code>C++ ×1</code> <code>VHDL ×1</code> <code>MATLAB ×1</code> <code>TSQL ×1</code> <code>Wolfram Language ×1</code> <code>Pascal ×1</code> <code>Standard ML ×1</code> <code>Stata ×1</code></p>

</details>

<details>
<summary><code>git log --oneline</code>　项目的几次更新</summary>

<p><code>2026-12-25</code>　<a href="https://github.com/zhitian111/Armischestra/commit/0049284c3079641dcffc5c7b529fc1de1545291b">0049284</a>　<strong>Armischestra</strong>　机械臂可以演示洗牌了，演出速度也能调。</p>
<p><code>2026-12-22</code>　<a href="https://github.com/zhitian111/gtnh-ae2-patch/commit/769f4905b24dadd36466dab89b798db8f06075fc">769f490</a>　<strong>gtnh-ae2-patch</strong>　仓储系统有无限电源时，补丁第 4 版会跳过不必要的供电检查。</p>
<p><code>2026-12-21</code>　<a href="https://github.com/zhitian111/me-reshuffle/commit/43018ffbd2d93b3a008dfacd031df985037fa934">43018ff</a>　<strong>me-reshuffle</strong>　整理游戏里的存储盘之前，可以先在模拟的库存上测试。</p>
<p><code>2026-12-18</code>　<a href="https://github.com/zhitian111/os_cookbook/commit/6c0ec838c278888703c0f0da998c117ecb6cd6a9">6c0ec83</a>　<strong>os_cookbook</strong>　操作系统实验的参考截图可以按实验编号和指导书页码查了。</p>
<p><code>2026-12-15</code>　<a href="https://github.com/zhitian111/CardNH/commit/e0dc35d04c9db31f736928ab4dce3aec50a94b2b">e0dc35d</a>　<strong>CardNH</strong>　导入旧版物品图标时，保留原来那张卡的编号。</p>
<p><code>2026-09-21</code>　<a href="https://github.com/zhitian111/WaterOS/commit/5b2c482e5185681ebcfcfbdd5ab069aaf30c3955">5b2c482</a>　<strong>WaterOS</strong>　外设完成操作后，通过中断通知内核。</p>

</details>

<details>
<summary><code>cat interests.md</code>　我玩过的一些游戏</summary>

<p><a href="https://github.com/zhitian111/GamesIvePlayed/blob/main/%F0%9F%94%B4%E3%80%90%E7%A5%9E%E4%BD%9C%E3%80%91%E6%AD%A4%E7%94%9F%E5%BF%85%E7%8E%A9%E2%AD%90%E2%AD%90%E2%AD%90%E2%AD%90%E2%AD%90/Hollow%20Knight.md">空洞骑士</a>　这是一款要自己慢慢摸索地图的动作游戏。我自己玩的时候觉得跑图很有意思，后来去看别人怎么用尽量短的时间通关，才知道有些地方还可以这么走。</p>
<p><a href="https://github.com/zhitian111/GamesIvePlayed/blob/main/%F0%9F%94%B4%E3%80%90%E7%A5%9E%E4%BD%9C%E3%80%91%E6%AD%A4%E7%94%9F%E5%BF%85%E7%8E%A9%E2%AD%90%E2%AD%90%E2%AD%90%E2%AD%90%E2%AD%90/Journey.md">风之旅人</a>　这个游戏里你可能会碰到一个不认识的玩家，两个人可以一起走一段路。我碰到的那个人从沙漠一直陪我走到了雪山。后来我掉线了，最后一段路是自己走的。</p>
<p><a href="https://github.com/zhitian111/GamesIvePlayed/blob/main/%F0%9F%9F%A1%E3%80%90%E4%BD%B3%E4%BD%9C%E3%80%91%E5%80%BC%E5%BE%97%E4%B8%80%E8%AF%95%E2%AD%90%E2%AD%90%E2%AD%90/PICO%20PARK.md">PICO PARK</a>　这是个要好几个人配合才能过关的游戏。我通了两遍，评测就写了两句话。“人越多越好玩，越不想着通关越好玩👍 就是有点儿短”</p>
<p><a href="https://github.com/zhitian111/GamesIvePlayed/blob/main/%F0%9F%9F%A0%E3%80%90%E4%BC%98%E4%BD%9C%E3%80%91%E7%9C%BC%E5%89%8D%E4%B8%80%E4%BA%AE%E2%AD%90%E2%AD%90%E2%AD%90%E2%AD%90/%C3%96oo.md">Öoo</a>　一个用炸弹解谜的小游戏。通关之后我嫌它有点儿短，后来听说还有隐藏关，那个时候我已经把游戏卸了。</p>
<p><a href="https://github.com/zhitian111/GamesIvePlayed">其他游戏评测 ↗</a></p>

</details>
