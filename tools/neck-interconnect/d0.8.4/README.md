# D0.8.4 无丝印生产版

2026-12-07。此版移除正反面全部印刷文字、位号、针序、版本号、定位线和器件外框，包括六联工艺边的文字。PCB 和本地封装库均已清理，制造包不含任何丝印 Gerber 层。

板形、焊盘、全部孔径及中心、走线、过孔、铺铜、阻焊、器件中心和 3D 方向与 2026-12-06 生产版保持一致。J1–J4 孔 Ø0.70 mm，J5/J6 孔 Ø0.85 mm；不含测试点、C1 或备用贴片焊盘。

## 下载

- [完整原始交付归档：源文件、3D、Gerber、BOM 和坐标](MicroDuck_Neck_D0.8.4_NO_SILK_20261207.zip)

- [单板无丝印 Gerber](fabrication/D0_8_4_4L_single/MicroDuck_Neck_D0.8.4_NO_SILK_4L_single_GERBER.zip)
- [六联无丝印 Gerber](fabrication/D0_8_4_4L_6up/MicroDuck_Neck_D0.8.4_NO_SILK_4L_6up_GERBER.zip)
- 单板装配：[BOM.csv](fabrication/assembly_D0_8_4/single/BOM.csv) · [CPL.csv](fabrication/assembly_D0_8_4/single/CPL.csv) · [1 脚坐标](fabrication/assembly_D0_8_4/single/assembly_details.csv)
- 六联装配：[BOM.csv](fabrication/assembly_D0_8_4/6up/BOM.csv) · [CPL.csv](fabrication/assembly_D0_8_4/6up/CPL.csv) · [1 脚坐标](fabrication/assembly_D0_8_4/6up/assembly_details.csv)
- [可编辑 KiCad 工程](pcb/neck_D0.kicad_pro) · [板级 STEP](mechanical/MicroDuck_Neck_D0_8_4_PCB_assembly.step)
- [无丝印检查记录](validation/no-silk-verification.json)
- [开源整理范围、脚本用途与许可](docs/provenance.md)

## 效果

| 正面 | 背面／接口面 |
| --- | --- |
| ![无丝印正面](docs/no-silk-front.png) | ![无丝印背面](docs/no-silk-back.png) |

![无丝印整体](docs/no-silk-isometric.png)

## 下单与装配

仍为四层 FR-4、1.6 mm，外层各 1 oz、内层各 0.5 oz；F.Cu / In1.Cu（VBUS）/ In2.Cu（GND）/ B.Cu。单板 25.5 × 40 mm 包络，六联 94.5 × 96 mm，铣槽＋NPTH 邮票孔，R0.60 内角使用不大于 Ø1.2 mm 铣刀。六联已拼好，不再自动拼版。先分板，再装通孔接口。

每个 Gerber ZIP 只有 10 个制造文件：四张铜层、两张阻焊、外形、PTH／NPTH 钻孔、Job。没有 `.gto`／`.gbo`，也没有 Legend 层声明；下单选择**不印丝印**。不要再用上一版有字的 Gerber 包。

位号和脚号仍保留在 CAD、BOM、坐标和装配数据中，供装配使用，实物板上不印。六个接口都在 B 面；J1–J4 为 C46061726，J5/J6 为 C225336。逻辑 1=DATA、2=VBUS、3=GND；以 `assembly_details.csv` 的 1 脚坐标和 KiCad 焊盘编号识别，不能再依赖实物丝印。

从 F 面正视，凸台在左、板子竖放：左上 J4 与左下 J2 的孔列从上至下为 G / + / D；右上 J3 与右下 J1 为 D / + / G；凸台上方 J6、下方 J5 均为 D / + / G。B 面观察时左右镜像。坐标数据与前版完全相同，底面 X 未额外镜像，原生旋转角仍为 270°。

PCB 仍直接贴舵机安装，不加垫柱。VBUS 为 2S 电池原电源，本板没有稳压和本地储能电容。参考模型及本版检查不代替实际接触、压降、温升与整机 EMC 验收。
