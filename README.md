# Go2-JEPA-Sim

**Go2 JEPA 本体感觉仿真 v4 — 文件夹版（不内嵌）**

GitHub: <https://github.com/xiongy26/Go2-JEPA-Sim>

打开方式：Windows 双击 `start.bat`；macOS/Linux 运行 `./start.sh`；或 `python3 start.py`。
不要直接双击 `index.html`——浏览器会拦截 file:// 下的本地文件加载，页面会停在加载界面（不是包坏了）。

结构：`index.html` + `assets/`（23 项独立资产：JS 库、MuJoCo/ORT WASM、场景 XML、16 个官方 OBJ mesh、v4 ONNX）+ 启动脚本 + 说明。

详细说明见 `Go2-JEPA仿真-v4-说明.md`（玩法、原理、实测数字、版本沿革、已知缺口、验证记录、文件夹版注意事项）。
要点：原未见集 Full-v4 存活 21/30、held-out v4 7/60、平地实际速度 0.364（预定门槛 0.385 未达，2026-12-21 经 Lam 放宽后导出）；侧坡未普遍修好、周期推扰全灭、斜坡为重力旋转等效。

模型许可证：BSD-3-Clause，见 `LICENSE-unitree_go2.txt`。
