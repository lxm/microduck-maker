# 工具目录

| 目录 | 功能 | 启动方式 | 是否操作实机 |
|---|---|---|---|
| [servo-debug](servo-debug/README.md) | 飞特 HD-1910 的 USB 串口调试、曲线、参数备份和校零 | macOS 双击 `servo-debug/启动调试工具.command` | 连接真实串口后可操作；演示设备不连接硬件 |
| [calibrator](calibrator/README.md) | 单屏 3D 标定工作台、逐颗保存、回零 / HOME、实时读数与备份 | `cd tools/calibrator && python3 server.py --demo` | 默认模拟；显式使用 SSH 并进入标定后才接入实机 |
| [servo-guide](servo-guide/README.md) | 舵机编号与装配对照 | `python3 -m http.server 8772 --bind 127.0.0.1 --directory tools/servo-guide/site` | 纯查看 |
| [zero-fixture](zero-fixture/README.md) | 零位标定支架：6 件 STL、装配参考和打印说明 | 下载 STL，按毫米、100% 比例交给代打商家 | 实体定位工装，不发送控制命令 |
| [silicone-sole-mold](silicone-sole-mold/README.md) | 硅胶脚底 V7 四种加厚方式试验模（正在尝试中） | 按对应版本核对尺寸，逐双配胶、压盖与脱模 | V1 原尺寸版已翻车，需皮筋兜住；本次硅胶很防滑，A–D 四版等待实验 |
| [DS3566 头部主板 R1D](MicroDuck_DS3566_Head_R1D/) | 四层主板、生产文件及 1.80 mm 主板槽上下壳 | 完整解压后用嘉立创 EDA 专业版打开工程，配套打印上盖和下壳 | PCB DRC 通过，新喇叭座及线束待试装 |
| [neck-interconnect](neck-interconnect/README.md) | D0.8.4 四层无丝印生产版：PCB、3D、单板／六联 Gerber、BOM 与坐标；保留历史版本 | 使用 d0.8.4 无丝印包，按 CAD／坐标识别针序；保持原孔径 | 制造数据已检查；不含电容、测试点或备用贴片焊盘 |

命令从仓库根目录执行。每个工具有自己的 README、来源与许可说明。工具之间不共享实机连接、标定记录或配置。
