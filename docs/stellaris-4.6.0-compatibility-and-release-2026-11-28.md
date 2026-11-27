# Stellaris 4.6.0 兼容更新与 Steam 发布

## 目标与范围

2026-11-28，将仓库维护的六个生产 Mod 更新至 Steam 正式分支的 Stellaris 4.6.0。核对本机游戏、远端源码、现有 Workshop 物品和各自的版本源。由 Steam 正式分支决定目标，当前为 Corona Borealis `4.6.0 (3d1a)`、build `26639410`。Paradox 于 2026-11-23 发布 4.6。 [官方公告](https://www.paradoxinteractive.com/media/press-releases/paradox-interactive/new-willpower-expansion-available-today-for-stellaris)

| Mod | 起始版本 | 起始游戏声明 | 重点检查 |
| --- | --- | --- | --- |
| 无限岗位（XenoAmess 维护版） | 1.2.1 | `4.5.*` | 决议、殖民地岗位和工人人口变更、重载 |
| 灰风美化 | 1.0.2 | `4.5.*` | 全文件覆写与新原版对齐、DDS 与灰风游戏内显示 |
| 合成女王美化 | 0.1.1 | `4.5.*` | 新原版贴图键及载入、角色对话和重载 |
| 合成女王替换·牢大 | 0.1.2 | `4.5.*` | 贴图及映射、角色对话和重载 |
| 屎山代码 | 0.2.1 | `4.5.*` | 起源开局、岗位与剧情入口、存档重载 |
| 吞噬之心 | 0.5.0 | `4.5.2` | 起源、吞噬任务与结算、舰船及人造殖民地行为 |

兼容维护拟使用 `1.2.2-rc.1`、`1.0.3-rc.1`、`0.1.2-rc.1`、`0.1.3-rc.1`、`0.2.2-rc.1` 和 `0.5.1-rc.1`。候选声明仅覆盖 `4.6.0`。合成女王美化的裸 `v0.1.2` 已由历史发布使用，正式发布后沿用该包的 `synthetic-queen-v0.1.2` 标签。

## 设计

1. 将 Steam 客户端切到在线，核对下载队列和正式分支 build。仓库通过快进同步，保留用户的未追踪文件。
2. 先按 open_kaishek 使用说明对六个基线包运行静态验收。检查安装目录中的新版原版脚本、覆写文件、贴图及引用；维护有兼容性变化的内容。若工具有阻断本次验收的缺陷，先按工具仓库流程修复并验证。
3. 给每个生产包分配未发布的 SemVer 候选版本，同步 VERSION、描述符、当期测试合同和 Changelog。兼容声明以实际验证范围为准。本机采用简体中文隔离环境验证关键行为，其他语言完成静态校验。
4. 通过验收后构建正式版本并复检发布包。先核对各 Workshop 物品归属及现有发布版本，再逐个提交带 `[v<版本号>]` 的 Change Note。下载、校验远端内容及回读说明，最后推送各包相应 Git 标签，继续保持 Steam 在线。只读上游物品 `3710613857` 不作为上传目标。

## 验收标准

- Steam 在线并读回正式分支目标 build、游戏版本与下载状态。
- 六包各自的 open_kaishek 静态结果、翻译完整性和引用结果可追溯。简体中文实机分别覆盖上表关键路径、日志及存档重载，记录通过项和缺口。
- 正式包版本与 Git 完全一致。Workshop 物品 ID、下载文件、描述符和 Change Note 可回读，已验证正式版本具备远端 Git 标签。

## 已核实的基线

- `main` 从 `05d3e6343` 快进至 `origin/main` 的 `71c4805a2`，保留 `console_history.txt`。
- 本机扫描时已经安装 `26639410`，Steam 清单为已安装且无活动下载，启动器标识 `Corona Borealis v4.6.0 (3d1a)`。SteamDB 显示同 build 属于 `public`。 [分支记录](https://steamdb.info/app/281990/depots/#branches)
- 本机工作区位于 C 盘，既有本地工具仓库是 `C:\workspace\open_kaishek`。
- 原生 Steam 菜单已切至在线。首次登录成功后服务端因 `Logged In Elsewhere` 断开，正常重启客户端后重新登录成功。确认正式本体 build 仍是 `26639410`。随后订阅工坊更新下载完成，Steam 记录 `No Error`。
- 4.6.0 可执行文件 SHA-256 为 `6b23d65a93d2a96b1544fed649d1f383a23e84dbe31082ee25897ab4cef0971c`。open_kaishek 同步至 `d2a2627` 后复现六包原兼容声明被拒，另有屎山代码和吞噬之心的有限人口规则缺少精确构建注册。所有 77 个 P 文件均通过解析及往返检查，两包的 UNKNOWN 限制仍生效。
- 逐行反向移除灰风美化补丁后，三份全文件覆盖与本机 4.6.0 原版一致。两个合成女王包的被覆盖原版文件 SHA-256 仍为 `9a2ccd43d297112176092e62a9e488b63a8ca271915d028b84e14491724fee18`，与已核对的历史原版一致。
- 六个现有自有 Workshop 物品依表中顺序为 `3797257579`、`3800996999`、`3807768508`、`3807817109`、`3810136486`、`3815707212`。本地发布记录和发布入口能够对应这些 ID，正式上传前仍须核对实时远端版本。

## 实施细节

- 建立独立的 4.6.0 候选合同，记录游戏构建、可执行文件和六包文件树。当前版本测试使用新合同，原有 4.5.x 合同和运行结果继续用于历史证据核对。
- 静态基线提示六包均需更新描述符。候选先同步各版本源和描述符，保留玩法及原有翻译，再以实际运行结果决定是否需要进一步脚本修复。候选日志分六包记录版本范围与尚待验证的项目。
- 首次隔离原版启动和带现有 DirectX 依赖的两次重试在脚本日志生成前崩溃，Windows 记录 `0xc0000005`，模块为 `stellaris.exe`，偏移 `0x0000000001e5d445`。通过 Steam 的已安装文件页验证完整性后复测。
- 历史回归从当时的正式标签读取发布包。吞噬之心回归在内存中用当前仓库定位当时的校准文件，保留证据本身和哈希校验。使模块导入检查独立于 unittest 收集顺序。本轮新增的 4.6.0 合同继续校验当前六包的完整文件树。
- Steam 完成 build `26639410` 完整性校验。重新登录后使用启动器的无 Mod 播放集，带 `-userdir` 仍在同一偏移启动崩溃。默认用户目录可进入原版引擎并生成文档。测试临时设为简体中文，原设置已逐字节恢复。
- 此 Windows 构建使用临时安装目录 `userdir.txt` 能加载独立简体中文用户目录并生成原生日志。验收工具在启动时排他创建该文件，等待目标进程打开隔离日志，再清理本次创建的文件。已有同名文件由使用者保管。老构建仍从历史运行清单传入原本的启动参数。
- 本机桌面与窗口捕获均可能显示空白，原生 F11 在当前隔离目录生成有效游戏帧。验收工具读取本次按键后新生成的完整 PNG，将 OCR 坐标按游戏客户区映射为桌面坐标。
- 原生人口文档支持当前人口作用域规则。维护工具在其仓库记录了 4.6.0 构建身份、原生文档和语义边界。 [open_kaishek 规则与证据](https://github.com/XenoAmess/open_kaishek/blob/main/docs/stellaris-4.6.0-finite-population-scope-guard-2026-11-28.md)

## 静态验收结果

open_kaishek `822cc5a` 已推送并完成 93 项回归。六份候选包均静态校验通过，共解析 77 个 P 文件。屎山代码的有限人口作用域检查完成 202 处，吞噬之心完成 1 处。 [静态验收证据](evidence/compatibility-2026-11-28/open-kaishek-summary.json)

无限岗位、屎山代码、吞噬之心的非中文本地化包级静态校验通过，检查分别覆盖 64、269、132 个键及游戏列出的十种语言。三个美术包没有额外本地化文件。非中文运行时不在范围内。

主仓库回归 237 项通过。吞噬之心专项发现的历史路径和固定发行包测试已修正。通过两个独立 Python 进程运行 `unittest discover -s eat_everything_origin/testing` 和 `unittest discover -s eat_everything_origin/tools`。前者运行 278 项，按原条件跳过 4 项。后者 88 项全部通过。将两组放在同一进程发现测试时，已有运行时夹具会提前导入 `runtime_1019`，触发工具测试中四项对导入状态的断言。复验采用上述各自独立的入口。

## 简体中文实机

无限岗位 `1.2.2-rc.1` 已完成单 Mod 新开局。在地球展开计划，使用控制台补足测试矿物，支付 1000 矿物执行计划 00。自然推进至 2200.07.29 后，城市区划上限由 18 增至 20。新档 `2200.07.29.sav` 有且仅有一个 `mod_extend_urban_workplace` 和一个 `vivhite_workplace_menu_expanded`。在游戏中重载该档确认容量 20 和菜单展开状态存在。存档为 582945 字节，SHA-256 `75e9e98c6d5a18508940d27164b831ffe16adccedb9e15883aa9e930f9d9f97c`。本轮覆盖普通殖民地的一个计划和同版本新档重载。 [展开前画面](evidence/compatibility-2026-11-28/jobs-decisions.png) [重载画面](evidence/compatibility-2026-11-28/jobs-reload.png)

灰风美化 `1.0.3-rc.1` 在单 Mod 环境显示首次接触图、对话透明肖像和招募反馈。受控触发战败后保存，新档各有一处 `gray_country` 和 `xenoamess_gray_wind_portrait`，重载后触发的回归窗口同时显示专属图和领袖肖像。灰风新档为 588326 字节，SHA-256 `98885b5ba152fbf50f0c386c1cfefbd92ebec74a1f92fb3ed267acd4eea898f9`。作为测试种子的无限岗位存档在第一次加载时清除一个缺失地块。首次接触测试命令的原版文本出现 `planet` 占位，其画面用于验证专属图片。 [首次接触](evidence/compatibility-2026-11-28/gray-first-contact.png) [重载后回归](evidence/compatibility-2026-11-28/gray-return-after-reload.png)

合成女王美化 `0.1.2-rc.1` 在单 Mod 环境通过受控危机开场进入“风暴将至”，显示金色机械女王的新肖像。同版本保存并重载后恢复对话及肖像。新档为 614718 字节，SHA-256 `653b5640936ad19b84b2cb73686949a092df754f3efe4695a027e748501e9e42`。日志记录种子原有地块清理，以及控制台提前触发原版危机时的内阁特质提示。验收覆盖肖像和重载，危机自然流程仍待专项回归。 [危机对话](evidence/compatibility-2026-11-28/queen-portrait.png) [重载](evidence/compatibility-2026-11-28/queen-reload.png)

合成女王替换·牢大 `0.1.3-rc.1` 单独加载上一项的 4.6.0 对话种子，呈现对应替换肖像。另存并重载后再次确认同一画面。新档为 617328 字节，SHA-256 `2b6c0833546a8a20c0a6f60235e824bfe316eaac855545acf14417985b1ce3c4`。首次 DX9 窗口停在绘图设备初始化，重启使用 DX11 完成验收。 [危机对话](evidence/compatibility-2026-11-28/laoda-portrait.png) [重载](evidence/compatibility-2026-11-28/laoda-reload.png)

两份起源包使用独立用户目录。旧机械测试设计在 4.6.0 的帝国列表显示为无内容的「通用帝国」，无法通过编辑验证。原生编辑器可展示屎山代码起源、专属图和起源特质。本轮改用 4.6.0 原生编辑器保存的机械帝国为模板，替换起源并按需要配置原版机械特质与国民理念。吞噬之心沿用既有人工天体测试夹具。图形界面验收所用存档由 4.6.0 生成。测试帝国设计和探针只供本轮隔离环境使用。

屎山代码 `0.2.2-rc.1` 在单 Mod 机械帝国开局生成「大厦将倾」、维护及清理项目。通过正常日期推进和剧情选项，依次出现三段中文剧情并招募「负疚者·白绮」。`2200.01.11.sav` 重载后通过母星决议与白绮交谈。补足矿物并加速施工，使用殖民地建造菜单建成屎山维护研究所。「屎山维护员」填充度 100、有效劳动力 110，`2200.01.13.sav` 重载后仍显示相同数值和产出。测试帝国加载时游戏为模板补上起源自带特质，实际新档记录了该特质。本轮实机覆盖机械智能政体的起源与维护岗位。 [开局](evidence/compatibility-2026-11-28/shishan-initial.png) [招募](evidence/compatibility-2026-11-28/shishan-vivhite.png) [重载后对话](evidence/compatibility-2026-11-28/shishan-reload-talk.png) [重载后岗位](evidence/compatibility-2026-11-28/shishan-job-reload.png) [存档核验](evidence/steam-compatibility-releases-2026-11-28/shishan_code_origin/runtime-acceptance.json)

吞噬之心 `0.5.1-rc.1` 在单 Mod 铁心灭绝者开局创建机械母星和母舰「白绮的裁决」。第一次 DX11 启动停在图形初始化，独立重启成功。控制台使用既有夹具创建有居民和大型轨道站的 Q=6 自有居住站。随后通过殖民地原生决议开启预计 15 个月的「吞噬天体」。任务存档重载后保留母舰、轨道站及任务。让游戏正常推进，任务按月增加 1，最终移除居住站及大型轨道站。账目增加累计物质 6、通用物质 6、容量 1，回迁 130 人口并制造 100 人口。`2201.07.01` 自动档、`2201.11.08` 手动档及后者重载后的王庭账簿均记录一颗世界和零项活动任务。源居住站只出现在已销毁星球登记中。本轮实机覆盖机械起源与单座自有居住站。 [开局与母舰](evidence/compatibility-2026-11-28/eep-initial.png) [原生决议](evidence/compatibility-2026-11-28/eep-habitat-decision.png) [活动任务重载](evidence/compatibility-2026-11-28/eep-active-reload.png) [结算](evidence/compatibility-2026-11-28/eep-settlement-paused.png) [重载账簿](evidence/compatibility-2026-11-28/eep-settled-reload.png) [存档核验](evidence/steam-compatibility-releases-2026-11-28/eat_everything_origin/runtime-acceptance.json)

## 发布实施

沿用已有逐包发布器的 Steamworks 上传、远端说明、预览、Change Note、只读上游和独立下载检查。增加 4.6.0 合同和证据目录，发布前将候选实机结果绑定到候选文件树，晋升时逐字节核对只有描述符版本发生变更。正式包的静态验收绑定到正式文件树。每个完成验收的包独立核验、晋升和发布。

无限岗位 `1.2.2` 已由提交 `61c75ef9d` 发布至工坊 `3797257579`。独立下载的 15 个文件逐字节一致，公开说明、完整 Change Note、主图和画廊通过回读。简中查询返回 HTTP 429，公开英文页面读回相同的原始 Change Note。 [工坊核验](evidence/steam-compatibility-releases-2026-11-28/vivhite_infinite_positions/workshop-verification.json)

灰风美化 `1.0.3` 已由提交 `66770e2a0` 发布至工坊 `3800996999`。独立下载的 13 个文件逐字节一致，并回读公开说明、完整 Change Note 和主图。 [工坊核验](evidence/steam-compatibility-releases-2026-11-28/gray_wind_beautification/workshop-verification.json)

合成女王美化 `0.1.2` 已由提交 `536fe226a` 发布至工坊 `3807768508`。首次 Steamworks 返回结果 2，公开信息读回仍是原版本，同版本重试返回成功。独立下载的 4 个文件和公开说明、完整 Change Note 及预览通过核验。 [工坊核验](evidence/steam-compatibility-releases-2026-11-28/synthetic_queen_beautification/workshop-verification.json)

合成女王替换·牢大 `0.1.3` 已由提交 `9023e6225` 发布至工坊 `3807817109`。独立下载的 4 个文件逐字节一致，公开说明、完整 Change Note 和预览通过回读。 [工坊核验](evidence/steam-compatibility-releases-2026-11-28/synthetic_queen_laoda_replacement/workshop-verification.json)

屎山代码 `0.2.2` 已由提交 `86ff762c8` 发布至工坊 `3810136486`。独立下载的 90 个文件共 1684226 字节，逐字节一致。公开说明、完整 Change Note、主图和画廊通过回读。 [工坊核验](evidence/steam-compatibility-releases-2026-11-28/shishan_code_origin/workshop-verification.json)

吞噬之心 `0.5.1` 已由提交 `670d28e4c` 发布至工坊 `3815707212`。首次发布检查遇到 Steam 会话重连，在提交前退出。会话恢复后上传成功。独立下载的 59 个文件共 3827803 字节，逐字节一致。公开说明、完整 Change Note、主图和六张画廊图通过回读。 [工坊核验](evidence/steam-compatibility-releases-2026-11-28/eat_everything_origin/workshop-verification.json)
