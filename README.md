<div align="center">

<a href="https://mingxia1.github.io/azur-promilia-voice-models/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg" />
    <img src="assets/banner-light.svg" width="100%" alt="Azur Promilia Voice Models" />
  </picture>
</a>

<br/>

**简体中文** · [English](README.en.md)

[![试听页](https://img.shields.io/badge/试听页-GitHub_Pages-0EA5E9?style=flat-square)](https://mingxia1.github.io/azur-promilia-voice-models/)
[![KiraPromilia Wiki](https://img.shields.io/badge/KiraPromilia_Wiki-promilia.kiraralink.com-F59E0B?style=flat-square)](https://promilia.kiraralink.com/)
[![Architecture](https://img.shields.io/badge/GPT--SoVITS-v2ProPlus-3B82F6?style=flat-square)](https://github.com/RVC-Boss/GPT-SoVITS)
[![Models](https://img.shields.io/badge/Models-50_(25_Characters)-10B981?style=flat-square)](#模型列表)
[![Release](https://img.shields.io/badge/Release-v1.0.0-6366F1?style=flat-square)](https://github.com/Mingxia1/azur-promilia-voice-models/releases/tag/v1.0.0)

[试听页](https://mingxia1.github.io/azur-promilia-voice-models/) · [模型列表](#模型列表) · [快速下载](#快速下载) · [本地推理](#本地推理) · [Colab 推理](#colab-在线推理) · [星原旅谣百科](#相关项目) · [免责声明](#免责声明)

</div>

---

本仓库收录《蓝色星原：旅谣》（Azur Promilia）角色基于 **GPT-SoVITS `v2ProPlus`** 的独立中文（`ZH`）与日文（`JA`）语音合成模型，以及下载脚本、本地离线推理工具、[试听页](https://mingxia1.github.io/azur-promilia-voice-models/)与 Google Colab 工作台。

<a href="https://promilia.kiraralink.com/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/wiki-card-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/wiki-card-light.svg" />
    <img src="assets/wiki-card-light.svg" width="100%" alt="KiraPromilia · 星原旅谣百科 (promilia.kiraralink.com)" />
  </picture>
</a>

## 模型列表

共包含 **25 位角色 × 中 / 日独立模型（50 个模型包）**，权重附件托管于 [Releases `v1.0.0`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/tag/v1.0.0)，完整索引与校验信息见 [`catalog.json`](catalog.json) 与 [`SHA256SUMS.txt`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/SHA256SUMS.txt)。

| 头像 | 角色 | 中文模型 (`ZH`) | 日文模型 (`JA`) |
| :---: | :--- | :--- | :--- |
| <div align="center"><img src="assets/avatars/101003.webp" width="44" height="44" alt="寒悠悠" /></div> | **寒悠悠**<br/><sub>Han Youyou · `101003`</sub> | [`101003_han_youyou_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101003_han_youyou_zh.zip)<br/><sub>313.8 MB</sub> | [`101003_han_youyou_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101003_han_youyou_ja.zip)<br/><sub>313.8 MB</sub> |
| <div align="center"><img src="assets/avatars/101007.webp" width="44" height="44" alt="芃芃" /></div> | **芃芃**<br/><sub>Pengpeng · `101007`</sub> | [`101007_pengpeng_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101007_pengpeng_zh.zip)<br/><sub>313.9 MB</sub> | [`101007_pengpeng_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101007_pengpeng_ja.zip)<br/><sub>314.0 MB</sub> |
| <div align="center"><img src="assets/avatars/101008.webp" width="44" height="44" alt="佩佩" /></div> | **佩佩**<br/><sub>Peipei · `101008`</sub> | [`101008_peipei_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101008_peipei_zh.zip)<br/><sub>313.9 MB</sub> | [`101008_peipei_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101008_peipei_ja.zip)<br/><sub>313.9 MB</sub> |
| <div align="center"><img src="assets/avatars/101010.webp" width="44" height="44" alt="涂山小玉" /></div> | **涂山小玉**<br/><sub>Tushan Xiaoyu · `101010`</sub> | [`101010_tushanxiaoyu_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101010_tushanxiaoyu_zh.zip)<br/><sub>313.8 MB</sub> | [`101010_tushanxiaoyu_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101010_tushanxiaoyu_ja.zip)<br/><sub>313.9 MB</sub> |
| <div align="center"><img src="assets/avatars/101014.webp" width="44" height="44" alt="兰香子" /></div> | **兰香子**<br/><sub>Lan Xiangzi · `101014`</sub> | [`101014_lan_xiangzi_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101014_lan_xiangzi_zh.zip)<br/><sub>314.2 MB</sub> | [`101014_lan_xiangzi_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101014_lan_xiangzi_ja.zip)<br/><sub>313.8 MB</sub> |
| <div align="center"><img src="assets/avatars/102001.webp" width="44" height="44" alt="莉莉" /></div> | **莉莉**<br/><sub>Lily · `102001`</sub> | [`102001_lily_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/102001_lily_zh.zip)<br/><sub>313.8 MB</sub> | [`102001_lily_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/102001_lily_ja.zip)<br/><sub>313.8 MB</sub> |
| <div align="center"><img src="assets/avatars/103002.webp" width="44" height="44" alt="红宝石" /></div> | **红宝石**<br/><sub>Ruby · `103002`</sub> | [`103002_ruby_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/103002_ruby_zh.zip)<br/><sub>313.8 MB</sub> | [`103002_ruby_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/103002_ruby_ja.zip)<br/><sub>313.9 MB</sub> |
| <div align="center"><img src="assets/avatars/104001.webp" width="44" height="44" alt="源千代" /></div> | **源千代**<br/><sub>Minamoto Chiyo · `104001`</sub> | [`104001_minamoto_chiyo_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/104001_minamoto_chiyo_zh.zip)<br/><sub>313.8 MB</sub> | [`104001_minamoto_chiyo_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/104001_minamoto_chiyo_ja.zip)<br/><sub>313.9 MB</sub> |
| <div align="center"><img src="assets/avatars/107001.webp" width="44" height="44" alt="西芙莉雅" /></div> | **西芙莉雅**<br/><sub>Symphoria · `107001`</sub> | [`107001_symphoria_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/107001_symphoria_zh.zip)<br/><sub>313.9 MB</sub> | [`107001_symphoria_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/107001_symphoria_ja.zip)<br/><sub>314.0 MB</sub> |
| <div align="center"><img src="assets/avatars/107002.webp" width="44" height="44" alt="米砂" /></div> | **米砂**<br/><sub>Metsa · `107002`</sub> | [`107002_metsa_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/107002_metsa_zh.zip)<br/><sub>314.0 MB</sub> | [`107002_metsa_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/107002_metsa_ja.zip)<br/><sub>313.9 MB</sub> |
| <div align="center"><img src="assets/avatars/107003.webp" width="44" height="44" alt="阿比" /></div> | **阿比**<br/><sub>Abby · `107003`</sub> | [`107003_abby_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/107003_abby_zh.zip)<br/><sub>314.0 MB</sub> | [`107003_abby_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/107003_abby_ja.zip)<br/><sub>314.1 MB</sub> |
| <div align="center"><img src="assets/avatars/108001.webp" width="44" height="44" alt="忒拉拉" /></div> | **忒拉拉**<br/><sub>Terara · `108001`</sub> | [`108001_terara_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/108001_terara_zh.zip)<br/><sub>313.9 MB</sub> | [`108001_terara_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/108001_terara_ja.zip)<br/><sub>313.8 MB</sub> |
| <div align="center"><img src="assets/avatars/108002.webp" width="44" height="44" alt="璐璐卡" /></div> | **璐璐卡**<br/><sub>Luruka · `108002`</sub> | [`108002_luruka_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/108002_luruka_zh.zip)<br/><sub>314.1 MB</sub> | [`108002_luruka_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/108002_luruka_ja.zip)<br/><sub>313.9 MB</sub> |
| <div align="center"><img src="assets/avatars/108003.webp" width="44" height="44" alt="米蒂" /></div> | **米蒂**<br/><sub>Mitty · `108003`</sub> | [`108003_mitty_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/108003_mitty_zh.zip)<br/><sub>313.8 MB</sub> | [`108003_mitty_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/108003_mitty_ja.zip)<br/><sub>313.8 MB</sub> |
| <div align="center"><img src="assets/avatars/108005.webp" width="44" height="44" alt="卡塔露" /></div> | **卡塔露**<br/><sub>Katalua · `108005`</sub> | [`108005_katalua_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/108005_katalua_zh.zip)<br/><sub>313.8 MB</sub> | [`108005_katalua_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/108005_katalua_ja.zip)<br/><sub>313.9 MB</sub> |
| <div align="center"><img src="assets/avatars/109001.webp" width="44" height="44" alt="末音" /></div> | **末音**<br/><sub>Morwyn · `109001`</sub> | [`109001_morwyn_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/109001_morwyn_zh.zip)<br/><sub>314.0 MB</sub> | [`109001_morwyn_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/109001_morwyn_ja.zip)<br/><sub>313.8 MB</sub> |
| <div align="center"><img src="assets/avatars/109002.webp" width="44" height="44" alt="夏儿" /></div> | **夏儿**<br/><sub>Shalle · `109002`</sub> | [`109002_shalle_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/109002_shalle_zh.zip)<br/><sub>313.9 MB</sub> | [`109002_shalle_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/109002_shalle_ja.zip)<br/><sub>314.0 MB</sub> |
| <div align="center"><img src="assets/avatars/111001.webp" width="44" height="44" alt="法兰塔" /></div> | **法兰塔**<br/><sub>Faridah · `111001`</sub> | [`111001_faridah_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/111001_faridah_zh.zip)<br/><sub>313.9 MB</sub> | [`111001_faridah_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/111001_faridah_ja.zip)<br/><sub>313.9 MB</sub> |
| <div align="center"><img src="assets/avatars/112001.webp" width="44" height="44" alt="姬瑟贝露" /></div> | **姬瑟贝露**<br/><sub>Cathbelle · `112001`</sub> | [`112001_cathbelle_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/112001_cathbelle_zh.zip)<br/><sub>313.9 MB</sub> | [`112001_cathbelle_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/112001_cathbelle_ja.zip)<br/><sub>314.0 MB</sub> |
| <div align="center"><img src="assets/avatars/112002.webp" width="44" height="44" alt="艾妮丝" /></div> | **艾妮丝**<br/><sub>Anais · `112002`</sub> | [`112002_anais_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/112002_anais_zh.zip)<br/><sub>313.9 MB</sub> | [`112002_anais_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/112002_anais_ja.zip)<br/><sub>314.1 MB</sub> |
| <div align="center"><img src="assets/avatars/199001.webp" width="44" height="44" alt="星临者(女)" /></div> | **星临者(女)**<br/><sub>Starborn (Female) · `199001`</sub> | [`199001_starborn_f_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/199001_starborn_f_zh.zip)<br/><sub>313.8 MB</sub> | [`199001_starborn_f_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/199001_starborn_f_ja.zip)<br/><sub>313.8 MB</sub> |
| <div align="center"><img src="assets/avatars/199002.webp" width="44" height="44" alt="星临者(男)" /></div> | **星临者(男)**<br/><sub>Starborn (Male) · `199002`</sub> | [`199002_starborn_m_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/199002_starborn_m_zh.zip)<br/><sub>313.8 MB</sub> | [`199002_starborn_m_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/199002_starborn_m_ja.zip)<br/><sub>313.9 MB</sub> |
| <div align="center"><img src="assets/avatars/199003.webp" width="44" height="44" alt="诺诺" /></div> | **诺诺**<br/><sub>Nono · `199003`</sub> | [`199003_nono_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/199003_nono_zh.zip)<br/><sub>314.0 MB</sub> | [`199003_nono_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/199003_nono_ja.zip)<br/><sub>314.1 MB</sub> |
| <div align="center"><img src="assets/avatars/199008.webp" width="44" height="44" alt="枫糖" /></div> | **枫糖**<br/><sub>Maple · `199008`</sub> | [`199008_maple_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/199008_maple_zh.zip)<br/><sub>313.8 MB</sub> | [`199008_maple_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/199008_maple_ja.zip)<br/><sub>313.9 MB</sub> |
| <div align="center"><img src="assets/avatars/700000.webp" width="44" height="44" alt="露米" /></div> | **露米**<br/><sub>Lumi · `700000`</sub> | [`700000_lumi_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/700000_lumi_zh.zip)<br/><sub>313.7 MB</sub> | [`700000_lumi_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/700000_lumi_ja.zip)<br/><sub>313.7 MB</sub> |

## 快速下载

使用内置下载脚本 [`scripts/download_model.py`](scripts/download_model.py)（仅依赖 Python 3.9+ 标准库，自动完成 SHA-256 校验与解压）：

```bash
git clone https://github.com/Mingxia1/azur-promilia-voice-models.git
cd azur-promilia-voice-models

# 查看全部模型列表
python scripts/download_model.py --list

# 按角色名、ID 或目录名按需下载
python scripts/download_model.py 101010_tushanxiaoyu_zh 101010_tushanxiaoyu_ja

# 仅下载全部日文模型或全部中文模型
python scripts/download_model.py --all --lang JA

# 下载全部 50 个模型（约 15.3 GB）
python scripts/download_model.py --all
```

## 本地推理

前置环境：克隆 [RVC-Boss/GPT-SoVITS](https://github.com/RVC-Boss/GPT-SoVITS) 并完成推理环境安装（RTX 50 系列显卡需 PyTorch CUDA 12.8）。首次运行 [`scripts/local_infer.py`](scripts/local_infer.py) 会自动下载推理所需的公共基础编码器（`chinese-roberta-wwm-ext-large`、`chinese-hubert-base`、`ERes2NetV2` 与 `G2PWModel`）。

```bash
# 指定本地 GPT-SoVITS 目录
export GPTSOVITS_DIR=/path/to/GPT-SoVITS
# Windows PowerShell: $env:GPTSOVITS_DIR = "D:\codes\GPT-SoVITS"

# 生成单条角色台词（附加 --ltx23-fps 24 可同步导出对齐 LTX-2.3 8n+1 帧的 48kHz 音轨）
python scripts/local_infer.py \
  --model 101010_tushanxiaoyu_zh \
  --lang zh \
  --text "早上好呀，今天的风很温柔，我们一起出发吧。" \
  --out outputs/xiaoyu_demo.wav \
  --ltx23-fps 24
```

<details>
<summary><b>展开查看模型包目录结构与常用推理参数</b></summary>

```text
<model_name>/
├── <model_name>_v2ProPlus_GPT.ckpt     # Stage 1 语义模型权重
├── <model_name>_v2ProPlus_SoVITS.pth   # Stage 2 声学模型权重
├── ref.wav                             # 默认参考音频
├── ref.txt                             # 默认参考文本
├── sample_zh.wav                       # 中文试听样音
├── sample_ja.wav                       # 日文试听样音
└── model_info.json                     # 模型配置与元数据
```

- **切换语气与情感**：`ref.wav` 与 `ref.txt` 用于控制单次合成的语速、停顿与情绪风格。如需不同情绪表达，可通过 `--ref-wav` 与 `--ref-txt` 临时指定该角色的 4–8 秒干声片段，无需重新训练模型。
- **切分方式**：默认使用 `--split cut0`（整句输入）；长段落或跨语种长句可使用 `--split cut3`（按句号切分）。
- **LTX-2.3 对齐导出**：指定 `--ltx23-fps 24`（或 `25`）时，会自动补足自然起止留白并按 LTX-2.3 `8n + 1` 帧规则导出 48kHz 立体声 PCM16 WAV，可直接接入 ComfyUI LTX-2.3 IA2V 工作流。

</details>

## Colab 在线推理

若本地无独立 GPU，可将 [`notebooks/AzurPromilia_Voice_Studio_Colab.ipynb`](notebooks/AzurPromilia_Voice_Studio_Colab.ipynb) 上传至 Google Colab（T4 / L4 / A100 均可），提供隔离语音环境、批量台词合成、WebUI 试音以及 LTX-2.3 音轨导出功能。

## 相关项目

### [KiraPromilia · 星原旅谣百科](https://promilia.kiraralink.com/)

《蓝色星原：旅谣》（Azur Promilia）中文玩家百科与交互动态大地图站点，持续更新游戏资料与实用工具：

- **[交互大地图](https://promilia.kiraralink.com/map)** — 资源点位、宝箱与区域标注筛选
- **[角色图鉴](https://promilia.kiraralink.com/heroes)** — 全角色属性、技能倍率、星源与语音资料
- **[奇波图鉴与打工排行](https://promilia.kiraralink.com/kibos)** — 奇波特性、蛋池刷新概率与家园打工评分排行
- **[灵子与装备](https://promilia.kiraralink.com/equipment)** / **[道具与家园](https://promilia.kiraralink.com/items)** — 装备词条、灵子与建筑配方速查
- **[剧情典籍](https://promilia.kiraralink.com/story)** / **[世界档案](https://promilia.kiraralink.com/world)** / **[实用工具](https://promilia.kiraralink.com/tools)** — 主支线剧情阅读、设定档案与伤害/饱腹值计算器

## 免责声明

- 本仓库模型及脚本**仅供个人学习、技术研究与非商业同人二次创作使用**。
- 角色形象与原始配音版权均归《蓝色星原：旅谣》（Azur Promilia）版权方及相关配音演员所有。
- **严禁**将本仓库内容用于任何商业用途、声音冒充、欺诈、诽谤或其他违反法律法规的场景。
