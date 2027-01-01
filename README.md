# Azur Promilia 5-Star Character Voice Models (`GPT-SoVITS v2ProPlus`)

《蓝色星原：旅谣》全 **12 位五星角色** 的独立 **中配（ZH）+ 日配（JA）** 语音模型集合（共 **24 个独立模型**，累计 **10,284** 条无损棚录语音切片训练），基于 **GPT-SoVITS `v2ProPlus`** 架构训练，内置去叹气/人工听检校对的默认参考音频与中日双语试听样音。

> [!NOTE]
> 所有模型权重通过 [GitHub Releases (`v1.0.0`)](https://github.com/Mingxia1/azur-promilia-voice-models/releases/tag/v1.0.0) 按「角色 × 语种」拆分为 **24 个独立 `.zip` 包**（每个约 313 MB，总计约 7.4 GB），免 Git LFS 额度，支持按需单独下载并附带 `SHA256SUMS.txt` 校验。

## 模型清单（12 位五星角色 × 中日分开 = 24 模型）

每个压缩包解压后均包含完整的即用推理目录：
- `*_v2ProPlus_GPT.ckpt`（Stage 1 语义模型，约 148 MB）
- `*_v2ProPlus_SoVITS.pth`（Stage 2 声学模型，约 165 MB）
- `ref.wav` + `ref.txt`（经人工听检筛选的无叹气/平稳棚录默认参考音与准确文本）
- `sample_zh.wav` + `sample_ja.wav`（`cut0` 整句推理验收样音）
- `model_info.json`（训练参数与元数据）

| 角色 ID | 角色名 | 中配模型 (`ZH`) | 日配模型 (`JA`) |
| :--- | :--- | :--- | :--- |
| `101008` | **佩佩** | [`101008_peipei_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101008_peipei_zh.zip) (129 clips, 313.9 MB) | [`101008_peipei_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101008_peipei_ja.zip) (106 clips, 313.9 MB) |
| `101010` | **涂山小玉** | [`101010_tushanxiaoyu_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101010_tushanxiaoyu_zh.zip) (856 clips, 313.8 MB) | [`101010_tushanxiaoyu_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101010_tushanxiaoyu_ja.zip) (863 clips, 313.9 MB) |
| `101014` | **兰香子** | [`101014_lan_xiangzi_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101014_lan_xiangzi_zh.zip) (258 clips, 314.2 MB) | [`101014_lan_xiangzi_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101014_lan_xiangzi_ja.zip) (202 clips, 313.8 MB) |
| `103002` | **红宝石** | [`103002_ruby_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/103002_ruby_zh.zip) (296 clips, 313.8 MB) | [`103002_ruby_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/103002_ruby_ja.zip) (308 clips, 313.9 MB) |
| `104001` | **源千代** | [`104001_minamoto_chiyo_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/104001_minamoto_chiyo_zh.zip) (767 clips, 313.8 MB) | [`104001_minamoto_chiyo_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/104001_minamoto_chiyo_ja.zip) (824 clips, 313.9 MB) |
| `107002` | **米砂** | [`107002_metsa_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/107002_metsa_zh.zip) (434 clips, 314.0 MB) | [`107002_metsa_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/107002_metsa_ja.zip) (468 clips, 313.9 MB) |
| `107003` | **阿比** | [`107003_abby_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/107003_abby_zh.zip) (401 clips, 314.0 MB) | [`107003_abby_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/107003_abby_ja.zip) (427 clips, 314.1 MB) |
| `108002` | **璐璐卡** | [`108002_luruka_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/108002_luruka_zh.zip) (803 clips, 314.1 MB) | [`108002_luruka_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/108002_luruka_ja.zip) (823 clips, 313.9 MB) |
| `109001` | **末音** | [`109001_morwyn_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/109001_morwyn_zh.zip) (222 clips, 314.0 MB) | [`109001_morwyn_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/109001_morwyn_ja.zip) (250 clips, 313.8 MB) |
| `109002` | **夏儿** | [`109002_shalle_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/109002_shalle_zh.zip) (312 clips, 313.9 MB) | [`109002_shalle_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/109002_shalle_ja.zip) (347 clips, 314.0 MB) |
| `111001` | **法兰塔** | [`111001_faridah_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/111001_faridah_zh.zip) (431 clips, 313.9 MB) | [`111001_faridah_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/111001_faridah_ja.zip) (474 clips, 313.9 MB) |
| `112001` | **姬瑟贝露** | [`112001_cathbelle_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/112001_cathbelle_zh.zip) (123 clips, 313.9 MB) | [`112001_cathbelle_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/112001_cathbelle_ja.zip) (160 clips, 314.0 MB) |

完整元数据与直链校验表见 [`catalog.json`](catalog.json)。

## 快速下载（一键拉取并校验 SHA-256）

内置零依赖下载脚本 [`scripts/download_model.py`](scripts/download_model.py)（仅需 Python 3.9+ 标准库）：

```bash
# 查看全部 24 个模型
python scripts/download_model.py --list

# 按角色名或目录名按需下载（自动校验 SHA-256 并解压到 models/）
python scripts/download_model.py 101010_tushanxiaoyu_zh 101010_tushanxiaoyu_ja

# 按语种批量下载（例如仅下载全部 12 个日配模型）
python scripts/download_model.py --all --lang JA

# 下载全部 24 个模型（约 7.4 GB）
python scripts/download_model.py --all
```

## 推理使用方式

### 1. 本地 GPU 离线推理（含 LTX-2.3 音画帧对齐）

前置条件：已克隆 [RVC-Boss/GPT-SoVITS](https://github.com/RVC-Boss/GPT-SoVITS) 并配置好推理虚拟环境（RTX 50 系列 Blackwell 显卡需 PyTorch CUDA 12.8）。首次运行 [`scripts/local_infer.py`](scripts/local_infer.py) 会自动拉取轻量化公共编码器（`chinese-roberta-wwm-ext-large`、`chinese-hubert-base`、`ERes2NetV2` 与 `G2PWModel`）。

```bash
export GPTSOVITS_DIR=/path/to/GPT-SoVITS   # Windows PowerShell: $env:GPTSOVITS_DIR="D:\codes\GPT-SoVITS"

python scripts/local_infer.py \
  --model 101010_tushanxiaoyu_zh \
  --lang zh \
  --text "早上好呀，今天的风很温柔，我们一起出发吧。" \
  --out outputs/xiaoyu_demo.wav \
  --ltx23-fps 24
```

- 默认使用 **`cut0`（整句不按逗号切分）** 与稳定采样参数（`temperature=0.65`、`top_p=0.80`、`top_k=10`、`repetition_penalty=1.35`），避免字尾异常转音或断音；若需跨语种或超长段落，可改用 `--split cut3`（按句号切分）。
- 传入 `--ltx23-fps 24`（或 `25`）时，脚本会自动补自然起止留白、按 **LTX-2.3 的 `8n + 1` 帧规则** 对齐时长，并导出 48kHz 立体声 PCM16 WAV，可直接送入 ComfyUI LTX-2.3 IA2V（图+音频驱动口型）工作流。

### 2. Google Colab 在线推理 / 二次微调

直接将 [`notebooks/AzurPromilia_Voice_Studio_Colab.ipynb`](notebooks/AzurPromilia_Voice_Studio_Colab.ipynb) 上传至 Google Colab（T4/L4/A100 均可），即可使用独立隔离环境 `/content/voice_venv` 进行在线试音、WebUI 调试与 LTX-2.3 IA2V 对接。

## 换参考音频与情感控制提示

`ref.wav` 与 `ref.txt` 仅决定单次推理的**情绪、语速与停顿节奏**，模型音色已固化在 `.ckpt` / `.pth` 中：
- 常规对话：直接使用压缩包自带的默认 `ref.wav` + `ref.txt` 即可。
- 特殊情绪（激动、耳语、哭腔、严肃等）：在推理时通过 `--ref-wav` 与 `--ref-txt` 临时替换一段 4–8 秒该角色的对应情绪干声即可，**无需重新训练模型**。

## 免责声明 / Disclaimer

- 本仓库模型基于《蓝色星原：旅谣》（Azur Promilia）角色语音素材训练，**仅供非商业同人二次创作、个人学习与语音合成技术研究使用**。
- 角色形象与原始配音版权均归原版权方及配音演员所有；**严禁**将本仓库模型用于任何商业用途、声音冒充、欺诈、诽谤或其他违法违规场景。
