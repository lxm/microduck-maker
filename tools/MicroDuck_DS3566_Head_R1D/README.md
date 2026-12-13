# MicroDuck DS3566 头部主板 R1D

[下载完整工程和上下壳 ZIP](https://github.com/lxm/microduck-maker/raw/refs/heads/main/tools/MicroDuck_DS3566_Head_R1D/MicroDuck_DS3566_Head_R1D.zip) · [生产说明](production/生产说明.md) · [爱发电项目页](https://afdian.com/item/7bd6b6d8f14d11f1a60a525400c8052f)

这块四层主板把 DS-RK3566-SOM 核心板、摄像头排线座、舵机、风扇和喇叭接口放进 MicroDuck 头部。R1D 保留了 R1C 右下角的过线缺口，把 J501 喇叭座从 PH2.0 直插改成了 **SH1.0 两针立贴**。

> **打印时请配套使用主板槽宽 1.80 mm 的 [7 槽上盖](enclosure/02_上盖_一排散热孔_7槽_主板槽1.80mm.stl) 和 [9 槽下壳](enclosure/03_下壳_下巴散热孔_9槽_主板槽1.80mm.stl)。** 这两个数字分别指上盖和下巴的散热槽数量。两件各打印一件，单位为毫米，比例为 100%。R1D 沿用 R1 的安装孔位，与官方 12 月 1 日版外壳的柱位不兼容。

## 样板实拍

照片展示早期样板的布局、摄像头走线和散热器安装方式。图中的接插件和头壳与本次文件有差别，选料看 R1D 的 BOM，打印用上面的两份 STL。

| 主板正面 | 摄像头排线 |
|:---:|:---:|
| ![主板正面与排线座](photos/board-only-left-90.png) | ![摄像头排线接入主板](photos/ribbon-side-left-90.png) |
| **散热器和离心风扇** | **装入头壳后的相对位置** |
| ![散热器、风扇及摄像头](photos/fan-side-left-90.png) | <img src="photos/head-shell-installation.png" alt="早期样板装入头壳" width="300"> |

## 工程和生产文件

| 用途 | 文件 | 使用说明 |
|---|---|---|
| 修改设计 | [工程入口](MicroDuck_DS3566_Head_R1D.eprj3) · [11 页原理图](sch/Head/) · [PCB](pcb/Head.epcb2) | 完整解压后用嘉立创 EDA 专业版打开 `.eprj3`，保留同级的 `pcb/` 和 `sch/` |
| 打板 | [四层 Gerber](production/Head_R1D_Gerber.zip) · [叠层与层名](production/生产说明_R1B原文.md) | 只上传 Gerber 压缩包。主板槽宽 1.80 mm，PCB 参考厚度为 1.60 mm |
| 装配 | [BOM](production/Head_R1D_BOM_贴片.csv) · [贴片坐标](production/Head_R1D_坐标文件.csv) | 两份文件均为 UTF-16、制表符分隔，共 145 个位号。M1 核心板需单独装配 |
| 前脸走线 | [过线缺口和 J604 引脚](production/生产说明_R1C原文.md) | 右下角缺口供线束绕到正面，PDM 引脚电平待确认 |
| 校验 | [SHA-256 清单](SHA256SUMS) · [原始自检记录](production/自检.txt) | 在解压目录运行 `shasum -a 256 -c SHA256SUMS` |

R1B 和 R1C 的两份原文保留了早期的选项和装配说明。文件名、数量和 J501 的装配方式以 [R1D 生产说明](production/生产说明.md) 为准。

## 贴片前核对 J501

J501 使用 JST BM02B-SRSS-TB(LF)(SN)（C160388），1 脚为 `SPKN_OUT`，2 脚为 `SPKP_OUT`。J901 是四针风扇座。两个封装的零度基准不同，所以坐标表里 J501 为 180°，J901 为 0°。请在贴片预览里确认两者的信号脚都朝板内，安装脚都朝板边。

![左图为 R1C 的 PH2.0 直插座，右图为 R1D 的 SH1.0 立贴座，分别展示底层和内层 2](review/R1D_喇叭座_改前改后.png)

## 验证范围

2026-12-13 用嘉立创 EDA 专业版 4.1.128 打开完整工程，11 页原理图和 PCB 均可加载，PCB DRC 返回 0 项违规、0 项检查失败。PCB 和 Gerber 的 SHA-256 与原生产说明一致。两份 STL 的网格均闭合，主板槽两侧位于 Y = 4.15 和 5.95 mm。

单独运行 `lceda-pro format validate` 仍会报告字段、封装图元和跨文件引用问题。原理图提示的封装可在整套工程中找到。PCB 另有四条旧铺铜结果指向已删除的铺铜区，现用四层铺铜均有对应结果。这里保留了生成生产文件时的原始工程。修改后请重新铺铜并运行 DRC。

R1D 喇叭座方向、线束与配套壳体的实际配合仍待试装。

## 来源与许可

- lxm 原创的原理图、PCB、制造文件和说明采用 [MIT 许可](LICENSE)。实拍图由 lxm 提供，未纳入硬件许可。
- 电路设计参考 [Pollen Robotics 的 Raspberry Pi Robot HAT](https://github.com/pollen-robotics/elec_RPI_Robot_HAT)，保留 [Apache-2.0 许可原文](HAT-LICENSE.txt)。J501 使用嘉立创 EDA 系统库封装，安装脚编号调整见生产说明。第三方库资源保留各自许可。
- 上下壳基于 [Pollen Robotics 和 Microduck 模型贡献者的头壳设计](https://github.com/pollen-robotics/microduck_rl#license)，配套版本增加散热槽并将主板槽从 1.60 mm 加宽到 1.80 mm。模型沿用上游的署名、非商业、相同方式共享要求（CC BY-NC-SA），不纳入 MIT。
