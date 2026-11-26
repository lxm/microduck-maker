# D0.8.3 四层颈部连接板

用于汇接两只颈部舵机、下半身和头部的 DATA、VBUS 与 GND。PCB 贴着舵机壳安装，主体齐边，F 面正视时凸台在左侧，不加垫柱。这里收录 2026-11-13 最终确认的设计，2026-11-26 公开整理。

**保持已确认的板形、孔位、焊盘和布线。** J1–J4 通孔孔径 0.70 mm、圆焊盘直径 1.20 mm，12 个备用贴片焊盘及 12 段短接线全部保留；本装配方案选用通孔排母，备用贴片焊盘留空。六个接口都在 B 面，GitHub 地址丝印已移除。J5/J6 的参考模型已按最终要求调转 180°，没有改变实际焊盘、针序或坐标文件的旋转角。

| 位号 | 选定器件 | 立创编号 | 安装面 |
| --- | --- | --- | --- |
| J1–J4 | hanxia HX PM2.0-1x3P ZC H6.35，2.0 mm 单排 3P 直插排母 | C46061726 | B.Cu／舵机侧 |
| J5/J6 | CJT A2007WV-3P | C225336 | B.Cu／舵机侧 |
| C1 | 用户指定 1000 µF / 10 V、7343H/E，完整料号待定 | 未定 | F.Cu／外侧 |

## PCB 与模型

用 KiCad 10 打开 [pcb/neck_D0.kicad_pro](pcb/neck_D0.kicad_pro)。原理图、局部封装库、连接器模型、[不含舵机的查看板](pcb/neck_D0_8_3_4L_no_servos.kicad_pcb)、[裸板查看板](pcb/neck_D0_8_3_4L_bare_view.kicad_pcb)及[板级 STEP](mechanical/MicroDuck_Neck_D0_8_3_4L_PCB_only.step)均在目录内，不需要绝对路径。未打包厂商舵机 CAD，仅移除了可选的舵机模型引用；固定孔和 PCB 几何保持不变。

以下正反面从公开源文件重新渲染，均不含舵机。翻到 B 面观察时，凸台显示在右侧。

| F 面／电容面 | B 面／六个接口面 |
| --- | --- |
| ![D0.8.3 F 面](docs/current-front.png) | ![D0.8.3 B 面](docs/current-back.png) |

![最终 J5/J6 模型方向](docs/j5-j6-model-isometric.png)

模型用于查看外形与摆放。J1–J4 的本体参考尺寸为 6.4 × 2.0 × 6.35 mm、尾脚长 2.8 mm；J5/J6 本体为 7.96 × 3.60 × 6.80 mm、尾脚长 3.20 mm。插孔、内部簧片和未标注细节为示意，不能用模型代替实际插合试验。C1 为通用 7343-43 示意模型。

## 下载与使用

| 内容 | 文件 |
| --- | --- |
| 单板四层 Gerber，25.5 × 40 mm 包络 | [单板 ZIP](fabrication/D0_8_3_4L_single/MicroDuck_Neck_D0.8.3_4L_OUT1oz_IN0.5oz_single_25.5x40_TRIAL.zip) |
| 六联四层 Gerber，94.5 × 96 mm | [六联 ZIP](fabrication/D0_8_3_4L_6up/MicroDuck_Neck_D0.8.3_4L_OUT1oz_IN0.5oz_6up_94.5x96_TRIAL.zip) |
| 单板 BOM、坐标及仅连接器版本 | [single](fabrication/assembly_D0_8_3_4L_20261113/single/) |
| 六联 BOM、坐标及仅连接器版本 | [6up](fabrication/assembly_D0_8_3_4L_20261113/6up/) |
| 装配、针序、测试点 | [装配说明](docs/assembly.md) |
| 层叠、拼版、坐标约定 | [制造说明](docs/fabrication.md) |
| 来源、许可和检查范围 | [资料来源](docs/provenance.md) |

四层为 F.Cu / In1.Cu（VBUS）/ In2.Cu（GND）/ B.Cu，外层各 1 oz、内层各 0.5 oz，板厚 1.6 mm。完整 BOM 含 C1，但尚无可采购的 C1 料号；只代焊六个接口时，配对使用 `BOM_J1-J6.csv` 和 `CPL_J1-J6.csv`。

本次公开保持原制造文件字节不变。ERC、DRC、原理图一致性、四层 Gerber、拼版单元、BOM/CPL 及文件哈希检查见 [validation](validation/)。维护者已确认 PCB；公开记录尚未包含独立的全负载压降、温升与寿命验收。VBUS 是 2S 电池电源（最高 8.4 V），本板不提供给 Zero 3W 的降压功能。C1 的具体器件、耐压降额和实际高度仍需按实物确定。

从仓库根目录执行离线归档检查：

```sh
python3 tools/neck-interconnect/scripts/validate.py
```
