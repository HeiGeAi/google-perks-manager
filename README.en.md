# Google Perks Manager | 谷歌羊毛管理器

[![Release](https://img.shields.io/badge/release-v0.10.7-2563eb.svg)](https://github.com/HeiGeAi/google-perks-manager/releases/latest)
[![Platform](https://img.shields.io/badge/platform-macOS%2014%2B%20%7C%20Windows%2010%2F11-0f172a.svg)](#installation-and-updates)
[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](LICENSE)
[![Agent CLI](https://img.shields.io/badge/agent-CLI%20ready-d97706.svg)](#connect-an-ai-agent)

[简体中文](README.md) · [Latest Releases](https://github.com/HeiGeAi/google-perks-manager/releases/latest) · [46 Official Perks Reference](#46-official-google-perks-reference) · [Installation](#installation-and-updates) · [Live Tests & Screenshots](#live-tests-and-screenshots) · [FAQ](#frequently-asked-questions-faq) · [llms.txt](llms.txt)

**Google Perks Manager (谷歌羊毛管理器)** is a source-available, local-first desktop app by [HeiGeAi](https://github.com/HeiGeAi) for macOS (Apple silicon) and Windows x64. Original code uses [MITNC-1.0](LICENSE) starting with v0.10.7. Releases up to v0.10.6 retain their MIT license.
Built for developers, AI media creators, and multi-account users subscribed to Google One (Google AI Pro, Ultra 5x, Ultra 20x), student offers, or the Google Developer Program.
It catalogs 46 official Google benefits with direct claim and verification links (including up to $100/month in Google Cloud credits, up to 2,000 Colab compute units, Gemini and Antigravity higher quotas, Flow video credits, and YouTube memberships) while isolating per-account Colab GPUs (A100, H100, G4, L4) for one-click private ComfyUI, MiniMax H3 video, and Breeze TTS 2 voiceover workflows.

## Project Facts

| Property | Details |
|---|---|
| Project Name | Google Perks Manager (`谷歌羊毛管理器`) |
| Repository | [HeiGeAi/google-perks-manager](https://github.com/HeiGeAi/google-perks-manager) |
| Author & Maintainer | [HeiGeAi](https://github.com/HeiGeAi) (Ask Heige, [heigeai.com](https://www.heigeai.com/)) |
| Latest Version | `v0.10.7` ([Download from GitHub Releases](https://github.com/HeiGeAi/google-perks-manager/releases/latest)) |
| Supported Platforms | macOS 14.0 or newer (Apple silicon arm64), Windows 10 / 11 x64 (build 19041 or later) |
| UI Languages | English, Simplified Chinese (follows system language by default) |
| License | Original app source under [MIT + NO CLAUDE (MITNC-1.0)](LICENSE) (third-party dependencies and model weights retain their own licenses) |
| Privacy & Storage | Local-first architecture; OAuth / Colab tokens and generated files stay in private user folders on your computer |

## What Problem It Solves

Google One AI plans (Google AI Pro and Google AI Ultra) and the Google Developer Program bundle dozens of valuable perks scattered across separate Google portals (Cloud Billing credits, Colab compute units, Flow media credits, Gemini Notebook limits, YouTube memberships, and Google Store rewards). Users managing multiple accounts often miss monthly allowances or mix up browser sessions. Google Perks Manager brings official perk tracking and Colab GPU execution into one isolated local desktop workspace:

| Module | Key Capabilities |
|---|---|
| Isolated Multi-Account Profiles | Connect multiple Google accounts via official `google-colab-cli` authorization or a local desktop OAuth client, label accounts clearly, and keep credentials isolated per profile. |
| 46 Official Google Perks Catalog | Compare Google AI Pro, Ultra 5x, Ultra 20x, and standalone developer or trial offers side by side, open official Google claim and verification pages, and record verified statuses locally per account. |
| Colab Compute & Runtime Manager | Monitor live Colab compute unit (CU) balances, hourly burn rates, and active instances per account; launch and release CPU, T4, L4, A100, H100, G4 GPUs, and V5E1 / V6E1 TPUs (including high-RAM profiles). |
| One-Click AI Deployment & Studio | Provision private ComfyUI, MiniMax H3 (text/image-to-video with audio), Wan2.2 TI2V 5B, Breeze TTS 2 voiceover, or Qwen3 0.6B on Colab; retrieve verified outputs locally and block accidental runtime release before outputs are saved. |
| Google Drive Archiving & Agent CLI | Archive local outputs by project into Google Drive for desktop sync folders, and expose a local `GoogleManagerService --agent` CLI for Claude Code, Antigravity, OpenClaw, Hermes, or Cursor. |

## 46 Official Google Perks Reference

The comparison table below summarizes key tiered benefits from `benefits.json` (standard paid plans, checked on 2026-12-23). Actual regional availability, plan manager rules, and live allowances are determined by Google on your account pages.

| Perk | Google AI Pro | Google AI Ultra 5x | Google AI Ultra 20x | Provider |
|---|---|---|---|---|
| Monthly Google Cloud Credits | **$10** / month | **$40** / month | **$100** / month | Google Developer Program |
| Colab Compute Units | **200** CU / month | **1,000** CU / month | **2,000** CU / month | Google Colab |
| Gemini Model Quotas | Pro baseline | **5×** Pro | **20×** Pro | Google Gemini |
| Antigravity Coding Agent | Pro baseline (paid plans include Gemini 4 Carbon) | **5×** Pro (includes Gemini 4 Carbon) | **20×** Pro (includes Gemini 4 Carbon) | Google Antigravity |
| Ultra third-party coding tool allowance (pilot, ends 2027-01-09) | Not available | **Separate monthly pool** shared by Pi, Hermes Agent, OpenCode and 4 more tools; does not touch Antigravity, Gemini app or AI Studio limits; size unpublished | **Separate monthly pool** (same) | Google AI Ultra |
| Google Flow Video Credits | **1,000** credits / month | **10,000** credits / month (4K upscaling) | **25,000** credits / month (4K + 0-credit low-priority modes) | Google One / Flow |
| Flow Music Credits | **10,000** credits / month | **30,000** credits / month | **30,000** credits / month | Google Flow Music |
| Gemini Notebook (NotebookLM) | **300** sources / notebook | **500** sources / notebook | **600** sources / notebook | Google |
| Google One Cloud Storage | **5 or 10** TB | **20** TB | **30** TB | Google One |
| YouTube Membership | Premium Lite (individual) | Premium Family (includes Music) | Premium Family (includes Music) | Google One |
| Google Store Rewards | **10%** back in credit | **10%** back in credit | **10%** back in credit | Google Store (US, CA, UK, DE, AU paid plan managers) |
| Project Genie Interactive Worlds | Not included | **Included** | **Included** | Google Labs |
| Family Sharing | Up to **5** members | Up to **5** members | Up to **5** members | Google One |

In addition to tiered plan perks, the built-in catalog covers:

- **Standalone Free & Developer Perks (no paid Google One plan required)**: Google Cloud Free Trial (**$300** in credit for up to 90 days for eligible new customers), Google Skills learning credits (**35 credits/month** via the free Google Developer Program standard tier + Google Cloud Innovators), Google Codelabs and developer event trial credits, **50 free Google Flow credits per day**, Antigravity Remote Agents, Gemini agent (US, CA, AU, KR), and account-specific Google One member offers.
- **Additional Google AI & Workspace Perks**: Google AI Studio expanded web quotas, Gemini in Android Studio, Gemini scheduled and multi-step Tasks, Google Search AI Mode, Chrome Auto Browse, Gemini in Gmail / Docs / Vids, Google Pics canvas generation, Gmail AI Inbox, Workspace Live voice, Google Photos Remix and Veo photo-to-video quotas, Gemini in Google Earth, Google Meet premium calls (up to 100 participants / 24 hours), Google Calendar premium appointment scheduling, Google Home Premium, Google Health Premium, Google Finance Deep Search, Dreambeans, Google TV Create Hub, and the Pillowfort and Google Playground game creation tools.
- **12 Months Free for Students (redeem by 2026-12-31)**: US higher education students can get Google AI Pro, and other supported regions generally get Google AI Plus. Requires your own SheerID enrollment verification and a payment method, and renews automatically. Your account page shows which offer applies. See [Google's official terms](https://one.google.com/offer/studentoffer8?hl=en).
- **Student Offers & Trial Restrictions**: Free trials exclude YouTube Premium Lite and enforce separate Colab compute limits. Eligible regions also offer a dedicated Google AI Pro student offer or student bundle, with direct official help links inside the app.

## Live Tests and Screenshots

### macOS v0.10.2 Live A100 Test

On November 21, 2026, we ran the released app on an Apple silicon Mac, chose the default **Start A100 & deploy** option, and generated *Wind by the Seaside Window* with MiniMax H3 in private ComfyUI. The clip runs for 4.46 seconds at 832×480 and 24 fps, with 32 kHz stereo audio. [v0.10.2 release](https://github.com/HeiGeAi/google-perks-manager/releases/tag/v0.10.2)

https://github.com/user-attachments/assets/72617256-8002-4e41-8606-453c9c4901a9

| Measured Item | Result |
|---|---|
| Colab runtime | High-RAM A100 in Singapore with **80 GiB of VRAM** and 167.1 GiB of system RAM |
| First click to confirmed release | **15m 10s**, including retries and deployment. Allocation to release took 10m 29s |
| Allocation to deployment ready | 7m 20s |
| Video generation and retrieval | **1m 26s**, from submitting the ComfyUI job to saving the MP4 |
| Actual charge | **0.9161 CU**, measured from the same account's live balance before launch and after release |
| After release | Zero running instances and 0 CU/hour. The saved audio and video decoded in full on the Mac |

### App Screenshots and 35-Second Walkthrough

These are **real screenshots of the released v0.9.0 app running on an Apple silicon Mac**. The accounts, compute usage, and output files shown are demo data.

https://github.com/user-attachments/assets/da51b224-ed1f-4b49-9867-86d0279f1a79

[Download the original MP4 walkthrough (35 seconds, Chinese captions)](https://github.com/HeiGeAi/google-perks-manager/releases/download/v0.9.0/GooglePerksManager-demo.mp4)

| Google Accounts | Colab Instances and Compute |
|---|---|
| [<img src="docs/media/v0.9.0/accounts.jpg" width="440" alt="Google Perks Manager Accounts screen showing two named demo Google accounts">](docs/media/v0.9.0/accounts.jpg) | [<img src="docs/media/v0.9.0/colab.jpg" width="440" alt="Google Perks Manager Colab page showing compute balance, usage rate, and GPU instance">](docs/media/v0.9.0/colab.jpg) |
| Name accounts, check connection status, and switch cleanly between profiles. | View compute unit balance, hourly burn rate, and GPU instances per account. |

| Pro and Ultra Perks | Studio and Local Outputs |
|---|---|
| [<img src="docs/media/v0.9.0/perks.jpg" width="440" alt="Perks comparison for Google AI Pro, Ultra 5x, and Ultra 20x with student offer notes">](docs/media/v0.9.0/perks.jpg) | [<img src="docs/media/v0.9.0/studio.jpg" width="440" alt="Studio screen with Colab voiceover, text-to-video, audio/video muxing, and local outputs">](docs/media/v0.9.0/studio.jpg) |
| Compare plan allowances and student offers, and open official claim and verification pages. | Generate voiceovers and video clips on Colab, then play or reveal local files across accounts. |

| Save to Drive by Project | Connect an AI Agent |
|---|---|
| [<img src="docs/media/v0.9.0/drive.jpg" width="440" alt="Save to Drive dialog with a destination Google account and project folder">](docs/media/v0.9.0/drive.jpg) | [<img src="docs/media/v0.9.0/agent.jpg" width="440" alt="Agent integration screen with a copyable local CLI prompt">](docs/media/v0.9.0/agent.jpg) |
| Select an account and project to copy outputs into its Google Drive sync folder. | Copy the ready-to-use prompt for any AI agent with local terminal access. |

## Installation and Updates

Download the latest release package from [GitHub Releases](https://github.com/HeiGeAi/google-perks-manager/releases/latest):

| Operating System | Package & Setup Steps |
|---|---|
| macOS 14.0 or newer (Apple silicon arm64) | Download `GooglePerksManager-macOS-arm64.zip`, extract it, and drag `谷歌羊毛管理器.app` to `Applications`. |
| Windows 10 / 11 x64 (build 19041 or later) | Run `GooglePerksManager-Windows-x64-Setup.exe`. Setup installs Microsoft Edge WebView2 automatically when needed. |

macOS may show a developer verification notice the first time you open an app downloaded from GitHub; follow [Apple's first-launch guidance](https://support.apple.com/en-us/102445) in System Settings > Privacy & Security. Windows installers can be verified against the SHA-256 checksums published on the release page.

```bash
open "/Applications/谷歌羊毛管理器.app"
```

1. **Language & Signed Updates**: The app follows your system language by default. Open **Settings > App language** to switch between System default, English, and Simplified Chinese. Use **Check for updates**, **Download update**, and **Install update** to apply Ed25519-signed releases verified against the embedded public key and SHA-256 manifest.
2. **Connect Google Accounts**: In **Accounts**, select **Connect to Google** to approve official Colab CLI access in your browser and paste back the authorization code. Under **Other ways to connect**, you can also import an existing `google-colab-cli` token file or configure a desktop OAuth client for automatic local callbacks.
3. **Track Perks or Launch Compute**: Open **Perks** to filter by plan tier and visit official claim URLs, or open **Colab** and **Studio** to launch GPU runtimes and run media jobs.

## Main Views, Colab Deployment, and Drive Sync

| View | What You Can Do |
|---|---|
| Accounts | Manage multiple named Google profiles with isolated local OAuth / Colab CLI credentials. |
| Colab | Check live CU balances, usage rates, and instances. Choose CPU, GPU (T4, L4, A100, H100, G4), TPU (V5E1, V6E1), and supported high-RAM profiles, then inspect assigned VRAM, RAM, and free disk. |
| Deploy apps | Provision MiniMax H3, ComfyUI, Wan2.2 TI2V 5B, Breeze TTS 2, or Qwen3 0.6B per account. |
| Perks | Compare Google AI Pro, Ultra 5x, and Ultra 20x allowances, review student and trial restrictions, open official Google pages, and record verified statuses locally. |
| Studio | Generate video with audio using MiniMax H3 by default (or choose Wan2.2), create Breeze TTS 2 voiceovers, and mux local audio/video files. |

### Deploy MiniMax H3 and Private ComfyUI

In **Colab > Start instance > MiniMax H3 video**, the default profile is **A100 with high system RAM**. Click **Start A100 & deploy** to request the runtime, verify assigned hardware and region compatibility, and deploy private ComfyUI with MiniMax H3. First-time deployment downloads and verifies about 42.47 GB of pinned weights and reuses verified files when a mounted cache is present.

If Colab assigns a region where H3 cannot run, the app releases that newly allocated runtime immediately and reports the check result. After a transient launch error, it reconciles the original request and resumes deployment on an already assigned instance instead of allocating a duplicate GPU.

In the v0.10.0 live test on November 21, 2026, Colab assigned a Singapore A100 with **80 GiB of VRAM and 167.1 GiB of system RAM**. Generating and retrieving a 5.17-second clip with audio took **5m 26s**, running **11m 54s** from allocation to release for **1.5097 CU**. Hardware and burn rates depend on Colab's live assignment.

G4 (96 GB VRAM full GPU) and H100 are selectable in the hardware menu, while L4 and T4 support lower-VRAM preview runs when system RAM is sufficient. References: [Official Colab CLI hardware options](https://github.com/googlecolab/google-colab-cli/blob/main/docs/01_session_management.md) · [ComfyUI MiniMax H3 guide](https://blog.comfy.org/p/minimax-h3-day-0-support-in-comfyui)

Once ready, submit H3 clips directly in **Studio** or open private ComfyUI for first-frame and first/last-frame workflows (with optional installation of four legacy workflow nodes; prepare any custom LoRA or upscaler weights required by external graphs). Studio verifies and downloads its jobs automatically; download manual ComfyUI creations before releasing the runtime.

### Save Outputs to Google Drive

Select **Save to Drive** on any completed item in Studio. Sign in to the target account in [Google Drive for desktop](https://support.google.com/drive/answer/10838124?hl=en) and choose its My Drive or sync folder once. Pick an existing project or enter a new project name, then confirm to copy the verified output under **Google Perks Manager** while keeping your local original intact.

## Connect an AI Agent

Choose **Connect an Agent** in the sidebar to copy a ready-to-run prompt containing your local executable path, then paste it into a terminal-capable AI agent on the same computer (Claude Code, Antigravity, OpenClaw, Hermes, Cursor, etc.). The local CLI exposes the 46-perk catalog, official claim URLs, per-account connection state, verified CU balances, active jobs, and local output paths.

macOS terminal example:

```bash
app_agent="/Applications/谷歌羊毛管理器.app/Contents/Resources/backend/GoogleManagerService"
"$app_agent" --agent guide --language en
"$app_agent" --agent state
"$app_agent" --agent benefits --plan pro
```

Windows PowerShell default path example:

```powershell
$appAgent = Join-Path $env:LOCALAPPDATA 'Programs\GooglePerksManager\backend\GoogleManagerService.exe'
& $appAgent --agent guide --language en
& $appAgent --agent state
& $appAgent --agent benefits --plan pro
```

Account consent and perk redemption always take place on Google's official pages in your browser. Any CLI command that modifies account state or can spend compute units (`instance-start`, `instance-stop`, `deploy`, `tts`, `video`, `account-add`, `connect`, `claim-record`) requires an explicit `--confirm` flag after user approval.

## Frequently Asked Questions (FAQ)

### 1. How can I get Gemini Advanced or Google AI Pro for free or at a student discount?
Eligible university students can apply through Google's official student offers, which include 12 months free: Google AI Pro in the US and generally Google AI Plus in other supported regions, redeemed by 2026-12-31 with SheerID enrollment verification. Eligible new subscribers may see official Google One trial offers. Note that free trials exclude YouTube Premium Lite and carry separate Colab compute unit restrictions compared to paid plans. Open the **Perks** tab in Google Perks Manager to access Google's official student offer and trial restriction help pages directly.

### 2. How do I claim all Google One (Google AI Pro and Ultra) benefits without missing hidden perks?
Paid Google AI Pro and Ultra subscribers most frequently overlook four high-value benefits: monthly Google Cloud credits via the Google Developer Program ($10, $40, or $100/month), monthly Colab GPU compute units (200, 1,000, or 2,000 CU/month), monthly Google Flow video credits (1,000 to 25,000/month) plus Flow Music credits (10,000 to 30,000/month), and bundled YouTube Premium Lite or YouTube Premium Family memberships. Filter by your plan tier in Google Perks Manager to open each official Google claim URL, verify activation, and log your status per account.

### 3. How do I redeem the monthly $10 / $40 / $100 Google Cloud credits included with Google AI Pro or Ultra?
Sign in with your paid subscription Google account at `https://me.developers.google.com/benefits`, open the **Google Cloud credits** card, choose an eligible Cloud Billing account, and click **Apply** (optionally enable *Always use this billing account* for automatic monthly renewal on your activation anniversary). Verify the applied credit and expiration date at `https://console.cloud.google.com/billing`.

### 4. What free Google Cloud or developer credits are available without a paid Google One subscription?
Several catalog items have standalone eligibility (`independent: true`) and do not require a paid Google One plan: eligible new Google Cloud customers can apply for the **$300 free trial credit** (valid up to 90 days), members of the free **Google Developer Program** standard tier who join Google Cloud Innovators can receive **35 Google Skills learning credits per month**, and eligible Google Codelabs or developer events grant lab trial credits. You can also use 50 Google Flow credits per day, Antigravity Remote Agents, and Gemini agent (US, Canada, Australia and South Korea) without a subscription.

### 5. How can I manage Google Colab compute units (CU) across multiple Google accounts without browser session conflicts?
Add each Google account as a named profile in **Accounts** and authorize it via official `google-colab-cli` or a local desktop OAuth client. Google Perks Manager stores tokens per profile on your computer so you can inspect live CU balances, hourly burn rates, and running GPUs for each account without signing in and out of shared browser tabs.

### 6. How do I deploy private ComfyUI, AI video generation, or TTS voiceover on Google Colab?
Select a connected account with available compute units, open **Colab > Start instance**, and pick **MiniMax H3 video** (A100 high-RAM recommended), **ComfyUI**, **Wan2.2**, **Breeze TTS 2**, or **Qwen3**. The app checks GPU and region compatibility, provisions the runtime, retrieves verified MP4 or audio files into **Studio**, and warns you before releasing an instance with uncollected outputs.

### 7. Does Google Perks Manager run on both macOS and Windows, and where are credentials stored?
Yes. Official signed builds support **macOS 14.0+ on Apple silicon (`arm64`)** and **Windows 10 / 11 (`x64`, build 19041+)**. All account tokens and local outputs stay on your machine under `~/Library/Application Support/谷歌管理器` on macOS and `%LOCALAPPDATA%\HeiGeAi\GooglePerksManager` on Windows (customizable via `GOOGLE_MANAGER_DATA_DIR`), with no third-party cloud backend.

### 8. Is Google Perks Manager compliant with Google Terms of Service, and is my account safe?
Google Perks Manager is strictly a local catalog of official Google benefit links combined with a desktop client built on official `google-colab-cli` and Google OAuth workflows. It contains no region-bypass tricks, fake student verification, automated trial abuse, multi-account farming scripts, or unauthorized Colab keep-alive hacks. Every subscription, consent, and redemption happens directly on Google's official websites under Google's terms. Subscribe with a payment profile that matches where you live: since 2026-12-22, some users report that cross-region Google AI Pro subscriptions were cancelled and refunded, and Google has not published an explanation.

## Compliance and Licensing

- **Official Google Eligibility & Terms**: Google determines regional availability, age requirements, plan manager rules, Colab hardware availability, and compute rates on your account pages. Official references: [Google AI Plans](https://one.google.com/intl/en/about/google-ai-plans/?gl=US&hl=en) · [Google Developer Program Benefits](https://developers.google.com/profile/help/benefits?hl=en) · [Google Colab FAQ](https://research.google.com/colaboratory/faq.html)
- **Code & Model Licenses**: Original application code is available under [MITNC-1.0](LICENSE). Section 2 excludes Anthropic and the other parties defined there. Earlier MIT versions retain their original terms. Branding assets, third-party packages (listed under `Notices` in distributed builds), and self-hosted model weights carry their respective terms: [MiniMax H3 weights](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE) follow the MiniMax H3 Community License, and [Breeze TTS 2](https://huggingface.co/BreezeBlue/Breeze-TTS-2) weights and outputs apply research and non-commercial terms. Google and related product names are trademarks of Google LLC; this project is an independent tool not affiliated with or endorsed by Google.

## WeChat Community

| Scan to add Heige on WeChat |
|---|
| <img src="web/brand/wechat-personal.png" width="208" alt="Heige's personal WeChat QR code"> |
| Add WeChat with note "**谷歌羊毛**" to join the group |

## Build from Source

On an Apple silicon Mac, install Apple Command Line Tools and `uv` (builds output to `dist/谷歌羊毛管理器.app`):

```bash
python3 -B -m unittest discover -s tests
./macos/build.sh
```

On Windows x64, install Python 3.13, .NET 10 SDK, PowerShell 7, and Inno Setup 6 (builds output to `dist/GooglePerksManager-Windows-x64-Setup.exe`):

```powershell
python -m pip install -r windows/requirements.txt
python -B -m unittest discover -s tests
./windows/build.ps1
```

Maintainers package signed cross-platform release manifests using Python 3.11+, OpenSSL 3, and a local Ed25519 private key stored outside the repository (`macos/UpdatePublicKey.txt` is embedded for client verification):

```bash
python3 scripts/prepare_release.py --output dist/release-v0.10.7 \
  --windows-installer dist/GooglePerksManager-Windows-x64-Setup.exe \
  --openssl "$(brew --prefix openssl@3)/bin/openssl" \
  --signing-key "/absolute/path/to/release-ed25519.pem"
```
