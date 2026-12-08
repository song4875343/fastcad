"""
FastCAD Python 二次开发调用示例 01：读取 NumPy SoA 平面几何数组与天正构件
说明：本文件为公开展示接口风格示例，需配合 FastCAD 正式版或 SDK 环境运行。
"""

def analyze_drawing_for_ai_review(session):
    """从无头会话直接读取结构化 NumPy 数组，无缝对接 AI 审图或图神经网络。"""
    # 1. 读取纯 NumPy SoA 平面线段数组: shape = (N, 4) -> [x1, y1, x2, y2]
    lines = session.scene.lines
    texts = session.scene.texts

    # 2. 读取已解析的天正建筑代理对象（墙体、门窗、轴网、标高、标注）
    tch_walls = session.tianzheng.walls
    tch_doors = session.tianzheng.doors

    print(f"[FastCAD] 线段数量: {len(lines)}")
    print(f"[FastCAD] 文字标注: {len(texts)}")
    print(f"[FastCAD] 天正墙体: {len(tch_walls)} 段 | 天正门窗: {len(tch_doors)} 个")

    # 3. 示例：筛选长度大于 3000mm 的主墙段并在画布中高亮标记
    long_walls = [w for w in tch_walls if w.length >= 3000.0]
    session.highlight_entities([w.handle for w in long_walls], color=(255, 165, 0))
    return long_walls
