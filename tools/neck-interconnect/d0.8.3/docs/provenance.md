# D0.8.3 来源与许可

公开源为维护者确认的本地 D0.8.3 修正版（2026-11-13），包括最终 J5/J6 模型 180° 方向。2026-11-26 整理到 `lxm/microduck-maker`。原始源文件包 SHA-256、逐文件源／公开哈希、参考资料链接及排除项见 [source-manifest.json](../source-manifest.json)。

## 整理范围

保持原 PCB 外形、全部孔位和焊盘、备用 SMT 焊盘、走线、过孔、丝印及封装位置。原始 Gerber、BOM、CPL、板级 STEP 和连接器模型按字节保留。未重新进行器件选型或生成制造数据。

不分发厂商舵机 STEP 和厂商 PDF，仅从两份 PCB 及两个固定孔封装中去掉可选舵机模型引用，并同步模型清单。PCB 固定孔与铜层不受影响。制造包内的项目路径保留相对引用。原始检查记录中的本机绝对路径已脱敏，新增说明、正反面渲染和公开包检查单独列入归档哈希。

原始 BOM 中涉及“待实物确认”的文字保留。维护者已报告 PCB 验证完成；本包不包含另行记录的全负载、温升或寿命验收，也不把外形模型当作端子接触合格证明。C1 完整型号仍未知。

## 器件资料与模型

| 器件 | 来源与范围 |
| --- | --- |
| J1–J4，C46061726 | [hanxia 尺寸资料](https://datasheet.lcsc.com/datasheet/pdf/5e72b1bb490a9c8dfd5b90cf1a3549df.pdf?productCode=C46061726)；维护者根据公开尺寸建立外形参考，插孔及内部触点为示意 |
| J5/J6，C225336 | [CJT A2007WV-3P 尺寸资料](https://datasheet.lcsc.com/datasheet/pdf/6469311875499926955fad1859f3fd93.pdf?productCode=C225336)；维护者建立参考模型，最终模型自身转 180°，PCB 变换未动 |
| C1 | KiCad `CP_EIA-7343-43_Kemet-X_HandSolder` 焊盘及 `CP_7343_43_Kemet_X.step` 模型；用户器件仅给出 1000 µF、10 V、7343H/E，尚无对应厂商料号 |

连接器参考模型为本项目创建的简化 CAD，适用根目录 MIT。原型图片是渲染结果，不是实物照片。

## 第三方库许可

`pcb/Neck.pretty/CP_EIA-7343-43_Kemet-X_HandSolder.kicad_mod` 派生自 [KiCad 电容封装库](https://gitlab.com/kicad/libraries/kicad-footprints/-/blob/master/Capacitor_Tantalum_SMD.pretty/CP_EIA-7343-43_Kemet-X_HandSolder.kicad_mod)，调整了本项目属性、文字和模型路径，保留原焊盘几何。`pcb/models3d/CP_7343_43_Kemet_X.step` 来自 [KiCad 3D 库](https://gitlab.com/kicad/libraries/kicad-packages3D/-/tree/master/Capacitor_Tantalum_SMD.3dshapes)，文件内保留 Copyright (C) 2017, kicadStepUp 及原许可说明。

这两项库资源适用 **CC BY-SA 4.0 及 KiCad 库例外**，不以本仓库 MIT 替代。完整 [KiCad 库许可与例外](../licenses/KICAD-LIBRARY-LICENSE.md)、[CC BY-SA 4.0 正文](../licenses/CC-BY-SA-4.0.txt)随目录提供。板级 STEP、预览及板内嵌封装使用这些库资源；其电子设计和生成文件适用库例外。其余原创 PCB、连接器简化模型、脚本与说明适用根目录 MIT。
