# 工具目录

| 目录 | 功能 | 启动方式 | 是否操作实机 |
|---|---|---|---|
| [servo-debug](servo-debug/README.md) | 飞特 HD-1910 的 USB 串口调试、曲线、参数备份和校零 | macOS 双击 `servo-debug/启动调试工具.command` | 连接真实串口后可操作；演示设备不连接硬件 |
| [calibrator](calibrator/README.md) | 单屏 3D 标定工作台、逐颗保存、回零 / HOME、实时读数与备份 | `cd tools/calibrator && python3 server.py --demo` | 默认模拟；显式使用 SSH 并进入标定后才接入实机 |
| [servo-guide](servo-guide/README.md) | 舵机编号与装配对照 | `python3 -m http.server 8772 --bind 127.0.0.1 --directory tools/servo-guide/site` | 纯查看 |
| [zero-fixture](zero-fixture/README.md) | 零位标定支架：6 件 STL、装配参考和打印说明 | 下载 STL，按毫米、100% 比例交给代打商家 | 实体定位工装，不发送控制命令 |
| [silicone-sole-mold](silicone-sole-mold/README.md) | 硅胶脚底 V7 四种加厚方式试验模（正在尝试中） | 按对应版本核对尺寸，逐双配胶、压盖与脱模 | V1 原尺寸版已翻车，需皮筋兜住；本次硅胶很防滑，A–D 四版等待实验 |
| [neck-interconnect](neck-interconnect/README.md) | D0.8.3 四层排母颈部板、PCB、板级 3D、单板／六联 Gerber、BOM 与坐标；保留 D0.8.1 焊线版 | 打开 KiCad 工程；按对应版本装配，制造 ZIP 可直接上传 | PCB 已由维护者确认；C1 完整型号与独立负载温升记录待补 |

命令从仓库根目录执行。每个工具有自己的 README、来源与许可说明。工具之间不共享实机连接、标定记录或配置。
