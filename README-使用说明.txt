《动手学深度学习》中文网站离线备份
备份日期：2026-12-26（北京时间）
原站：https://zh.d2l.ai/
项目：https://github.com/smolix/d2l-neu

使用方法（Windows）
1. 将 ZIP 完整解压到一个文件夹，不要只单独解压 index.html。
2. 双击 index.html，可直接在 Edge 或 Chrome 浏览正文、目录、插图、公式。
3. 如需站内搜索等完整交互体验，推荐双击 Start-Offline.bat。
   如果电脑安装了 Python 3，它会启动仅本机可访问的离线网页服务，
   自动打开默认浏览器（地址为 127.0.0.1），无需外网或额外安装依赖。
   使用时保留命令行窗口，阅读完成后 Ctrl+C 可停止服务。
   没有 Python 时会尝试打开 index.html；也可直接双击 index.html。
4. 之前找到的引言：chapter_introduction/index.html。
   注意力及 Transformer：chapter_attention/、chapter_transformers/。

保存范围
本次备份抓取现行中文网站主页、导航和全部可达教材正文（288 个非 slides 网页），
包含代码标签、插图、数学公式、搜索索引，及 slides 目录里的默认 PyTorch 课件
（含总目录共 249 个 HTML）。本地化 MathJax 与 KaTeX 公式库并保留相关许可证，
为离线浏览调整资源链接，去掉分析追踪、在线评论嵌入与外部字体请求。
原网站教材文字及代码示例未有意删改；并非作者官方制作的离线发行包。

外站链接、论坛、视频/云端代码执行、PDF 和整套 Notebook 下载链接仍需联网，
其他框架的独立幻灯片没有全部单独打包。教材正文中的多框架代码标签已保留。
若要离线执行代码，仍须自行准备对应 Python 依赖和数据集。

许可与署名
原书《Dive into Deep Learning / 动手学深度学习》及原作者、贡献者署名见原站和各页。
正文 CC BY-SA 4.0；示例代码采用原网站的 LICENSE-SAMPLECODE。
本地镜像的主要适配为资源链接重写及移除在线服务，归属和原许可保持不变。
请保留 LICENSE.txt、LICENSE-SAMPLECODE.txt 及各第三方库原许可。
