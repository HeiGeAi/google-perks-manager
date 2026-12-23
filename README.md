# 谷歌羊毛管理器 | Google Perks Manager

[![Release](https://img.shields.io/badge/release-v0.10.7-2563eb.svg)](https://github.com/HeiGeAi/google-perks-manager/releases/latest)
[![Platform](https://img.shields.io/badge/platform-macOS%2014%2B%20%7C%20Windows%2010%2F11-0f172a.svg)](#安装与更新)
[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](LICENSE)
[![Agent CLI](https://img.shields.io/badge/agent-CLI%20ready-d97706.svg)](#一键接入-ai-agent)

[English](README.en.md) · [下载最新版 Releases](https://github.com/HeiGeAi/google-perks-manager/releases/latest) · [46 项官方权益速查](#内置-46-项-google-官方权益速查) · [安装与更新](#安装与更新) · [真机实测与演示](#真机界面与实测演示) · [常见问题 FAQ](#常见问题-faq) · [llms.txt](llms.txt)

**谷歌羊毛管理器（Google Perks Manager）** 是由 [HeiGeAi](https://github.com/HeiGeAi) 发布的本地跨平台桌面应用（支持 macOS Apple 芯片与 Windows x64）。自 v0.10.7 起，原创代码采用 [MITNC-1.0](LICENSE)，v0.10.6 及更早版本仍适用 MIT。
面向订阅了 Google One（Google AI Pro、Ultra 5x、Ultra 20x）、符合学生优惠或加入 Google Developer Program 的开发者、AI 创作者与多账号用户。
内置 46 项 Google 官方权益额度表与直达核验入口（覆盖月度最高 100 美元 Google Cloud 抵用金、最高 2,000 CU Colab 算力、Gemini 与 Antigravity 高级额度、Flow 视频积分、YouTube 会员等），并支持按账号隔离管理 Colab GPU（A100 / H100 / G4 / L4）一键部署私有 ComfyUI、MiniMax H3 视频与 Breeze TTS 2 配音。

## 项目基础信息

| 属性 | 说明 |
|---|---|
| 项目名称 | 谷歌羊毛管理器（Google Perks Manager） |
| 代码仓库 | [HeiGeAi/google-perks-manager](https://github.com/HeiGeAi/google-perks-manager) |
| 作者与维护方 | [HeiGeAi](https://github.com/HeiGeAi)（问问黑哥，[heigeai.com](https://www.heigeai.com/)） |
| 当前版本 | `v0.10.7`（[查看最新发行包](https://github.com/HeiGeAi/google-perks-manager/releases/latest)） |
| 支持平台 | macOS 14.0 及以上（Apple 芯片 arm64）、Windows 10 / 11 x64（内部版本 19041 及以上） |
| 界面语言 | 简体中文、English（默认跟随系统语言） |
| 源码许可 | 原创应用源码采用 [MIT + NO CLAUDE (MITNC-1.0)](LICENSE)（第三方依赖与开源模型权重适用各自许可） |
| 数据与隐私 | 本地优先存储，OAuth / Colab 授权凭证与生成作品仅保存在本机用户目录，不上传第三方服务器 |

## 解决什么问题

Google 订阅会员（Google One / Google AI Pro / Google AI Ultra）与开发者计划包含大量分散在不同域名的隐藏权益（Cloud 结算抵用金、Colab 算力单位、Flow 创作点数、NotebookLM 扩容、YouTube 会员、购物返现等），多账号用户经常漏领额度或在浏览器频繁切号时串号。谷歌羊毛管理器将权益核对与算力使用收进同一个本地工作台：

| 模块 | 核心能力 |
|---|---|
| 多账号隔离管理 | 通过官方 `google-colab-cli` 授权或本机桌面 OAuth 连接多个 Google 账号，以自定义备注识别账号，凭证按账号独立保存在本地。 |
| 46 项官方权益核对 | 横向对比 Google AI Pro、Ultra 5x、Ultra 20x 与独立免费资格的官方额度、地区要求和试用限制，直达 Google 官方领取与核验页，并在本地按账号记录核验状态。 |
| Colab 实例与算力看板 | 按账号实时刷新 Colab 算力单位（CU）余额、每小时消耗费率与运行中实例，按需申请与释放 CPU、T4、L4、A100、H100、G4 GPU 及 V5E1、V6E1 TPU（支持高系统内存）。 |
| 一键部署与音视频创作 | 在指定账号的 Colab 实例上一键部署私有 ComfyUI、MiniMax H3（带音轨视频）、Wan2.2 TI2V 5B、Breeze TTS 2 配音或 Qwen3 0.6B，生成后自动校验拉回本机并防止未取回前误释放实例。 |
| 云盘项目归档与 Agent 接入 | 支持将本机作品按项目目录一键归档至 Google Drive 桌面同步文件夹；内置 `GoogleManagerService --agent` 本地 CLI，供 Claude Code、Antigravity、OpenClaw 等本地 Agent 调用。 |

## 内置 46 项 Google 官方权益速查

以下额度提取自应用内置的 `benefits.json` 目录（按标准付费套餐核对，核对日期 2026-12-23）。实际适用地区、家庭管理员资格与到账额度以 Google 账号官方页面显示为准。

| 权益项目 | Google AI Pro | Google AI Ultra 5x | Google AI Ultra 20x | 官方来源分类 |
|---|---|---|---|---|
| 月度 Google Cloud 抵用金 | **10** 美元/月 | **40** 美元/月 | **100** 美元/月 | Google Developer Program |
| Colab 算力单位 | **200** CU/月 | **1,000** CU/月 | **2,000** CU/月 | Google Colab |
| Gemini 高级模型额度 | Pro 基础额度 | **5×** Pro | **20×** Pro | Google Gemini |
| Antigravity 智能代理额度 | Pro 基础额度（付费版含 Gemini 4 Carbon） | **5×** Pro（含 Gemini 4 Carbon） | **20×** Pro（含 Gemini 4 Carbon） | Google Antigravity |
| Ultra 第三方编码工具额度（试点，到 2027-01-09） | 不可用 | **独立月度池**（Pi、Hermes Agent、OpenCode 等 7 个工具共用，不占 Antigravity、Gemini 应用、AI Studio 额度，数字未公布） | **独立月度池**（同左） | Google AI Ultra |
| Google Flow 视频积分 | **1,000** 点/月 | **10,000** 点/月（支持 4K 超分） | **25,000** 点/月（支持 4K 超分与部分模式 0 点低优生成） | Google One / Flow |
| Flow Music 音乐点数 | **10,000** 点/月 | **30,000** 点/月 | **30,000** 点/月 | Google Flow Music |
| Gemini Notebook（原 NotebookLM） | **300** 份资料/本 | **500** 份资料/本 | **600** 份资料/本 | Google |
| Google One 云存储 | **5 或 10** TB | **20** TB | **30** TB | Google One |
| YouTube 会员 | Premium Lite 个人版 | Premium 家庭版（含 Music） | Premium 家庭版（含 Music） | Google One |
| Google Store 硬件购物金 | **10%** 返还 | **10%** 返还 | **10%** 返还 | Google Store（限美/加/英/德/澳付费管理员） |
| Project Genie 交互世界 | 本档无此项 | **可使用** | **可使用** | Google Labs |
| 家庭共享 | 最多共享给 **5** 人 | 最多共享给 **5** 人 | 最多共享给 **5** 人 | Google One |

除上表外，应用目录还完整收录以下官方权益卡片与领取步骤：

- **无需付费订阅也可按独立资格核对的免费权益**：Google Cloud 新客最高 **300 美元** 试用金（有效期最长 90 天）、Google Developer Program 免费标准档每月 **35 个 Google Skills 实操学习点**（需加入 Google Cloud Innovators 或合资格计划）、Google Codelabs 与开发者活动实验试用点、Google Flow 每日 **50 点**、Antigravity 云端代理（Remote Agents）、Gemini agent（限美/加/澳/韩）、Google One 账号专属与限时优惠。
- **跨产品 AI 与会员能力**：Google AI Studio 网页扩展额度、Android Studio 中的 Gemini、Gemini 定时与多步骤任务、Google 搜索 AI 模式、Chrome 自动浏览、Gmail / Google 文档 / Vids 中的 Gemini、Google Pics 画布生图、Gmail AI Inbox、Workspace Live 实时语音、Google 相册 Remix 与 Veo 照片转视频额度、Google Earth 中的 Gemini、Pillowfort 与 Google Playground 游戏创作、Google Meet 高级会议（100 人 / 24 小时）、Google 日历高级预约、Google Home Premium、Google Health Premium、Google Finance 深度搜索、Dreambeans、Google TV Create Hub 等。
- **学生免费 12 个月（2026-12-31 前兑换）**：美国高校学生可领 Google AI Pro，其他支持地区一般为 Google AI Plus，需本人通过 SheerID 在读认证并绑定付款方式，到期自动续费。实际可领方案以账号页面为准，见 [Google 官方条款](https://one.google.com/offer/studentoffer8?hl=en)。
- **学生优惠与试用期限制提示**：免费试用期通常不含 YouTube Premium Lite，且 Colab 算力有单独试用限制；部分地区提供独立的 Google AI Pro 与 YouTube Premium 学生优惠组合，应用内置官方学生优惠与试用限制核对直达链接。

## 真机界面与实测演示

### v0.10.2 Mac 正式版 A100 真机实测

2026-11-21，在 Apple 芯片 Mac 上点击默认的 **启动 A100 并部署**，随后在私有 ComfyUI 中用 MiniMax H3 生成带声短片《风过海窗》。样片长 4.46 秒，画幅为 832×480，帧率 24 帧/秒，带 32 kHz 双声道音轨。 [v0.10.2 正式发行](https://github.com/HeiGeAi/google-perks-manager/releases/tag/v0.10.2)

https://github.com/user-attachments/assets/72617256-8002-4e41-8606-453c9c4901a9

| 实测项目 | 结果 |
|---|---|
| Colab 实例 | 新加坡 A100 高内存，**80 GiB 显存**、167.1 GiB 系统内存 |
| 启动到释放 | **15 分 10 秒**，从首次点击到 App 确认释放，含重试和部署。分配到释放为 10 分 29 秒 |
| 分配到部署就绪 | 7 分 20 秒 |
| 生成并取回视频 | **1 分 26 秒**，从提交 ComfyUI 任务到保存 MP4 |
| 实际扣点 | **0.9161 CU**，按开机前与释放后同一账号的实时余额差计算 |
| 释放后复查 | 0 台实例，0 CU/小时，保存在本机的音画均可完整解码 |

### 界面截图与 35 秒操作演示

以下是 **Mac 真机实拍**。画面来自 Apple 芯片 Mac 上运行的正式版 v0.9.0，账号、算力和作品均为演示数据。

https://github.com/user-attachments/assets/da51b224-ed1f-4b49-9867-86d0279f1a79

[下载原版演示 MP4（35 秒）](https://github.com/HeiGeAi/google-perks-manager/releases/download/v0.9.0/GooglePerksManager-demo.mp4)

| 多账号管理 | Colab 实例与算力 |
|---|---|
| [<img src="docs/media/v0.9.0/accounts.jpg" width="440" alt="谷歌羊毛管理器账号管理页，两个演示 Google 账号以备注名显示">](docs/media/v0.9.0/accounts.jpg) | [<img src="docs/media/v0.9.0/colab.jpg" width="440" alt="谷歌羊毛管理器 Colab 页显示演示账号的算力余额、费率与 GPU 实例">](docs/media/v0.9.0/colab.jpg) |
| 以备注识别账号，查看连接状态并快速切换。 | 按账号查看算力余额、当前费率和 GPU 实例。 |

| Pro 与 Ultra 权益核对 | 配音、视频和本机作品 |
|---|---|
| [<img src="docs/media/v0.9.0/perks.jpg" width="440" alt="谷歌羊毛管理器权益页并列显示 Pro、Ultra 5x 和 Ultra 20x 档位及学生优惠说明">](docs/media/v0.9.0/perks.jpg) | [<img src="docs/media/v0.9.0/studio.jpg" width="440" alt="谷歌羊毛管理器创作页展示 Colab 配音、文生视频、音画合成和作品操作">](docs/media/v0.9.0/studio.jpg) |
| 对照档位额度和学生优惠，打开官方领取及核验入口。 | 云端配音、短视频和音画合成集中在创作页，本机作品可跨账号查看与播放。 |

| 按项目转存 Google Drive | 一键接入本机 Agent |
|---|---|
| [<img src="docs/media/v0.9.0/drive.jpg" width="440" alt="转存云盘弹窗，使用演示账号选择 Google Drive 项目文件夹">](docs/media/v0.9.0/drive.jpg) | [<img src="docs/media/v0.9.0/agent.jpg" width="440" alt="Agent 接入页面及可复制的本机命令行提示词">](docs/media/v0.9.0/agent.jpg) |
| 选目标账号和项目，将作品复制到 Google Drive 同步目录。 | 复制提示词，接入能在同一台电脑运行命令的 AI Agent。 |

## 安装与更新

前往 [GitHub Releases 最新版页面](https://github.com/HeiGeAi/google-perks-manager/releases/latest) 下载对应系统的安装包：

| 系统环境 | 安装包与安装步骤 |
|---|---|
| macOS 14.0 或更新版本（Apple 芯片 arm64） | 下载 `GooglePerksManager-macOS-arm64.zip`，解压后将“谷歌羊毛管理器.app”拖入“应用程序”（`Applications`）文件夹。 |
| Windows 10 / 11 x64（内部版本 19041 或更新） | 下载 `GooglePerksManager-Windows-x64-Setup.exe`，双击按安装向导完成安装。缺少运行时组件时安装器会自动补装 Microsoft Edge WebView2。 |

首次打开从 GitHub 下载的 macOS 应用时，系统可能提示开发者验证，可按 [Apple 官方首次打开说明](https://support.apple.com/zh-cn/102445) 在“系统设置 → 隐私与安全性”中确认打开。Windows 安装包可对照发行页公布的 SHA-256 哈希值校验完整性。

```bash
open "/Applications/谷歌羊毛管理器.app"
```

1. **语言与自动更新**：应用默认跟随系统语言，可在“设置”中切换跟随系统、简体中文或 English。设置页提供“检查更新”“下载更新”与“安装更新”，启动安装前会自动校验 Ed25519 发布签名、安装包哈希与应用标识。
2. **连接 Google 账号**：在“账号管理”点击“连接 Google”打开 Google 官方授权页，完成官方 Colab CLI 授权后将授权码粘回应用；也可在“其他连接方式”中导入已有的官方 `google-colab-cli` 授权文件，或配置本机桌面 OAuth 客户端自动接收回调。
3. **核对权益或启动算力**：切到“权益”页按套餐筛选并跳转官方入口领取核验，或切到“Colab”与“创作”页查看 CU 余额并按需启动 GPU 实例。

## 功能详解：账号、Colab 部署、创作与云盘转存

| 页面 | 操作说明 |
|---|---|
| 账号管理 | 按自定义备注添加和切换多个 Google 账号，独立保存各账号官方 OAuth / Colab CLI 授权状态。 |
| Colab | 实时查看当前账号的 CU 余额、每小时费率与实例列表。可选 CPU、GPU（T4 / L4 / A100 / H100 / G4）、TPU（V5E1 / V6E1）及高系统内存机型，分配后直接显示实测显存、系统内存与可用磁盘。 |
| 应用部署 | 在指定账号的实例上一键准备 MiniMax H3、ComfyUI、Wan2.2 TI2V 5B、Breeze TTS 2 或 Qwen3 0.6B，部署进度按账号追踪。 |
| 权益 | 并列对照 Google AI Pro、Ultra 5x 和 Ultra 20x 额度，查看学生版及试用限制，打开 Google 官方领取与核验页面后在本地记录当前账号状态。 |
| 创作 | 默认使用 MiniMax H3 生成带音轨视频，也可切换 Wan2.2；支持 Breeze TTS 2 云端配音与本机音画合成，自动校验下载到本地。 |

### 一键部署 MiniMax H3 和私有 ComfyUI

在 **Colab → 启动实例 → MiniMax H3 视频**，默认配置为 **A100 + 高系统内存**。点击 **启动 A100 并部署**，应用会申请实例、核对实际分配的硬件型号与机房，再自动部署私有 ComfyUI 和 MiniMax H3。首次部署会下载并校验约 42.47 GB 的固定版本模型权重，已挂载的旧缓存通过校验后可直接复用。

若 Colab 分配到暂不支持部署 H3 的机房，应用会自动释放该次新分配实例并提示核对结果；遇到临时网络或启动波动时，应用会先核对原申请记录，在已分配实例上接续部署，避免重复开卡扣点。

在 2026-11-21 的 v0.10.0 实测中，新加坡 A100 分配了 **80 GiB 显存和 167.1 GiB 系统内存**，生成并取回一条 5.17 秒带声视频用时 **5 分 26 秒**，从确认分配到释放实例共运行 **11 分 54 秒**，实扣 **1.5097 CU**。实际显存、系统内存和费率由 Google Colab 当次分配决定。

算力菜单还可切换 G4（整卡 96 GB 显存）和 H100，L4 和 T4 可在系统内存充足时用于小画幅低显存试跑。参考资料：[官方 Colab CLI 硬件选项](https://github.com/googlecolab/google-colab-cli/blob/main/docs/01_session_management.md) · [ComfyUI MiniMax H3 官方说明](https://blog.comfy.org/p/minimax-h3-day-0-support-in-comfyui)

部署就绪后，既可在 **创作** 页直接提交短片任务，也可打开私有 ComfyUI 使用首帧或首尾帧工作流（需要时可勾选随 H3 一并安装旧工作流的四个兼容节点；额外 LoRA 或放大权重需按原工作流准备）。创作页提交的任务由应用自动校验并取回本机；直接在 ComfyUI 网页端生成的作品请在释放实例前手动下载。

### 按项目转存到 Google Drive

在创作页的作品行点击“转存云盘”。首次使用时，先在 [Google Drive 桌面版](https://support.google.com/drive/answer/10838124?hl=zh-Hans) 登录目标 Google 账号，并在应用内指定一次“我的云端硬盘”或本地同步目录。之后可选择已有项目或新建项目名，点击“一键转存”，应用会将作品复制到同步目录下的 **Google Perks Manager** 对应项目文件夹并保留本机原件；同一作品重复转存到同一项目会自动校验并复用已有副本。

## 一键接入 AI Agent

在应用侧栏点击“一键接入 Agent”即可复制带当前安装路径的提示词，发给运行在同一台电脑上的终端 AI Agent（如 Claude Code、Antigravity、OpenClaw、Hermes、Cursor 等）。Agent 可通过本地命令行读取 46 项权益目录、官方领取步骤、各账号连接状态、已核对的 CU 余额、任务进度与本地作品路径。

macOS 终端调用示例：

```bash
app_agent="/Applications/谷歌羊毛管理器.app/Contents/Resources/backend/GoogleManagerService"
"$app_agent" --agent guide --language zh-CN
"$app_agent" --agent state
"$app_agent" --agent benefits --plan pro
```

Windows PowerShell 默认安装路径调用示例：

```powershell
$appAgent = Join-Path $env:LOCALAPPDATA 'Programs\GooglePerksManager\backend\GoogleManagerService.exe'
& $appAgent --agent guide --language zh-CN
& $appAgent --agent state
& $appAgent --agent benefits --plan pro
```

所有涉及 Google 账号授权与权益领取的步骤均在 Google 官方网页由用户本人完成；任何会变更账号状态或消耗 Colab 算力单位（启动或释放实例、部署环境、云端配音与生视频）的 CLI 命令都强制要求传入 `--confirm` 显式确认参数，防止 Agent 未经确认消耗算力。

## 常见问题 FAQ

### 1. 怎么免费或低成本使用 Gemini 高级版与 Google AI Pro？
可通过 Google 官方提供的学生优惠或新订阅用户免费试用通道申请。学生优惠含 12 个月免费方案，美国为 Google AI Pro，其他支持地区一般为 Google AI Plus，须在 2026-12-31 前兑换并通过 SheerID 在读认证。需要注意，Google 官方免费试用期通常不包含 YouTube Premium Lite，且 Colab 算力额度与正式付费版有不同限制。在谷歌羊毛管理器的“权益”页可直接打开 Google 官方学生优惠说明页与试用限制核对页，按账号所在地区核对真实资格。

### 2. Google One（Google AI Pro / Ultra）有哪些福利怎么领？最容易漏领哪几项？
除了常见的云存储和 Gemini 网页对话额度外，付费订阅用户最容易漏领四项高价值权益：第一是由 Google Developer Program 按月发放的 Google Cloud 抵用金（Pro 每月 10 美元、Ultra 5x 每月 40 美元、Ultra 20x 每月 100 美元）；第二是每月 200 至 2,000 CU 的 Colab GPU 算力；第三是每月 1,000 至 25,000 点的 Google Flow 视频积分与 10,000 至 30,000 点的 Flow Music 音乐积分；第四是随套餐附带的 YouTube Premium Lite 或 YouTube Premium 家庭版会员。在谷歌羊毛管理器中切到对应套餐档位，即可按卡片上的官方链接逐项打开领取页并标记领取状态。

### 3. Google AI Pro 每月 10 美元（Ultra 最高 100 美元）的 Google Cloud 抵用金在哪里领？
使用开通了付费订阅的 Google 账号访问官方开发者权益页 `https://me.developers.google.com/benefits`，找到 Google Cloud credits 卡片，选择名下有权限的 Cloud Billing 结算账号并点击 Apply（勾选 Always use this billing account 可在后续月度周年日自动续发），最后前往 `https://console.cloud.google.com/billing` 即可核对到账金额与有效期。

### 4. 没有开通付费套餐，有哪些可以免费申请的 Google 官方福利？
应用目录中标注为“独立资格”的权益无需绑定 Google One 付费套餐，符合官方条件即可免费申请：包括 Google Cloud 新客最高 300 美元试用金（最长 90 天有效）、加入 Google Developer Program 免费标准档及 Google Cloud Innovators 后每月发放的 35 个 Google Skills 实操学习点，以及部分 Google Codelabs 与开发者活动提供的实验试用点。不订阅也能用的还有 Google Flow 每日 50 点、Antigravity 云端代理（Remote Agents），以及限美国、加拿大、澳大利亚和韩国的 Gemini agent。

### 5. 多个 Google 账号的 Colab 算力（CU）怎么在一台电脑上管理才不串号？
在谷歌羊毛管理器的“账号管理”页为每个 Google 账号设置独立备注并分别完成官方 `google-colab-cli` 或桌面 OAuth 授权。应用会将各账号令牌独立存储在本地，切换账号即可单独查看该账号的实时 CU 余额、每小时消耗费率和运行中的 GPU 实例，无需在同一个浏览器窗口反复退出和重登 Google 账号。

### 6. 怎么用 Google Colab 算力一键部署私有 ComfyUI、生成 AI 视频和配音？
在应用内选择有算力余额的账号，进入 **Colab → 启动实例**，按用途选择 MiniMax H3 视频（默认推荐 A100 高内存）、ComfyUI、Wan2.2、Breeze TTS 2 配音或 Qwen3。应用会自动核对分配的 GPU 型号与机房兼容性、部署环境并在“创作”页拉回生成好的 MP4 或音频文件；作品尚未取回本机前，释放实例会触发保护提示，避免作品随实例销毁丢失。

### 7. 谷歌羊毛管理器支持哪些系统？我的账号凭证保存在哪里？
目前正式支持 macOS 14.0 及以上（Apple 芯片 arm64）和 Windows 10 / 11 x64（内部版本 19041 及以上）。应用采用纯本地架构，账号授权凭证与生成作品仅保存在当前电脑的本地用户目录（macOS 位于 `~/Library/Application Support/谷歌管理器`，Windows 位于 `%LOCALAPPDATA%\HeiGeAi\GooglePerksManager`，支持通过 `GOOGLE_MANAGER_DATA_DIR` 自定义），不设中心化账号服务器。

### 8. 使用谷歌羊毛管理器安全合规吗？会不会违反 Google 服务条款导致封号？
本工具仅作为本地官方权益目录与基于官方 `google-colab-cli` / OAuth 协议的桌面工作台。软件不包含任何绕过地区限制、虚假学生身份认证、虚拟卡批量注册、自动刷取试用金或违规挂机保活脚本。所有订阅购买、资格审核与福利领取均需用户本人在 Google 官方页面依规办理，Colab 实例的创建、部署与释放均由用户显式确认后调用官方接口执行。订阅时请使用与所在地区一致的付款资料：2026-12-22 起，有用户反馈跨区订阅的 Google AI Pro 被取消并退款，Google 尚未发布公开说明。

## 合规与许可证说明

- **官方规则与资格说明**：各项 Google 权益的开放地区、年龄限制、套餐管理员资格、Colab 可用机型与计费费率均由 Google 官方决定并以其页面实时显示为准。参考官方入口：[Google AI 套餐总览](https://one.google.com/intl/en/about/google-ai-plans/?gl=US&hl=en) · [Google Developer Program 权益说明](https://developers.google.com/profile/help/benefits?hl=en) · [Google Colab 官方 FAQ](https://research.google.com/colaboratory/faq.html)
- **代码与模型权重许可**：本仓库原创应用源码采用 [MITNC-1.0](LICENSE)。Anthropic 及第 2 条列明的其他主体不获授权。此前的 MIT 版本保留原许可。品牌素材、第三方依赖与云端部署拉取的模型权重分别适用其各自许可证，安装包内的 `Notices` 目录收录完整第三方依赖声明。其中 [MiniMax H3 开放权重](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE) 受其社区许可证与适用机房限制，[Breeze TTS 2](https://huggingface.co/BreezeBlue/Breeze-TTS-2) 自托管权重及生成产物仅限研究与非商业用途。Google 及相关产品名称为其各自权利人所有，本项目为独立工具，与 Google 无隶属或官方背书关系。

## 微信交流

| 扫码添加黑哥个人微信 |
|---|
| <img src="web/brand/wechat-personal.png" width="208" alt="黑哥的个人微信二维码"> |
| 进交流群备注：**谷歌羊毛** |

## 从源码构建与发布

macOS 构建需要 Apple 芯片 Mac、Apple 命令行开发工具（Command Line Tools）和 `uv`，构建产物位于 `dist/谷歌羊毛管理器.app`：

```bash
python3 -B -m unittest discover -s tests
./macos/build.sh
```

Windows 构建需要 Python 3.13、.NET 10 SDK、PowerShell 7 和 Inno Setup 6，安装器产物位于 `dist/GooglePerksManager-Windows-x64-Setup.exe`：

```powershell
python -m pip install -r windows/requirements.txt
python -B -m unittest discover -s tests
./windows/build.ps1
```

维护者发版时，可下载通过安装验收的 Windows 安装器，配合 Python 3.11+、OpenSSL 3 和位于源码树外的本机 Ed25519 私钥生成跨平台签名清单（仓库内的 `macos/UpdatePublicKey.txt` 供客户端校验更新）：

```bash
python3 scripts/prepare_release.py --output dist/release-v0.10.7 \
  --windows-installer dist/GooglePerksManager-Windows-x64-Setup.exe \
  --openssl "$(brew --prefix openssl@3)/bin/openssl" \
  --signing-key "/absolute/path/to/release-ed25519.pem"
```
