# Tokyo Night · Rooftop Terminal

打开 `preview.html` 即可预览。把浏览器窗口缩到 767 像素或更窄可以查看竖版。系统开启“减少动态效果”时，光标与灯光保持静止。

## 替换示例内容

编辑 `profile.json`，在项目目录执行 `python3 build.py`。只需要 Python 3 标准库。

- `title` 是窗口标题，`name` 是 `whoami` 的输出。`fetch` 的四个字段用于首图的 fastfetch 展示。
- `projects` 填写首页精选仓库的名称，需和 `collections` 中的仓库名对应。其他仓库自动归入折叠区。项目简介中可用反引号标记命令。
- `bio` 是自我介绍，`github_user` 决定所有仓库链接的账号。
- `collections` 按组存放仓库名、显示名和简介。`lab_links` 指向 os_cookbook 资料。
- `bio_links` 把简介中的关键词链接到对应仓库。
- `references` 按仓库名填写链接标题和 main 分支上的相对路径，生成源码、剧本和文档直达链接。
- `reviews` 每项填写游戏名、GamesIvePlayed 仓库中的相对路径和评测摘句。
- `stack` 和 `interests` 分别配置技术栈与兴趣。

## GitHub 数据

`github.json` 是公开仓库快照。更新时填写统计日期、含 Fork 的公开仓库数和精选提交。每条提交依次填写仓库名、日期、完整 SHA 和中文摘要。提交可能来自不同贡献者。生成脚本离线运行，项目数与提交条数随配置重新计算。

## 语言图标

GitHub Actions 每天北京时间 08:17 定时检查，数据改变或进入新月份才更新快照并提交。也可以在 Actions 页手动运行 Refresh profile languages。

在已登录 GitHub CLI 的环境运行 `python3 refresh_languages.py` 获取公开仓库的 GitHub Languages 数据，然后运行 `python3 build.py` 生成主页。日常构建使用 languages.json 的离线快照。采样排除了 Fork、私有仓库和同名主页仓库。字节数包含仓库里的其他贡献者和示例代码，不等于个人熟练度。

`ls ~/languages` 只显示快照和 assets/nerd-icons.json 共有的条目，按出现仓库数降序排列，同数按字节数排序，最多展示 12 种。图标旁的数字是使用这门语言的仓库数，色条长度是该数量占采样仓库总数的比例。其余类型见展开的技术栈清单。图标来自 [Nerd Fonts 3.4.0](https://github.com/ryanoasis/nerd-fonts/tree/v3.4.0) 的 Symbols Nerd Font，使用 Devicon 字形轮廓。许可见 licenses 目录。

## 生成文件

使用 Python 3.10 或更新版本运行脚本。GitHub 主页展示只需 README.md、assets/overview.svg、assets/mobile.svg、assets/languages.svg 和 assets/languages-sm.svg。preview.html 是独立的交互页面。

首屏布局在 build.py，壁纸源文件为 assets/rooftop.jpg。换图时同步调整 lights() 的坐标。sections.py 生成 GitHub 原生文字、项目链接与折叠区。窗口内的命令仅作展示。

## 滚动与展开

在浏览器中打开 `preview.html`。首屏下方的 7 个窗口有独立的滚动区域，支持滚轮、触摸和键盘。按 Tab 聚焦内容后可用方向键或 Page Down。内容超过可视高度时，标题栏会出现“展开”，再次点击“收起”恢复限高。短内容按实际高度显示。

网页使用 `preview.py` 和 `preview.template.html` 生成。调整 `.output` 的 `max-height` 可以改变窗口高度。单独部署网页版时需要同时保留 assets 下的四张 SVG。

GitHub README 不支持自定义滚动容器。精选项目直接显示，其他项目、技术栈、提交和兴趣分为四个原生折叠区。两种版本共享相同的数据文件，编辑后运行 `python3 build.py` 同步更新。
