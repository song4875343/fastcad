"""
FastCAD Python 二次开发调用示例 02：大模型生成参数化绘图脚本（LSA 一键落图）
说明：对应演示视频中“画一对啮合的渐开线直齿轮（模数4、齿数24/12、压力角20°）”的脚本调用思路。
      大模型输出标准 Python 绘图脚本到 llm_inbox/auto.py 后，用户在命令行输入 LSA + 空格即可整批落图，
      支持 Ctrl+Z 整批撤销，并自动返回执行日志供大模型自检。
"""
import math

def build_gear_profile(cx, cy, module, teeth, pressure_angle_deg=20.0):
    """生成简化渐开线直齿轮轮廓点列（示例几何逻辑）。"""
    alpha = math.radians(pressure_angle_deg)
    rp = module * teeth / 2.0
    rb = rp * math.cos(alpha)
    ra = rp + module
    rf = max(rp - 1.25 * module, 0.1)
    return {
        "center": (cx, cy),
        "pitch_radius": rp,
        "base_radius": rb,
        "tip_radius": ra,
        "root_radius": rf,
        "teeth": teeth,
    }

if __name__ == "__main__":
    g1 = build_gear_profile(0.0, 0.0, module=4.0, teeth=24)
    g2 = build_gear_profile(72.0, 0.0, module=4.0, teeth=12)
    print("Gear 1 pitch diameter:", g1["pitch_radius"] * 2)
    print("Gear 2 pitch diameter:", g2["pitch_radius"] * 2)
