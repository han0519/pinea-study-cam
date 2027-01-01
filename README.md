# 小果老师 · 拍学机（PineaCAM StudyCam）

> 松果派 PineaCAM（AX620E / MaixPy4）上的语音学习机应用：喊一声「小果老师」，说「这个题怎么写」，自动倒计时拍照 → 识别多道题 → 选一道 → 分步骤讲解并朗读。内置小学 / 初中 / 高中三套界面与讲法，支持语音打断、追问、举一反三、古诗知识问答、错题本和学情报告。

> 应用截图（22 张界面图 + 真机实拍）见仓库 `docs/screenshots/README.md` 清单；演示视频 `promo.mp4` 与截图原图随项目投稿附件一并提交（仓库内只存放文本代码，避免大二进制文件）。

## 功能一览

| 模块 | 说明 |
| --- | --- |
| 语音唤醒 | 常驻离线 SenseVoice 监听，唤醒词「小果老师」（兼容小果 / 果老师 / 拍学机 / 拍学等变体），唤醒后 8 秒内说指令 |
| 自动拍照 | 说「这个题怎么写 / 这道题怎么做 / 拍照」进入取景，**默认 4 秒倒计时**（3 / 4 / 5 秒可调），让镜头对焦、手不抖再拍 |
| 多题选择 | 一张照片有多道题时，先只找题不解答；列出题目，可**点屏幕**或**说「第几题 / 选2」**，只讲选中那一题 |
| 分步讲解 | 小果老师式讲解：学科、题目、思路、步骤、答案、小贴士；**默认朗读**，语速 / 音量可调 |
| 语音打断与追问 | 朗读中直接说话可打断；点「追问」可继续问「为什么先算这一步」；点「举一反三」出同类型变式题 |
| 古诗与知识问答 | 唤醒后直接问「《咏鹅》是什么意思」「分数的加减怎么算」等，按当前学段讲法回答并朗读 |
| 错题本 | 一键收藏（语音「收藏」或按钮），错题本列表回看，支持清空 |
| 学情报告 | 记录练题数量、连续天数、学科分布和最近 7 天柱状图，设置里可确认清空 |
| 三学段 UI | 小学 · 童心橙；初中 · 少年蓝；高中 · 沉静墨夜金。配色、字号、讲解语气一起切换 |
| 设置 | 学段讲法 / 大模型 / 语速 / 音量 / 拍照倒计时 / 自动朗读 / 语音唤醒 / 语音打断 / 语音状态重试 / 清空错题本 / 清空学情统计，共 11 项 |
| 睡眠屏 | 无操作自动进入深色时钟屏，点击屏幕继续；长按/退出可回系统 |

> 截图清单见 [`docs/screenshots/README.md`](docs/screenshots/README.md)，覆盖 01 ~ 22 全部页面与真机实测画面。

## 三步上手

### 1. 准备

- 硬件：松果派 PineaCAM（AX620E，板载摄像头 / 麦克风 / 喇叭 / 触摸屏）
- 网络：开发板与电脑连到同一局域网，或板子能访问公网（调用 ModelBest 云端模型）
- 账号：一个 [ModelBest 开放平台](https://platform.modelbest.cn/console/docs) API Key

### 2. 安装到开发板

将本仓库 `app/` 目录里的三个文件放到板子的 `/maixapp/apps/study_cam/`。由于 Git 里把部署包拆成了文本分片，先运行一次还原脚本：

```bash
python tools/assemble.py    # 合并 app/parts/main.py.part* → app/main.py，还原 app/icon.png
```

还原后 `app/` 内容：

```text
/maixapp/apps/study_cam/
├── app.yaml      # 应用元信息（id: study_cam，名称：拍学机）
├── icon.png      # 桌面图标
└── main.py       # 部署包（zlib+base64 自解压，约 48 KB）
```

可以用 MaixVision / `scp` / 仓库作者提供的安装脚本；也可以先看《松果派图文使用手册》确认板子的 SSH 地址和开发工具。

> 重新开机后，在板子桌面点「拍学机」图标即可启动；如果桌面没有自动出现新应用，重启一次板子或重新扫描 `/maixapp/apps/`。

### 3. 配置 API Key 与语音服务

首次使用需要把 ModelBest Key 写到板子上（**Key 只保存在板子本地，不会进仓库**）：

```bash
ssh root@<板子IP>
mkdir -p /root/.study_cam /run/study_cam
printf '%s' '你的ModelBest-Key' > /root/.study_cam/key
chmod 600 /root/.study_cam/key
printf '%s' '你的ModelBest-Key' > /run/study_cam/key
chmod 600 /run/study_cam/key
```

语音识别使用板端离线 **SenseVoice** 服务（`127.0.0.1:12347`，模型 `/root/models/sensevoice-maixcam2/model.mud`）。应用启动时会自动检测并拉起 `sensevoice.service`；如果系统里没有该服务，请按《松果派图文使用手册》安装 SenseVoice 模型与 systemd 服务。

也可以直接在「设置 → 语音状态」点一下重试，状态会显示：加载中 / 可用 / 未就绪。

## 语音指令表

| 场景 | 说法示例 |
| --- | --- |
| 唤醒 | 小果老师 / 小果 / 果老师 / 拍学机 / 拍学 |
| 拍照 | 这个题怎么写 / 这道题怎么做 / 拍照 / 拍一张 / 拍题 / 搜题 / 开始拍 |
| 选题目 | 第一题 / 第二题 / 选2 / 讲第三题 |
| 打断 / 停止 | 停 / 别说 / 别讲 / 不要讲 / 打断 / 暂停 / 不听了 / 安静 |
| 继续互动 | 重讲 / 追问 / 举一反三 / 收藏 / 错题本 / 学情报告 / 设置 / 音量 / 语速 / 确认 / 取消 |
| 换一题 | 下一题 / 换一题 / 再拍一张 |

## 界面与按钮

所有页面底部都有可点按钮，全部会即时响应：

| 页面 | 可点区域 |
| --- | --- |
| 首页 | 拍题（立即取景）、设置、错题本、学情报告、学段切换 |
| 拍照倒计时 | 大号倒计时数字 + 提示条「保持不动，4 秒后自动拍照」；取消返回首页 |
| 多题选择 | 题目列表逐条可点选；「重新拍照」回到取景 |
| 答案页 | 重讲、追问、举一反三、收藏、返回首页 |
| 追问浮层 | 点按/说完自动提交；取消返回答案页 |
| 古诗 / 知识问答 | 原文、译文、赏析分块显示；朗读中；可返回 |
| 错题本 / 详情 | 逐条回看；返回；清空需确认弹窗 |
| 学情报告 | 返回；设置里清空需确认弹窗 |
| 设置 | 11 行：点击循环切换或进入；「返回」回首页；清空项有「确认 / 取消」弹窗 |
| 睡眠屏 | 点击屏幕回到首页 |

## 支持的模型

可在「设置 → 大模型」里自由切换（ModelBest 官方列表）：

| 模型 | 角色 |
| --- | --- |
| `MiniCPM-V-4.7-35B-A3B` | **默认识图讲解**（单题直接看图讲解；多题选中后走 OCR+文本精准解题） |
| `MiniCPM-V-4.7-1B` | 轻量识图 |
| `MiniCPM5-15B-A2.5B` | 文本解题 / 多题选中后的精准求解 / 文本回退 |
| `MiniCPM5-2B` | 轻量文本 |
| `MiniCPM5-1B` | 极速文本 |
| `minicpm-v-ocr-1.0` | OCR 提取（多题定位、文本模型路径） |
| `VoxCPM2`（TTS） | 语音朗读（`/v1/audio/speech`，48 kHz） |

- 接口地址：`https://api.modelbest.cn`（chat: `/v1/chat/completions`，TTS: `/v1/audio/speech`）
- 多题时为了**只讲选中的那一题**：先用 `minicpm-v-ocr-1.0` 识别整页并按序号取题，再交给 `MiniCPM5-15B-A2.5B` 单题求解，避免视觉模型在整张图里答错题。

## 目录结构

```text
pinea-study-cam/
├── app/
│   ├── app.yaml              # 应用元信息
│   ├── parts/main.py.part01~09  # 部署包文本分片（合并后 ≈ 48 KB）
│   └── icon.png              # 运行 assemble.py 后还原
├── assets/
│   └── icon.b64              # 图标 base64 文本
├── tools/
│   ├── assemble.py           # 合并分片 → app/main.py，还原 icon.png
│   └── unpack.py             # 解压 app/main.py 得到可查看/修改的 Python 源码
├── tests/
│   └── test_smoke.py         # 基础冒烟测试（纯逻辑，无需板子）
├── docs/
│   ├── screenshots/          # 截图清单（原图随投稿附件交付）
│   ├── 投稿填写内容.md        # MiniCPM 火种计划表单逐项填写参考
│   └── 项目投稿说明.md        # 可直接提交的项目说明
└── README.md
```

## 本地运行与测试

需要 Python 3.10+，不需要开发板即可还原部署包和跑逻辑测试：

```bash
# 1) 还原 app/main.py 与 app/icon.png
python tools/assemble.py

# 2) 解压部署包，查看/修改 Python 源码 → build/study_cam_min.py
python tools/unpack.py

# 3) 基础冒烟测试（口令解析、多题切分、OCR 选题、答案解析、三学段提示词等）
python tests/test_smoke.py
```

完整版在作者本地还包含 38 项单元测试（含设置 11 行、弹窗、三学段主题、语音状态等），全部通过后再压缩为约 48 KB 的 `app/main.py` 真机验证。

## 配置说明

板端配置保存在 `/root/.study_cam/config.json`，应用内「设置」修改后自动写入；也可手动编辑后重启应用。默认值：

```json
{
  "stage": "primary",
  "model": "MiniCPM-V-4.7-35B-A3B",
  "auto_read": true,
  "wake": true,
  "barge": true,
  "speed": "normal",
  "volume": 100,
  "countdown": 4
}
```

- `stage`：`primary` 小学 / `junior` 初中 / `senior` 高中
- `speed`：`slow`（0.85×）/ `normal`（1.0×）/ `fast`（1.15×）
- `volume`：`40` / `70` / `100`
- `countdown`：`3` / `4` / `5` 秒
- 学习数据：`/root/.study_cam/stats.json`、`mistakes.json`、`photos/`

## 常见问题

**Q：喊「小果老师」没反应？**
先看首页下方语音状态：显示「加载中」时等几秒；显示「未就绪」时点一下状态重试。也确认板子麦克风没被其他程序占用，唤醒时离麦克风 30 cm 左右、正常音量说「小果老师」。

**Q：拍照后照片里题太多？**
应用会自动进入「发现 N 道题」选择页：点对应题目，或直接说「第二题 / 选2」；只讲选中的题。想重拍点「重新拍照」或说「下一题」。

**Q：朗读太快 / 太慢、声音太小？**
「设置 → 语速」可切慢 / 标准 / 快；「音量」可切 40 / 70 / 100。朗读中直接说「停」即可打断。

**Q：语音加载超时？**
应用会自动重启 `sensevoice.service` 并重试；也可以在「设置 → 语音状态」点一下手动重试。首次启动约 10~12 秒就绪，属正常。

**Q：为什么部署包里看不到我的 Key？**
Key 只存在板子 `/root/.study_cam/key` 与 `/run/study_cam/key`（权限 600），不会写进源码、README 或 Git 历史。

## 开发者与许可

- 应用：小果老师 · 拍学机（StudyCam）
- 运行平台：松果派 PineaCAM / MaixPy4 / AX620E
- 云端模型：ModelBest 开放平台（MiniCPM 系列 + VoxCPM2）
- 本地语音：SenseVoice（板端离线）
- 本项目供学习与个人使用；使用第三方模型请遵守 ModelBest 平台条款，使用松果派硬件请遵守官方文档与许可。
