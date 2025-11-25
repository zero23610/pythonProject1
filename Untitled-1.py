# -*- coding: utf-8 -*-
"""
两个重要极限的专业教学动画
参考工业互联网微课标准进行优化
包含完整的5段式结构：开场、知识、应用、总结、拓展
"""

import sys
import os
os.environ['PYTHONIOENCODING'] = 'utf-8'
os.environ['PYTHONUTF8'] = '1'

from manim import *
import numpy as np

np.random.seed(42)

# ==================== 专业配色方案 ====================
class ProColors:
    """微课专业配色方案 - 优化版"""
    BG = "#FFFBF0"              # 浅色背景
    PRIMARY = "#1976D2"          # 专业蓝
    SECONDARY = "#FF6F00"        # 活力橙
    TEXT_DARK = "#1A1A1A"        # 深色文字
    TEXT_MID = "#4A4A4A"         # 中色文字
    TEXT_LIGHT = "#757575"       # 浅色文字
    MATH_BLUE = PRIMARY          # 数学公式蓝
    MATH_HIGHLIGHT = "#D32F2F"   # 重点红
    GOLD = "#FFA000"             # 金色强调
    SUCCESS = "#388E3C"          # 成功绿

# ==================== 工具函数 ====================
def robust_sinc(x):
    """稳定的sinc函数"""
    epsilon = 1e-8
    if isinstance(x, (int, float)):
        return 1.0 if abs(x) < epsilon else np.sin(x) / x
    else:
        x = np.asarray(x, dtype=float)
        result = np.ones_like(x)
        mask = np.abs(x) >= epsilon
        result[mask] = np.sin(x[mask]) / x[mask]
        return result

# ==================== 第1段：开场导入 ====================
class Segment1Introduction(Scene):
    """开场导入 - 建立情境"""
    def construct(self):
        self.camera.background_color = ProColors.BG
        
        # 标题
        title = Text(
            "函数的两个重要极限",
            font="Microsoft YaHei",
            font_size=52,
            color=ProColors.PRIMARY,
            weight=BOLD
        ).to_edge(UP, buff=0.8)
        
        subtitle = Text(
            "从0/0到无穷的突破",
            font="Microsoft YaHei",
            font_size=32,
            color=ProColors.SECONDARY,
            slant=ITALIC
        ).next_to(title, DOWN, buff=0.3)
        
        # 配音：同学们好，欢迎来到今天的微课
        self.play(Write(title), run_time=2.0)
        self.wait(1.0)
        self.play(Write(subtitle), run_time=1.5)
        self.wait(1.0)
        
        # 工业场景描述
        scene_box = RoundedRectangle(
            width=11, height=2.5,
            corner_radius=0.3,
            color=ProColors.SECONDARY,
            fill_opacity=0.15,
            stroke_width=3
        ).shift(DOWN * 1.5)
        
        scene_title = Text(
            "真实场景：智能制造中的关键问题",
            font="Microsoft YaHei",
            font_size=24,
            color=ProColors.TEXT_DARK,
            weight=BOLD
        ).to_edge(UP).shift(DOWN * 1.5)
        
        scene_content = VGroup(
            Text("• 设备启动瞬间的加速度 = ?", font="Microsoft YaHei", font_size=18, color=ProColors.TEXT_MID),
            Text("• 连续复利的最大收益率 = ?", font="Microsoft YaHei", font_size=18, color=ProColors.TEXT_MID),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).shift(DOWN * 0.8)
        
        self.play(Create(scene_box), run_time=1.2)
        self.play(Write(scene_title), run_time=1.5)
        self.play(Write(scene_content), run_time=2.0)
        self.wait(2.5)
        
        # 配音：这些问题都涉及一个共同的数学困境...
        problem_label = Text(
            "共同难点：0/0 型不定式",
            font="Microsoft YaHei",
            font_size=28,
            color=ProColors.MATH_HIGHLIGHT,
            weight=BOLD
        ).next_to(scene_box, DOWN, buff=0.6)
        
        self.play(
            FadeOut(scene_title, scene_content),
            Write(problem_label),
            run_time=1.5
        )
        self.wait(2.0)
        
        self.play(FadeOut(VGroup(title, subtitle, scene_box, problem_label)), run_time=1.5)
        self.wait(0.5)

# ==================== 第2段：知识探究 ====================
class Segment2Knowledge(Scene):
    """知识探究 - 两个重要极限"""
    def construct(self):
        self.camera.background_color = ProColors.BG
        
        # 极限1介绍
        limit1_title = Text(
            "极限 1：sin(x)/x 型",
            font="Microsoft YaHei",
            font_size=40,
            color=ProColors.PRIMARY,
            weight=BOLD
        ).to_edge(UP, buff=1)
        
        limit1_formula = MathTex(
            r"\lim_{x \to 0} \frac{\sin x}{x} = 1",
            font_size=52,
            color=ProColors.MATH_BLUE
        ).next_to(limit1_title, DOWN, buff=0.6)
        
        limit1_box = SurroundingRectangle(
            limit1_formula,
            color=ProColors.PRIMARY,
            buff=0.3,
            stroke_width=4
        )
        
        self.play(Write(limit1_title), run_time=1.5)
        self.play(Write(limit1_formula), Create(limit1_box), run_time=2.0)
        self.wait(2.0)
        
        # 配音：这是一个关键的极限...
        info1 = VGroup(
            Text("类型：0/0 型不定式", font="Microsoft YaHei", font_size=22, color=ProColors.TEXT_MID),
            Text("应用：三角函数求导、圆的性质", font="Microsoft YaHei", font_size=22, color=ProColors.TEXT_MID),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT).shift(DOWN * 2)
        
        self.play(Write(info1), run_time=2.0)
        self.wait(1.5)
        
        # 极限2介绍
        self.play(
            FadeOut(limit1_title, limit1_box, info1),
            limit1_formula.animate.scale(0.6).to_edge(UP).shift(LEFT * 5),
            run_time=1.5
        )
        self.wait(0.5)
        
        limit2_title = Text(
            "极限 2：(1+1/x)^x 型",
            font="Microsoft YaHei",
            font_size=40,
            color=ProColors.SECONDARY,
            weight=BOLD
        ).to_edge(UP, buff=1)
        
        limit2_formula = MathTex(
            r"\lim_{x \to \infty} \left(1+\frac{1}{x}\right)^x = e",
            font_size=52,
            color=ProColors.SECONDARY
        ).next_to(limit2_title, DOWN, buff=0.6)
        
        limit2_box = SurroundingRectangle(
            limit2_formula,
            color=ProColors.SECONDARY,
            buff=0.3,
            stroke_width=4
        )
        
        self.play(Write(limit2_title), run_time=1.5)
        self.play(Write(limit2_formula), Create(limit2_box), run_time=2.0)
        self.wait(2.0)
        
        # 配音：这个极限涉及自然常数e...
        info2 = VGroup(
            Text("类型：1^∞ 型不定式", font="Microsoft YaHei", font_size=22, color=ProColors.TEXT_MID),
            Text("应用：复利计算、指数函数、概率统计", font="Microsoft YaHei", font_size=22, color=ProColors.TEXT_MID),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT).shift(DOWN * 2)
        
        self.play(Write(info2), run_time=2.0)
        self.wait(1.5)
        
        self.play(FadeOut(VGroup(
            limit1_formula, limit2_title, limit2_formula, limit2_box, info2
        )), run_time=1.5)
        self.wait(0.5)

# ==================== 第3段：应用实践 ====================
class Segment3Application(Scene):
    """应用实践 - 洛必达法则"""
    def construct(self):
        self.camera.background_color = ProColors.BG
        
        # 标题
        title = Text(
            "解决方法：洛必达法则",
            font="Microsoft YaHei",
            font_size=44,
            color=ProColors.PRIMARY,
            weight=BOLD
        ).to_edge(UP, buff=0.8)
        
        self.play(Write(title), run_time=1.5)
        self.wait(1.0)
        
        # 法则内容
        rule_box = RoundedRectangle(
            width=10, height=3,
            corner_radius=0.3,
            color=ProColors.PRIMARY,
            fill_opacity=0.1,
            stroke_width=3
        ).shift(UP * 0.5)
        
        rule_content = VGroup(
            Text("条件1：lim f(x) = 0，lim g(x) = 0", 
                 font="Microsoft YaHei", font_size=20, color=ProColors.TEXT_DARK),
            Text("条件2：f(x), g(x) 可导，g'(x) ≠ 0", 
                 font="Microsoft YaHei", font_size=20, color=ProColors.TEXT_DARK),
            Text("条件3：lim f'(x)/g'(x) 存在", 
                 font="Microsoft YaHei", font_size=20, color=ProColors.TEXT_DARK),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(rule_box)
        
        self.play(Create(rule_box), Write(rule_content), run_time=2.5)
        self.wait(1.5)
        
        # 配音：满足这三个条件时...
        conclusion = MathTex(
            r"\lim_{x \to x_0} \frac{f(x)}{g(x)} = \lim_{x \to x_0} \frac{f'(x)}{g'(x)}",
            font_size=44,
            color=ProColors.SUCCESS
        ).next_to(rule_box, DOWN, buff=0.6)
        
        conclusion_box = SurroundingRectangle(
            conclusion,
            color=ProColors.SUCCESS,
            buff=0.3,
            stroke_width=4
        )
        
        self.play(Write(conclusion), Create(conclusion_box), run_time=2.0)
        self.wait(2.0)
        
        self.play(FadeOut(VGroup(
            title, rule_box, rule_content, conclusion, conclusion_box
        )), run_time=1.5)
        self.wait(0.5)

# ==================== 第4段：典型例题 ====================
class Segment4Examples(Scene):
    """典型例题 - 具体应用"""
    def construct(self):
        self.camera.background_color = ProColors.BG
        
        # 例题1
        self.example_sinc()
        self.wait(1.0)
        
        # 例题2
        self.example_euler()
        self.wait(1.0)

    def example_sinc(self):
        """例题1：lim sin(x)/x"""
        header = Rectangle(
            width=14, height=0.8,
            color=ProColors.PRIMARY,
            fill_opacity=0.95,
            stroke_width=0
        ).to_edge(UP, buff=0)
        
        header_text = Text(
            "例题1：求 lim(x→0) sin(x)/x",
            font="Microsoft YaHei",
            font_size=28,
            color=WHITE,
            weight=BOLD
        ).move_to(header)
        
        self.play(FadeIn(header), Write(header_text), run_time=1.5)
        self.wait(0.5)
        
        # 解题步骤
        steps = VGroup(
            Text("步骤1：确认类型 → 0/0 型", font="Microsoft YaHei", font_size=22, color=ProColors.TEXT_DARK),
            Text("步骤2：应用洛必达 → (sin x)' / (x)' = cos x / 1", font="Microsoft YaHei", font_size=22, color=ProColors.TEXT_DARK),
            Text("步骤3：代入求值 → cos(0) = 1", font="Microsoft YaHei", font_size=22, color=ProColors.MATH_HIGHLIGHT, weight=BOLD),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).shift(UP * 0.5)
        
        self.play(Write(steps[0], run_time=1.5))
        self.wait(1.0)
        self.play(Write(steps[1], run_time=1.8))
        self.wait(1.0)
        self.play(Write(steps[2], run_time=1.5))
        self.wait(1.5)
        
        # 函数图像
        axes = Axes(
            x_range=[-3*PI, 3*PI, PI],
            y_range=[-0.3, 1.3, 0.5],
            tips=False,
            axis_config={"color": ProColors.TEXT_LIGHT, "stroke_width": 2},
        ).scale(0.4).shift(DOWN * 1.2)
        
        curve = axes.plot(robust_sinc, x_range=[-3*PI, 3*PI, 0.02], 
                         color=ProColors.PRIMARY, stroke_width=3)
        
        asymptote = axes.plot(lambda x: 1, x_range=[-3*PI, 3*PI], 
                             color=ProColors.SECONDARY, stroke_width=2, stroke_opacity=0.6)
        
        dot = Dot(axes.c2p(0, 1), color=ProColors.MATH_HIGHLIGHT, radius=0.08)
        
        self.play(
            FadeOut(steps),
            Create(axes),
            run_time=1.5
        )
        self.play(Create(curve), Create(asymptote), FadeIn(dot), run_time=2.0)
        self.wait(1.5)
        
        self.play(FadeOut(VGroup(header, header_text, axes, curve, asymptote, dot)), run_time=1.5)

    def example_euler(self):
        """例题2：lim (1+1/x)^x"""
        header = Rectangle(
            width=14, height=0.8,
            color=ProColors.SECONDARY,
            fill_opacity=0.95,
            stroke_width=0
        ).to_edge(UP, buff=0)
        
        header_text = Text(
            "例题2：求 lim(x→∞) (1+1/x)^x",
            font="Microsoft YaHei",
            font_size=28,
            color=WHITE,
            weight=BOLD
        ).move_to(header)
        
        self.play(FadeIn(header), Write(header_text), run_time=1.5)
        self.wait(0.5)
        
        # 注记：这个需要对数处理
        note = Text(
            "技巧：取对数转化为 0/0 型",
            font="Microsoft YaHei",
            font_size=20,
            color=ProColors.GOLD,
            slant=ITALIC
        ).shift(UP * 1.2)
        
        # 解题步骤
        steps = VGroup(
            Text("令 y = (1+1/x)^x，则 ln(y) = x·ln(1+1/x)", font="Microsoft YaHei", font_size=20, color=ProColors.TEXT_DARK),
            Text("lim ln(y) = lim ln(1+1/x)/(1/x) → 0/0 型", font="Microsoft YaHei", font_size=20, color=ProColors.TEXT_DARK),
            Text("应用洛必达：lim (1/(1+1/x))/(−1/x²) = 1", font="Microsoft YaHei", font_size=20, color=ProColors.TEXT_DARK),
            Text("因此 lim y = e^1 = e", font="Microsoft YaHei", font_size=22, color=ProColors.MATH_HIGHLIGHT, weight=BOLD),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).shift(UP * 0.2)
        
        self.play(Write(note), run_time=1.2)
        self.wait(0.5)
        self.play(Write(steps, run_time=2.5))
        self.wait(2.0)
        
        self.play(FadeOut(VGroup(header, header_text, note, steps)), run_time=1.5)

# ==================== 第5段：课堂小结 ====================
class Segment5Summary(Scene):
    """课堂小结 - 知识框架"""
    def construct(self):
        self.camera.background_color = ProColors.BG
        
        title = Text(
            "课堂小结",
            font="Microsoft YaHei",
            font_size=48,
            color=ProColors.PRIMARY,
            weight=BOLD
        ).to_edge(UP, buff=0.8)
        
        self.play(Write(title), run_time=1.5)
        self.wait(0.5)
        
        # 中心节点
        center = Circle(radius=0.8, color=ProColors.PRIMARY, fill_opacity=0.15, stroke_width=4)
        center_text = Text("两个重要极限", font="Microsoft YaHei", font_size=20, color=ProColors.PRIMARY, weight=BOLD)
        center_text.move_to(center)
        
        # 四个分支
        branches = [
            ("sin(x)/x", ["微积分基础", "圆周率计算"], ProColors.PRIMARY, UP + LEFT * 3),
            ("(1+1/x)^x", ["自然常数e", "连续复利"], ProColors.SECONDARY, UP + RIGHT * 3),
            ("洛必达法则", ["求导方法", "对数化简"], ProColors.SUCCESS, DOWN + LEFT * 3),
            ("工业应用", ["设备启动", "增长模型"], ProColors.GOLD, DOWN + RIGHT * 3),
        ]
        
        for title_text, items, color, pos in branches:
            node_box = RoundedRectangle(
                width=2.8, height=1.8,
                corner_radius=0.2,
                color=color,
                fill_opacity=0.1,
                stroke_width=3
            ).shift(pos)
            
            node_title = Text(title_text, font="Microsoft YaHei", font_size=18, color=color, weight=BOLD)
            node_items = VGroup(*[
                Text(f"• {item}", font="Microsoft YaHei", font_size=14, color=ProColors.TEXT_MID)
                for item in items
            ]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            
            node_content = VGroup(node_title, node_items).arrange(DOWN, buff=0.2)
            node_content.move_to(node_box)
            
            branch = VGroup(node_box, node_content)
            self.play(Create(branch), run_time=1.2)
            
            line = Line(center.get_edge_center(pos/np.linalg.norm(pos)), 
                       node_box.get_edge_center(-pos/np.linalg.norm(pos)),
                       color=ProColors.TEXT_LIGHT, stroke_width=2)
            self.play(Create(line), run_time=0.8)
            self.wait(0.5)
        
        # 中心节点后显示
        self.play(Create(center), Write(center_text), run_time=1.5)
        self.wait(2.0)
        
        self.play(FadeOut(VGroup(title, center, center_text)), run_time=1.5)
        self.wait(0.5)

# ==================== 第6段：课程结束 ====================
class Segment6Closing(Scene):
    """课程结束 - 感谢与拓展"""
    def construct(self):
        self.camera.background_color = ProColors.BG
        
        # 感谢文字
        thanks = Text(
            "谢谢观看！",
            font="Microsoft YaHei",
            font_size=64,
            color=ProColors.SECONDARY,
            weight=BOLD
        )
        
        subtitle = Text(
            "下节课：泰勒级数与函数逼近",
            font="Microsoft YaHei",
            font_size=32,
            color=ProColors.TEXT_MID,
            slant=ITALIC
        ).next_to(thanks, DOWN, buff=0.5)
        
        self.play(Write(thanks), run_time=2.0)
        self.wait(1.0)
        self.play(Write(subtitle), run_time=1.5)
        self.wait(3.0)
        
        self.play(FadeOut(VGroup(thanks, subtitle)), run_time=2.0)
        self.wait(0.5)

# ==================== 完整课程 ====================
class CompleteLimitsCourse(Scene):
    """完整的两个重要极限微课"""
    def construct(self):
        self.camera.background_color = ProColors.BG
        
        scenes = [
            Segment1Introduction,
            Segment2Knowledge,
            Segment3Application,
            Segment4Examples,
            Segment5Summary,
            Segment6Closing
        ]
        
        for SceneClass in scenes:
            scene = SceneClass()
            scene.camera.background_color = ProColors.BG
            scene.construct()
            self.wait(0.5)

# ==================== 渲染说明 ====================
if __name__ == "__main__":
    print("=" * 70)
    print("🎬 两个重要极限 - 专业微课制作")
    print("=" * 70)
    print("\n✨ 优化亮点：")
    print("   ✓ 专业配色方案（蓝橙绿金配色）")
    print("   ✓ 工业应用场景融合")
    print("   ✓ 清晰的5段式结构")
    print("   ✓ 完善的排版布局")
    print("   ✓ 优化的数学公式显示")
    print("\n📺 渲染命令：")
    print("\n# 渲染单个段落（480p中等质量）：")
    print("manim -pqm 2.py Segment1Introduction")
    print("manim -pqm 2.py Segment4Examples")
    print("\n# 渲染完整课程（480p）：")
    print("manim -pqm 2.py CompleteLimitsCourse")
    print("\n# 高质量渲染（1080p，用于比赛提交）：")
    print("manim -pqh 2.py CompleteLimitsCourse")
    print("\n" + "=" * 70)