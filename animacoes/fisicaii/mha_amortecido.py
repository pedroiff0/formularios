"""Movimento Harmônico Amortecido — PROTÓTIPO anterior ao roteiro (referência visual).

A versão final será reescrita a partir do roteiro do projeto Formulários Animados.

Render rascunho:  make anim-mha            (480p15)
Render final:     make anim-mha Q=h        (1080p60)
"""

import numpy as np
from manim import (
    DOWN, LEFT, RIGHT, UP, ORIGIN, PI,
    Axes, Create, Dot, FadeIn, FadeOut, Line, MathTex, Rectangle, Scene,
    Tex, Text, TransformMatchingTex, ValueTracker, VGroup, VMobject, Write,
    always_redraw, linear, SurroundingRectangle, Arrow, config,
)

config.background_color = "#0f1117"

C_MASS = "#4f9dff"
C_SPRING = "#c9d1d9"
C_FORCE_K = "#ff7b72"
C_FORCE_B = "#ffa657"
C_CURVE = "#7ee787"
C_ENV = "#8b949e"
C_SUB, C_CRIT, C_SUPER = "#7ee787", "#ffa657", "#d2a8ff"

M, K, B = 1.0, 16.0, 1.2
GAMMA = B / (2 * M)
W0 = np.sqrt(K / M)
WD = np.sqrt(W0**2 - GAMMA**2)
A0 = 1.0


def x_sub(t, g=GAMMA, w0=W0, a=A0):
    wd = np.sqrt(w0**2 - g**2)
    return a * np.exp(-g * t) * (np.cos(wd * t) + (g / wd) * np.sin(wd * t))


def x_crit(t, w0=W0, a=A0):
    return a * (1 + w0 * t) * np.exp(-w0 * t)


def x_super(t, g, w0=W0, a=A0):
    s = np.sqrt(g**2 - w0**2)
    r1, r2 = -g + s, -g - s
    c1 = a * (-r2) / (r1 - r2)
    c2 = a * r1 / (r1 - r2)
    return c1 * np.exp(r1 * t) + c2 * np.exp(r2 * t)


def spring(x0, x1, y, coils=10, amp=0.18):
    pts = [np.array([x0, y, 0])]
    lead = 0.15
    span = (x1 - x0) - 2 * lead
    pts.append(np.array([x0 + lead, y, 0]))
    for i in range(1, 2 * coils):
        xi = x0 + lead + span * i / (2 * coils)
        pts.append(np.array([xi, y + amp * (1 if i % 2 else -1), 0]))
    pts.append(np.array([x1 - lead, y, 0]))
    pts.append(np.array([x1, y, 0]))
    return VMobject(color=C_SPRING, stroke_width=3).set_points_as_corners(pts)


class Modelo(Scene):
    def construct(self):
        title = Text("Movimento Harmônico Amortecido", font_size=40).to_edge(UP)
        self.play(Write(title))

        wall = Line(UP * 0.8, DOWN * 0.8, stroke_width=6).shift(LEFT * 5 + UP * 1)
        floor = Line(LEFT * 5, RIGHT * 3, stroke_width=2, color=C_ENV).shift(UP * 0.45)
        x_eq = -1.0
        tracker = ValueTracker(0.9)

        block = always_redraw(lambda: Rectangle(width=1, height=0.9, color=C_MASS, fill_opacity=0.6)
                              .move_to([x_eq + tracker.get_value(), 0.9, 0]))
        spr = always_redraw(lambda: spring(-5, x_eq + tracker.get_value() - 0.5, 0.9))
        eq_mark = Line(UP * 0.25, DOWN * 0.25, color=C_ENV).move_to([x_eq, 0.3, 0])
        eq_lbl = MathTex("x=0", font_size=28, color=C_ENV).next_to(eq_mark, DOWN, buff=0.1)
        m_lbl = always_redraw(lambda: MathTex("m", font_size=34).move_to(block.get_center()))

        self.play(Create(wall), Create(floor), FadeIn(block), Create(spr), FadeIn(m_lbl))
        self.play(FadeIn(eq_mark), FadeIn(eq_lbl))
        self.wait()

        fk = Arrow(block.get_left() + DOWN * 0.15, block.get_left() + LEFT * 1.4 + DOWN * 0.15,
                   color=C_FORCE_K, buff=0)
        fb = Arrow(block.get_left() + UP * 0.15, block.get_left() + LEFT * 0.9 + UP * 0.15,
                   color=C_FORCE_B, buff=0)
        fk_l = MathTex("-kx", color=C_FORCE_K, font_size=30).next_to(fk, DOWN, buff=0.08)
        fb_l = MathTex(r"-b\dot{x}", color=C_FORCE_B, font_size=30).next_to(fb, UP, buff=0.08)
        self.play(Create(fk), Write(fk_l))
        self.wait(0.5)
        self.play(Create(fb), Write(fb_l))
        self.wait()

        notes = VGroup(
            Tex(r"mola (Hooke): $F_k=-kx$", color=C_FORCE_K, font_size=32),
            Tex(r"atrito viscoso: $F_b=-b\,\dot x$", color=C_FORCE_B, font_size=32),
        ).arrange(DOWN, aligned_edge=LEFT).to_edge(RIGHT).shift(UP * 1)
        self.play(FadeIn(notes, shift=LEFT * 0.3))
        self.wait(1.5)

        newton = MathTex(r"m\ddot{x}", "=", "-kx", "-", r"b\dot{x}", font_size=44).shift(DOWN * 1.6)
        newton[2].set_color(C_FORCE_K)
        newton[4].set_color(C_FORCE_B)
        lbl = Tex(r"$2^{\underline{a}}$ lei de Newton:", font_size=32).next_to(newton, UP, buff=0.3)
        self.play(FadeIn(lbl), Write(newton))
        self.wait(2)

        self.play(FadeOut(VGroup(fk, fb, fk_l, fb_l)))
        self.play(tracker.animate.set_value(0), run_time=3, rate_func=lambda t: 1 - x_sub(6 * t) / A0)
        self.wait(2)


class Deducao(Scene):
    def construct(self):
        title = Text("Dedução", font_size=36).to_edge(UP)
        self.play(FadeIn(title))

        s1 = MathTex(r"m\ddot{x}", "+", r"b\dot{x}", "+", "kx", "=", "0")
        self.play(Write(s1))
        self.wait()

        s2 = MathTex(r"\ddot{x}", "+", r"2\gamma", r"\dot{x}", "+", r"\omega_0^2", "x", "=", "0")
        defs = MathTex(r"\gamma=\frac{b}{2m}", r"\qquad", r"\omega_0=\sqrt{\frac{k}{m}}",
                       font_size=36, color=C_ENV).next_to(s2, DOWN, buff=0.6)
        self.play(TransformMatchingTex(s1, s2))
        self.play(FadeIn(defs, shift=UP * 0.2))
        self.wait(2)

        eqs = VGroup(s2, defs)
        self.play(eqs.animate.scale(0.75).to_corner(UP + LEFT).shift(DOWN * 0.8))

        ansatz = Tex(r"Tentativa: $x(t)=e^{rt}$", font_size=40)
        char = MathTex(r"r^2", "+", r"2\gamma r", "+", r"\omega_0^2", "=", "0")
        roots = MathTex(r"r", "=", r"-\gamma", r"\pm", r"\sqrt{\gamma^2-\omega_0^2}")
        VGroup(ansatz, char, roots).arrange(DOWN, buff=0.6).shift(DOWN * 0.3)
        self.play(Write(ansatz))
        self.wait()
        self.play(Write(char))
        self.wait()
        self.play(Write(roots))
        self.wait(2)

        box = SurroundingRectangle(roots[4], color=C_FORCE_B)
        tag = Tex(r"$\gamma<\omega_0$: raiz de número negativo", font_size=30,
                  color=C_FORCE_B).next_to(box, DOWN)
        self.play(Create(box), FadeIn(tag))
        self.wait(2)

        roots2 = MathTex(r"r", "=", r"-\gamma", r"\pm", r"i\,\omega_d").move_to(roots)
        wd = MathTex(r"\omega_d=\sqrt{\omega_0^2-\gamma^2}", font_size=34,
                     color=C_ENV).next_to(roots2, DOWN, buff=0.4)
        self.play(FadeOut(box), FadeOut(tag), TransformMatchingTex(roots, roots2))
        self.play(FadeIn(wd))
        self.wait(2)

        self.play(FadeOut(ansatz), FadeOut(char), FadeOut(wd), roots2.animate.shift(UP * 1.6))

        gen = MathTex(r"x(t)", "=", r"e^{-\gamma t}", r"\left(C_1 e^{i\omega_d t}+C_2 e^{-i\omega_d t}\right)")
        euler = Tex(r"Euler: $e^{i\theta}=\cos\theta+i\sin\theta$, \; $x$ real",
                    font_size=30, color=C_ENV)
        final = MathTex(r"x(t)", "=", "A", r"e^{-\gamma t}", r"\cos(\omega_d t+\varphi)", font_size=56)
        final[3].set_color(C_ENV)
        final[4].set_color(C_CURVE)
        gen.next_to(roots2, DOWN, buff=0.7)
        euler.next_to(gen, DOWN, buff=0.4)
        self.play(Write(gen))
        self.wait()
        self.play(FadeIn(euler))
        self.wait(1.5)
        final.move_to(gen)
        self.play(FadeOut(euler), TransformMatchingTex(gen, final))
        self.play(Create(SurroundingRectangle(final, color=C_CURVE, buff=0.2)))

        legend = VGroup(
            Tex(r"envoltória: $Ae^{-\gamma t}$", color=C_ENV, font_size=30),
            Tex(r"oscilação: $\cos(\omega_d t+\varphi)$", color=C_CURVE, font_size=30),
        ).arrange(RIGHT, buff=0.8).next_to(final, DOWN, buff=0.7)
        self.play(FadeIn(legend))
        self.wait(3)


class Visualizacao(Scene):
    def construct(self):
        T = 8.0
        t = ValueTracker(0)

        axes = Axes(x_range=[0, T, 1], y_range=[-1.2, 1.2, 0.5], x_length=8.5, y_length=3.6,
                    axis_config={"color": C_ENV, "stroke_opacity": 0.6},
                    tips=False).to_edge(DOWN, buff=0.6).shift(RIGHT * 1.2)
        labels = axes.get_axis_labels(MathTex("t"), MathTex("x"))
        env_up = axes.plot(lambda s: A0 * np.exp(-GAMMA * s), color=C_ENV, stroke_opacity=0.5)
        env_dn = axes.plot(lambda s: -A0 * np.exp(-GAMMA * s), color=C_ENV, stroke_opacity=0.5)
        for e in (env_up, env_dn):
            e.set_stroke(width=2)

        x_center = axes.c2p(0, 0)[0] - 1.9
        y_track = axes.c2p(0, 0)[1]
        scale = axes.c2p(0, 1)[1] - y_track

        def bob_y():
            return y_track + scale * x_sub(t.get_value())

        ceiling = Line(LEFT * 0.6, RIGHT * 0.6, stroke_width=5).move_to([x_center, 3.3, 0])
        spr = always_redraw(lambda: spring(3.3, bob_y() + 0.4, 0, coils=9, amp=0.15)
                            .rotate(PI / 2, about_point=ORIGIN).shift(RIGHT * x_center))
        bob = always_redraw(lambda: Rectangle(width=0.8, height=0.8, color=C_MASS, fill_opacity=0.6)
                            .move_to([x_center, bob_y(), 0]))
        curve = always_redraw(lambda: axes.plot(x_sub, x_range=[0, max(t.get_value(), 1e-3)],
                                                color=C_CURVE, stroke_width=4))
        dot = always_redraw(lambda: Dot(axes.c2p(t.get_value(), x_sub(t.get_value())), color=C_CURVE))
        link = always_redraw(lambda: Line(bob.get_right(), dot.get_center(), stroke_width=1.5,
                                          color=C_ENV, stroke_opacity=0.5))

        formula = MathTex(r"x(t)=Ae^{-\gamma t}\cos(\omega_d t+\varphi)", font_size=40).to_corner(UP + RIGHT)
        params = MathTex(rf"\gamma={GAMMA:.1f}\,\mathrm{{s^{{-1}}}},\ \omega_0={W0:.0f}\,\mathrm{{rad/s}}",
                         font_size=30, color=C_ENV).next_to(formula, DOWN, aligned_edge=RIGHT)

        self.play(Create(axes), FadeIn(labels), FadeIn(formula), FadeIn(params))
        self.play(Create(ceiling), FadeIn(spr), FadeIn(bob))
        self.play(Create(env_up), Create(env_dn))
        self.add(curve, dot, link)
        self.play(t.animate.set_value(T), run_time=12, rate_func=linear)
        self.wait(2)


class Regimes(Scene):
    def construct(self):
        title = Text("Três regimes", font_size=36).to_edge(UP)
        axes = Axes(x_range=[0, 4, 1], y_range=[-0.6, 1.1, 0.5], x_length=10, y_length=4.5,
                    axis_config={"color": C_ENV}, tips=False).shift(DOWN * 0.6)
        labels = axes.get_axis_labels(MathTex("t"), MathTex("x"))
        self.play(FadeIn(title), Create(axes), FadeIn(labels))

        specs = [
            (lambda s: x_sub(s, g=1.2), C_SUB, r"\gamma<\omega_0", "subamortecido"),
            (lambda s: x_crit(s), C_CRIT, r"\gamma=\omega_0", "crítico"),
            (lambda s: x_super(s, g=10.0), C_SUPER, r"\gamma>\omega_0", "superamortecido"),
        ]
        legend = VGroup()
        for f, c, cond, name in specs:
            g = axes.plot(f, x_range=[0, 4, 0.01], color=c, stroke_width=4)
            row = VGroup(MathTex(cond, color=c, font_size=32), Text(name, color=c, font_size=24)).arrange(RIGHT)
            legend.add(row)
            legend.arrange(DOWN, aligned_edge=LEFT).to_corner(UP + RIGHT).shift(DOWN * 0.8)
            self.play(Create(g), FadeIn(row), run_time=2.5)
            self.wait()

        note = Tex(r"crítico: volta ao equilíbrio no menor tempo, sem oscilar",
                   font_size=30, color=C_CRIT).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note))
        self.wait(3)
