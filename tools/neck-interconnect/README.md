# 颈部舵机连接板

最新版为 **[D0.8.4 四层无丝印生产版](d0.8.4/README.md)**。PCB 直接贴舵机，F 面正视凸台在左侧；六个接口均在 B 面。正反面没有任何印刷文字、位号、针序、定位线或器件外框，六联工艺边也不印字。

本版已去除测试点、电容及 J1–J4 的备用贴片焊盘。J1–J4 使用 C46061726，孔径保持 Ø0.70 mm；J5/J6 使用 C225336，孔径保持 Ø0.85 mm；固定孔、器件位置和最终 3D 朝向保持。四层 FR-4、1.6 mm，外层各 1 oz、内层各 0.5 oz。

## 最新效果

| 正面 | 背面／接口面 |
| --- | --- |
| ![D0.8.4 无丝印正面](d0.8.4/docs/no-silk-front.png) | ![D0.8.4 无丝印背面](d0.8.4/docs/no-silk-back.png) |

[整体 3D 效果](d0.8.4/docs/no-silk-isometric.png)

## 下载与说明

| 内容 | 入口 |
| --- | --- |
| 完整原始交付归档，含源文件／3D／制造文件 | [D0.8.4 无丝印总包](d0.8.4/MicroDuck_Neck_D0.8.4_NO_SILK_20261207.zip) |
| 单板四层 Gerber，25.5 × 40 mm | [单板 ZIP](d0.8.4/fabrication/D0_8_4_4L_single/MicroDuck_Neck_D0.8.4_NO_SILK_4L_single_GERBER.zip) |
| 六联四层 Gerber，94.5 × 96 mm | [六联 ZIP](d0.8.4/fabrication/D0_8_4_4L_6up/MicroDuck_Neck_D0.8.4_NO_SILK_4L_6up_GERBER.zip) |
| BOM、坐标、原孔径、针序与下单参数 | [版本说明](d0.8.4/README.md) |
| 来源、整理范围与归档检查 | [资料来源](d0.8.4/docs/provenance.md) |

下单上传对应的单板或六联 **Gerber ZIP**，不是完整交付总包。每个制造包 10 个文件，含四张铜层、不含丝印层。实物没有针序印字，装配时按 CAD 焊盘编号和 `assembly_details.csv` 的 1 脚坐标识别。

## 历史版本

- [D0.8.3 四层排母版](d0.8.3/README.md)：保留电容、测试点、备用贴片焊盘和印刷标记，仅作历史资料；不要混用其 Gerber 或装配文件。
- [D0.8.1 原配胶壳短线穿孔焊接版](d0.8.1/README.md)：原配 AMP2.0 胶壳和短线穿 PCB 通孔焊接。
- [D0.11 焊线／电容版装配图片](docs/d0.11-reference/README.md)：历史外观参考，不是最新版下载文件。

从仓库根目录运行：

```sh
python3 tools/neck-interconnect/scripts/validate.py
```

离线检查核对归档哈希、无丝印状态、四层制造包和 BOM／坐标一致性，不连接机器人。制造数据检查不代替实物插合、压降、温升和整机 EMC 验收。
