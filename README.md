# 编剧策略库 0.2

主入口为编剧工作台.html，下载到本机直接打开。选择菜谱、时位、机制，编辑牌序，复制本场材料交给文本模型。离线工作台不调用 API。浏览器仅记住最近一场，下载本场 Markdown 留档。支持读取文档的模型可直接附加编剧策略库.md，按 GUIDE.md 的试写协议开始。案例和推荐均可替换。

## 程序如何调用
data/studio.json 包含 guide、recipes、cards、links、demo。以 recipes[菜谱].methods 选择方法，cards 和 links 是从 1 开始的数字索引。terms 按小寒至冬至排序，择一使用。loop 是夏循环细稿。summary 依次是加工对象、核心循环、产物、空转、转秋。详情只在需要时取，避免把整库塞进每场。
data/recipes.json 来源于六菜谱矩阵 v0.7 六种夏法细稿的六张主表及夏循环总览。data/links.json 来自 Quest-Studio-V3 的 37 种关系。cards.txt 沿用原 144 牌编号，moves.txt 为提炼的操作。routes.txt 每行对应一项机制，竖线左为牌号，右为连接编号，均属试配。example.md 为虚构示范。史局是案例子工具，独立存储，不自动引入史实。
修改以上源文件后执行 python studio.py，运行 python test_studio.py 验证。Python 3.10+，生成无第三方依赖，测试需 Playwright 及 Chromium。旧版 build.py 只重建史局。

# 史局 · 历史决策札记

下载后双击 史局.html，或在目录运行 python -m http.server 8010 --bind 127.0.0.1 并访问本机地址。无需账号或在线服务。

每案标明时间范围、底本和链接。按决策发生的次序录入，每回合标明行动者、当时可据的信息、目标假说、原文、行动和后续。没有材料的地方留空。在异读栏记录至少一种竞争解释，区分先后与因果。原文用短引，具体版本与页码可写在出处或节引栏。初案据维基文库《郑伯克段于鄢》简体节引，前事并非都发生在前722年。策略编号是当代阅读标注。

先推演模式从第一回开始。先记录判断再揭晓，重复记录会更新该回的个人笔记。牌谱索引支持跨案反查，牌按点选先后排序，每回每牌一次。编号依 cards.txt 顺序固定，不要重排。重名牌以编号区分。

浏览器数据按地址隔离，文件移动、隐私浏览或清除站点数据可能导致记录不可用。及时导出全库。导入会追加，不合并。导出含个人推演，请审阅后再共享。

## 数据入库
将审阅后的全库 JSON 存为 cases.json，再运行 python build.py 生成自包含网页。已使用过的浏览器优先读取本地副本，新构建可在新地址打开检查。网页不会自动写 Git。app.in 为模板，cards.txt 为牌名。测试需要 pip install playwright 及 playwright install chromium，然后 python test.py。也可用 CHROME 环境变量指定浏览器路径。
