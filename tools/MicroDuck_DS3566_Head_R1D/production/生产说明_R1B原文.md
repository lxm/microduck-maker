# MicroDuck 头部主板 R1B 生产说明（2026-12-06，v1）

R1B = **第一版 R1（已量产、实物验证）+ 四线 PWM 风扇 + 舵机口拆分 + 六颗灯换色**。保留 MicroUSB，不含 R2 的 Type-C、调试串口触点、丝印整理。
来源工程：`MicroDuck_DS3566_Head_R1B.eprj3`（`pcb/Head.epcb2` SHA256 `7e6beda69cd4bb23460d16438c0d34c87dedffb548528cc7b12166cc88161b74`）。逐项核对记录见 `自检.txt` 和工程 `review/R1B_验收.txt`。

## 与第一版（生产文件_20261122）相比改了什么

| 项目 | 内容 |
|---|---|
| J1 舵机口 | A2007WV-3P（C225336）→ **JST B3B-EH-A(LF)(SN)（C160259，EH 2.5 立式直插，底面）**，位置 (38.75,−8.30) 281°；线序 1=GND、2=VBAT_SERVO、3=SERVO_DATA（经 R33 150R→D4 钳位→TH1） |
| J3 舵机直通口 | 器件、位置不变；1 脚改为 SERVO_DATA_FT，经 R901(0Ω) 直连内部数据线，不再与 J1 并联 |
| J901 风扇座 | SM02B-SRSS-TB 2P（C160402）→ **JST BM04B-SRSS-TB(LF)(SN)（C160390，SH 1.0 四脚立式贴片，底面）**，位置 (−36.0,−16.6) 0°；1=FAN_5V_SW、2=FAN_PWM、3=GND、4=FAN_TACH、两安装脚=GND |
| R905（新增） | 100R 0402（C25076，与 R910 同料），正面 (3.95,−13.5)，M1-277（GPIO4_C5）→R905→FAN_PWM |
| R903 / R904（新增，**不贴**） | 10k 0402 预留：R903 FAN_PWM 下拉到 GND（底面）；R904 FAN_PWM 上拉到 VCC3V3_SYS（正面）。**R904 保持不贴**：VCC3V3_SYS 比核心板 IO 电源先上电，贴上会经电阻向 GPIO 倒灌；确需上拉时应改接 SYS_3V3 |
| TP106 / TP107（新增） | Ø1.2 裸铜测试圆盘（底面）：TP106 = FAN_PWM、TP107 = FAN_TACH；无锡膏、无料号 |
| 六颗指示灯 | LTST-C190KGKT（C125094）→ 国星 NCD0603：D801 蓝 B1（C84266）、D802 红 R1（C84263）、D803 绿 G1（C84267）、D401 红 R1、D402 黄 Y1（C84268）、D403 绿 G1；**封装、位置、角度与第一版完全相同** |
| R804 / R805 | 2.2k（C114762）→ **680R RC0402FR-07680RL（C137948，与 R410–R412 同料）**；位置不变 |

- 其它器件（含 D403、C202、U901、C910、C911、R910、R911、J501、MicroUSB 区全部器件）位置、角度、料号与第一版相同。
- Gerber：差异只在 J1 周边、J901 周边、PWM 走线路径三处；USB 区与第一版完全相同（见 `自检.txt`）。

## 下单选项（PCB）

**照第一版的订单选项下单**（第一版用户下单时的选项未在工程里记录；以下是 R2 生产说明里的建议值，仅供对照）：4 层、1.6 mm、叠层 JLC04161H-3313、外层 1 oz / 内层 0.5 oz、绿色阻焊白色丝印、过孔盖油、不做盘中孔（板上没有盘中孔）。

板子参数：板框与第一版相同；最小线宽 0.127 mm；过孔 0.3/0.5 mm 共 479 个（第一版 480 个：删 4 个、加 3 个）；直插孔 J1 Ø1.0×3、J3 Ø0.85×3、J501 Ø0.75×2；非金属化孔 6 个。

## 层与文件

| 层 | 文件 |
|---|---|
| 顶层丝印 / 阻焊 / 锡膏 | `Gerber_TopSilkscreenLayer.GTO` / `Gerber_TopSolderMaskLayer.GTS` / `Gerber_TopPasteMaskLayer.GTP` |
| L1 顶层 | `Gerber_TopLayer.GTL` |
| L2 内层1（GND） | `Gerber_InnerLayer1.G1` |
| L3 内层2 | `Gerber_InnerLayer2.G2` |
| L4 底层 | `Gerber_BottomLayer.GBL` |
| 底层锡膏 / 阻焊 / 丝印 | `Gerber_BottomPasteMaskLayer.GBP` / `Gerber_BottomSolderMaskLayer.GBS` / `Gerber_BottomSilkscreenLayer.GBO` |
| 板框 / 钻孔 | `Gerber_BoardOutlineLayer.GKO`；`Drill_PTH_Through.DRL`（全部金属化孔）、`Drill_PTH_Through_Via.DRL`（只含过孔）、`Drill_NPTH_Through.DRL` |

`Gerber/` 是 `Head_R1B_Gerber.zip` 解压出的同一批文件。

## 贴片

- 双面贴片；坐标文件 145 行（顶 85 / 底 60），格式同第一版 `Head_PickPlace_不含DNP.csv`（UTF-16、Tab、单位 mm、按 Mid X/Y 定位，已去引号）。
- 贴片 BOM `Head_R1B_BOM_贴片.csv`：81 行、145 个位号，格式同第一版 `Head_BOM_不含DNP.csv`（UTF-16、Tab），以第一版实际下单 BOM 为底只改上表各项。**Supplier Part 就是立创编号。**
- 不贴 / 另行处理（与第一版相同）：M1 核心板（自行回流焊）、J502/J702 焊线焊点、测试圆盘 TP101–TP107；直插件 J1、J3、J501 选直插件焊接服务或回板自焊。
- DNP（BOM、坐标文件都不含，焊盘保留）：R211、R213、R417、R418（同第一版），**R903、R904（新增）**。

## 方向：上传后在贴片预览里逐个确认

坐标为板上 1 脚焊盘中心（mm，顶视坐标）。

| 位号 | 面 | 坐标文件角度 | 1 脚位置 | 说明 |
|---|---|---|---|---|
| J901 BM04B（新） | 底 | 0° | (−37.50, −15.34) | 1 脚 = FAN_5V_SW；2/3/4 脚依次在 x = −36.5/−35.5/−34.5（同一排，y −15.34），两安装脚在 y −17.86、x −38.8/−33.2。**顶视时 1 脚在最左；从底面看在最右**。R2 用的是 180°（1 脚在另一端），两版插头方向相反 |
| J1 B3B-EH（新，直插） | 底 | 281° | (38.27, −5.85)（方形焊盘） | 1 脚 = GND，靠 D403 一端；3 脚 = SERVO_DATA 在 (39.23,−10.75)；座子锁扣侧朝板边（与 R2 同向） |
| D401 / D402 / D403 | 顶 | 0° | (36.21, 1.00) / (36.21, −1.50) / (36.21, −4.00) | 1 脚 = 阴极 = GND，与第一版相同 |
| D801 / D802 / D803 | 底 | 180° | (24.41, 10.00) / (24.41, 11.50) / (24.41, 13.00) | 1 脚 = 阴极 = GND，与第一版相同 |
| R905（新） | 顶 | 180° | (4.38, −13.50) | 电阻无极性 |

第一版就有、方向需按第一版同样方式确认的器件（MIC1、Q1、Q2、U1、U5、U6、U7 等）坐标和角度与第一版逐字相同，处理方式照第一版。

## 手焊 / 检查提示（新 Gerber 实测，正面焊盘边到边）

| 位置 | 间距 | 说明 |
|---|---|---|
| J1.2（电池电压 VBAT_SERVO）↔ C202.1（SYS_3V3） | **0.385 mm** | 第一版同位置为 0.456 mm。焊 J1 时注意不要连锡（会把电池电压接到 3.3 V）。**焊完 J1、第一次上电前，用万用表量 J1.2 与 C202.1 之间不短路** |
| J1.1（GND）↔ D403.2（STATUS_3_A） | 0.436 mm | 第一版 J1↔D403.2 为 0.540 mm |
| J1.3（SERVO_DATA）↔ C202.2（GND） | 0.777 mm | |

## 缺货 / 料号（2026-12-06 立创商城查询）

- **J901 C160390 库存 0**（R2 时也是 0）。缺货时等货、换同规格 JST SH 1.0 四脚立式件（需核对封装）或改为回板自焊。
- J1 C160259 库存 21060；NCD0603R1/B1/G1/Y1、C137948、C25076 均有货。
- **J3 C225336 立创商城库存 0**（2026-12-06 查询），第一版就用这颗；直插件，缺货时回板自焊。库存以嘉立创下单页为准。
- J901 这个封装还没有做过实物（第二版也没生产）：回板后、插风扇前，用万用表确认 J901 的 1 脚（顶视坐标 (−37.50, −15.34)）是 5 V 那一脚、3 脚通地，再对照风扇线序。

## 文件清单与 SHA256

| 文件 | SHA256 |
|---|---|
| `Head_R1B_Gerber.zip` | `9a5fe7d176365f64e5b0cf40141d373fc1ef4d8794cfd4b0ef716c1cae05dac2` |
| `Head_R1B_坐标文件.csv` | `3ce291e99f5ff8e82ba6ee9249bb19b4bb2fdadde335f7cb84ef92f378725e5a` |
| `Head_R1B_BOM_贴片.csv` | `0e560bb1a872b0e1401149265cd474524ae338d3241f82417b60f65ecb3f3df0` |
| `自检.txt` | `aac7ff51c837b8ea4215b2f9a5348b7deb92fc9b175945eac4ea0cdac1a1d9b5` |
| `Gerber/Drill_NPTH_Through.DRL` | `15eb397f535d167a46f42b558be9a087caa652e322ca08ef27be531963c20d72` |
| `Gerber/Drill_PTH_Through.DRL` | `9799ac273044aa17fe243e27319a81188cbc07b35c53c271c9b17f222da1b9d2` |
| `Gerber/Drill_PTH_Through_Via.DRL` | `c953d8f415cde24d9683c93b9b1f0acb4e3cb5ae71a3f0203277930aa1af95af` |
| `Gerber/FlyingProbeTesting.json` | `75afcf0f24dec69303616e8de9b230a4dcd821275b12c90f9f3f9da5e191cc64` |
| `Gerber/Gerber_BoardOutlineLayer.GKO` | `71d70a79d8cac7c82fccfef09cc45b7325ef2d0bc7b092228960c36e5822acde` |
| `Gerber/Gerber_BottomLayer.GBL` | `b5b44738e3c3bf8d8a7c2634c1195a6318b1af3dfb03942dfcc0a8de8de841fb` |
| `Gerber/Gerber_BottomPasteMaskLayer.GBP` | `314c7ceba74779783d33e52c299a59e04ca4e074bb641521cdaa050944cb7bb4` |
| `Gerber/Gerber_BottomSilkscreenLayer.GBO` | `c8692a836d71de0ed2f73b4ed2b823c784cf82eaafd43eef79861d03efb8da46` |
| `Gerber/Gerber_BottomSolderMaskLayer.GBS` | `95fc16c6b9ea7ac324cd0e57a775e838c4750879c7b3f40ec961b490ea4dbd30` |
| `Gerber/Gerber_DocumentLayer.GDL` | `c2449fce34415735b5ba5e49afa75e40a8fc855b25470f905e4eca5bbc671d07` |
| `Gerber/Gerber_DrillDrawingLayer.GDD` | `98a7f66a765c0d38f98dffd0a57589f3adab9a3b1dd490c5b5de1210bf1f1e10` |
| `Gerber/Gerber_InnerLayer1.G1` | `67424d43e6a2cfd34517c1be9df4272bb392a0dac4bbce558d5cdb9669740084` |
| `Gerber/Gerber_InnerLayer2.G2` | `5703bae71fcb373714ecf02f7d51295bf421e7580a78586c81c5dbe7b4a7345b` |
| `Gerber/Gerber_TopLayer.GTL` | `669e9e24674eb54083fcd7735d9a2fbc41dcf773b63a5e4711e88ca57c848ff0` |
| `Gerber/Gerber_TopPasteMaskLayer.GTP` | `bc694294dc7b32d6b1f439858916a5c22e5f168e0befb1edf5cd963be62d7414` |
| `Gerber/Gerber_TopSilkscreenLayer.GTO` | `c1d994df3badfa74521832494a09821a41d77c3b99541dd26342bf7c0dbcf050` |
| `Gerber/Gerber_TopSolderMaskLayer.GTS` | `1dcc729da8194151ef9397fac6ddc12ac88f8b226d02bd9d7480056916c82a85` |
| `Gerber/PCB下单必读.txt` | `dcb3ee1c645c17a009d70726ad9ab708b68a074556fabcf75a4a059d3b43ec59` |

Gerber 和坐标文件由嘉立创EDA专业版 V4.1.126 导出；BOM 由第一版下单 BOM 改写（没有用 EDA 自动 BOM）。
