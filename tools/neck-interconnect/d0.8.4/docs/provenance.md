# D0.8.4 无丝印版来源与归档

本目录来自 2026-12-07 最终交付的 D0.8.4 无丝印生产版。完整原始归档为 `MicroDuck_Neck_D0.8.4_NO_SILK_20261207.zip`，SHA-256 为 `62ab47558eaac5516f11139632c3e346adf0fba8d3dc9413ecce37a6907db390`，按原字节提供下载。

## 整理范围与检查

所有 KiCad 原理图、PCB、局部封装、3D／机械文件、Gerber、BOM、坐标、效果图及原始 ZIP 保持原字节。仅更新公开 README、补充来源与离线校验；独立检查 JSON 中的本机绝对路径已脱敏。逐文件来源和整理前后哈希见 [source-manifest.json](../source-manifest.json)，当前公开文件集及哈希以 [manifest.json](../manifest.json) 为准。

[source-release-manifest.json](../source-release-manifest.json) 和 [source-delivery-check.json](../source-delivery-check.json) 保留原交付的清单及检查结果，包括当时 README 的哈希；它们不覆盖本次更新的公开 README。完整原始 ZIP 内文件仍保持交付时状态。

本次发布不重新走线、不重新生成制造数据，也不改变孔径、焊盘、器件位置或模型方向。原始检查已确认主板、制造单板及六联没有任何 F/B 丝印记录，制造包没有 Legend；铜、阻焊、外形及钻孔与去丝印前生产版一致，仅导出日期注释不同。ERC、DRC 和原理图一致性记录在 [validation](../validation/)。公开离线校验还核对归档哈希、四层制造包、六个接口针网、原孔径以及 BOM／坐标。

## 打开与脚本

用 KiCad 10 打开 `pcb/neck_D0.kicad_pro`。当前原理图、主板、本地库、连接器模型和制造单板／六联 PCB 可独立打开，模型使用相对路径。位号仍在 CAD／BOM／坐标中，Fab 层是编辑和装配资料，不是印刷丝印。

`scripts/remove_silkscreen.py`、`scripts/export_no_silk.py` 保留当时的变更与对照流程，读取相邻的本地 `D0_8_4-production-20261206` 历史基线；本目录不附那份已被取代的有字基线。这些脚本不是打开或制造当前工程的前置步骤。`scripts/package_no_silk.py` 面向原本地交付，不负责维护公开 `manifest.json`。

从当前工程重新导出时，只选 F.Cu、In1.Cu、In2.Cu、B.Cu、F.Mask、B.Mask、Edge.Cuts，使用对应制造板原点。编辑后重新检查并配套导出制造文件、BOM 和坐标。仓库当前离线检查入口：

```sh
python3 tools/neck-interconnect/scripts/validate.py
```

## 来源与许可

原创 PCB、简化连接器模型、脚本及说明沿用本项目 MIT，见根目录许可和 [第三方说明](../../../../THIRD_PARTY_NOTICES.md)。本版本不含厂商舵机 CAD、厂商 PDF 或此前 C1 的 KiCad 电容封装／模型。连接器 STEP 是依据公开尺寸建立的外形参考，内部触点及未标注细节为示意。

器件尺寸来源为 [C46061726 / 韩下排母](https://datasheet.lcsc.com/datasheet/pdf/5e72b1bb490a9c8dfd5b90cf1a3549df.pdf?productCode=C46061726) 和 [C225336 / CJT A2007WV-3P](https://datasheet.lcsc.com/datasheet/pdf/6469311875499926955fad1859f3fd93.pdf?productCode=C225336)。孔径按维护者确认的原实物配合保留：J1–J4 Ø0.70 mm、J5/J6 Ø0.85 mm。制造数据检查不等同于新增实物接触、满载温升、寿命或整机 EMC 验收。
