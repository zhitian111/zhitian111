# Tokyo Night · Rooftop Terminal

打开 `preview.html` 即可预览。把浏览器窗口缩到 767 像素或更窄可以查看竖版。系统开启“减少动态效果”时，光标与灯光保持静止。

## 替换示例内容

编辑 `profile.json`，在项目目录执行 `python3 build.py`。只需要 Python 3 标准库。

- `title` 是窗口标题，`name` 和 `intro` 是 `whoami` 的输出。
- `projects` 的每一项占一行。建议保留三项，名称过长时请用简称。
- `skills` 的每个键对应一行 TOML，值为字符串数组。每行放两到三个短名称可保持字号一致。

- `github_user` 决定链接所用的 GitHub 账号，独立于终端显示名。
- `collections` 存放分组项目。每项依次填写仓库名、显示名和简介。首组下方的 `lab_links` 指向 os_cookbook 文档。
- `stack` 和 `interests` 分别配置技术栈与兴趣。技术栈右栏建议不超过 32 个英文字符。

## GitHub 数据

`github.json` 是公开仓库快照。更新时填写统计日期、含 Fork 的公开仓库数和精选提交。每条提交依次填写仓库名、日期、完整 SHA 和中文摘要。提交可能来自不同贡献者。生成脚本离线运行，项目数与提交条数随配置重新计算。

## 生成文件

使用 Python 3.10 或更新版本运行脚本。生成结果包括 README.md、preview.html、assets 下的 SVG 和 assets/terminal 中的分行图片。发布时请保留整个 assets 目录。

首屏布局在 build.py，壁纸源文件为 assets/rooftop.jpg。换图时同步调整 lights() 的坐标。下方窗口由 sections.py 生成。每个窗口分为标题和输出，带 ↗ 的行由独立链接包裹，整行可点击。窄屏使用 -sm.svg 并重新换行。窗口内的命令仅作展示。

## 滚动与展开

在浏览器中打开 `preview.html`。首屏下方的 7 个窗口有独立的滚动区域，支持滚轮、触摸和键盘。按 Tab 聚焦内容后可用方向键或 Page Down。内容超过可视高度时，标题栏会出现“展开”，再次点击“收起”恢复限高。短内容按实际高度显示。

网页使用 `preview.py` 和 `preview.template.html` 生成。调整 `.output` 的 `max-height` 可以改变窗口高度。单独部署网页版时需要同时保留 `assets/overview.svg` 和 `assets/mobile.svg`。

GitHub README 不支持自定义滚动容器。项目与提交窗口先显示两条，剩余条目放在各自的 `❯ more` 中。两种版本共享相同的数据文件，编辑后运行 `python3 build.py` 同步更新。
