"""
ERGODICITY: The Hidden Assumption That Changes Everything
A 3Blue1Brown-style mathematical exploration

This video explains ergodicity from first principles, building intuition
through carefully designed visual metaphors before introducing formalism.

Structure:
1. The Hook - A paradoxical gambling game
2. Two Types of Averages - Time vs Ensemble
3. When Do They Agree? - The ergodic condition
4. The Formal Definition - Mathematical beauty
5. Wealth Dynamics - Why this matters for your life
6. Deeper Connections - Physics and beyond
"""

from manim import *
import numpy as np
from scipy import stats

# ═══════════════════════════════════════════════════════════════════════════════
# COLOR PALETTE (3Blue1Brown inspired)
# ═══════════════════════════════════════════════════════════════════════════════

BLUE_E = "#1C758A"
BLUE_D = "#29ABCA"
BLUE_C = "#58C4DD"
BLUE_B = "#9CDCEB"
BLUE_A = "#C7E9F1"

TEAL_E = "#49A88F"
TEAL_D = "#55C1A7"
TEAL_C = "#5CD0B3"
TEAL_B = "#76DDC0"
TEAL_A = "#ACEAD7"

GREEN_E = "#699C52"
GREEN_D = "#77B05D"
GREEN_C = "#83C167"
GREEN_B = "#A6CF8C"
GREEN_A = "#C9E2AE"

YELLOW_E = "#E8C11C"
YELLOW_D = "#F4D345"
YELLOW_C = "#FFFF00"
YELLOW_B = "#FFEA94"
YELLOW_A = "#FFF1B6"

GOLD_E = "#C78D46"
GOLD_D = "#E1A158"
GOLD_C = "#F0AC5F"
GOLD_B = "#F9B775"
GOLD_A = "#F7C797"

RED_E = "#CF5044"
RED_D = "#E65A4C"
RED_C = "#FC6255"
RED_B = "#FF8080"
RED_A = "#F7A1A3"

MAROON_E = "#94424F"
MAROON_D = "#A24D61"
MAROON_C = "#C55F73"
MAROON_B = "#EC92AB"
MAROON_A = "#ECABC1"

PURPLE_E = "#644172"
PURPLE_D = "#715582"
PURPLE_C = "#9A72AC"
PURPLE_B = "#B189C6"
PURPLE_A = "#CAA3E8"

# Background
BG_COLOR = "#1a1a2e"
DARKER_BG = "#0f0f1a"


# ═══════════════════════════════════════════════════════════════════════════════
# SCENE 1: THE HOOK - The Paradox That Breaks Intuition
# ═══════════════════════════════════════════════════════════════════════════════

class Scene01_TheHook(Scene):
    """
    NARRATIVE:
    "Imagine I offer you a game. On each round, we flip a fair coin.
    Heads: your wealth increases by 50%
    Tails: your wealth decreases by 40%

    Would you play? The expected value seems positive...
    But watch what actually happens."

    This scene hooks the viewer with a paradox that only ergodicity can explain.
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        # Title card
        title = Text("A Game You Shouldn't Play", font_size=56, color=WHITE)
        subtitle = Text("(Even though the math says you should)", font_size=32, color=BLUE_C)
        subtitle.next_to(title, DOWN, buff=0.3)

        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(subtitle, shift=UP*0.3), run_time=1)
        self.wait(1)
        self.play(FadeOut(title), FadeOut(subtitle))

        # The game rules
        self.show_game_rules()
        self.wait(0.5)

        # Expected value calculation
        self.show_expected_value()
        self.wait(0.5)

        # The simulation reveal
        self.show_simulation()

        # The paradox statement
        self.show_paradox()

    def show_game_rules(self):
        """Display the coin flip game rules with elegant animations"""

        # Coin
        coin = Circle(radius=0.8, color=GOLD_C, fill_opacity=0.3, stroke_width=4)
        coin_text = Text("FLIP", font_size=28, color=GOLD_C)
        coin_group = VGroup(coin, coin_text).to_edge(UP, buff=1)

        self.play(GrowFromCenter(coin), Write(coin_text))

        # Outcomes
        heads_box = RoundedRectangle(
            width=4.5, height=2, corner_radius=0.2,
            color=GREEN_C, fill_opacity=0.15, stroke_width=3
        ).shift(LEFT*3 + DOWN*0.5)

        tails_box = RoundedRectangle(
            width=4.5, height=2, corner_radius=0.2,
            color=RED_C, fill_opacity=0.15, stroke_width=3
        ).shift(RIGHT*3 + DOWN*0.5)

        heads_title = Text("HEADS", font_size=28, color=GREEN_C)
        heads_title.next_to(heads_box, UP, buff=0.2)

        tails_title = Text("TAILS", font_size=28, color=RED_C)
        tails_title.next_to(tails_box, UP, buff=0.2)

        heads_effect = MathTex(r"W \rightarrow 1.5 \times W", font_size=36, color=GREEN_B)
        heads_effect.move_to(heads_box)
        heads_pct = Text("+50%", font_size=32, color=GREEN_A)
        heads_pct.next_to(heads_effect, DOWN, buff=0.2)

        tails_effect = MathTex(r"W \rightarrow 0.6 \times W", font_size=36, color=RED_B)
        tails_effect.move_to(tails_box)
        tails_pct = Text("-40%", font_size=32, color=RED_A)
        tails_pct.next_to(tails_effect, DOWN, buff=0.2)

        # Animate outcomes
        self.play(
            Create(heads_box), Create(tails_box),
            Write(heads_title), Write(tails_title),
            run_time=1.5
        )

        # Draw arrows from coin to boxes
        arrow_left = Arrow(
            coin.get_bottom(), heads_box.get_top(),
            color=GREEN_C, buff=0.2, stroke_width=3
        )
        arrow_right = Arrow(
            coin.get_bottom(), tails_box.get_top(),
            color=RED_C, buff=0.2, stroke_width=3
        )

        prob_left = MathTex(r"p = 0.5", font_size=24, color=GREEN_C)
        prob_left.next_to(arrow_left, LEFT, buff=0.1)
        prob_right = MathTex(r"p = 0.5", font_size=24, color=RED_C)
        prob_right.next_to(arrow_right, RIGHT, buff=0.1)

        self.play(
            GrowArrow(arrow_left), GrowArrow(arrow_right),
            Write(prob_left), Write(prob_right)
        )

        self.play(
            Write(heads_effect), Write(tails_effect),
            FadeIn(heads_pct), FadeIn(tails_pct)
        )

        self.wait(2)

        # Store for later
        self.game_elements = VGroup(
            coin, coin_text, heads_box, tails_box,
            heads_title, tails_title, heads_effect, tails_effect,
            heads_pct, tails_pct, arrow_left, arrow_right,
            prob_left, prob_right
        )

        # Shrink and move to corner
        self.play(
            self.game_elements.animate.scale(0.4).to_corner(UL, buff=0.3),
            run_time=1.5
        )

    def show_expected_value(self):
        """Show the expected value calculation - seems positive!"""

        ev_title = Text("Expected Value", font_size=42, color=BLUE_C)
        ev_title.to_edge(UP, buff=0.8).shift(RIGHT*1.5)

        self.play(Write(ev_title))

        # Build up the calculation step by step
        calc_lines = VGroup(
            MathTex(r"\mathbb{E}[\text{multiplier}]", font_size=38),
            MathTex(r"= 0.5 \times 1.5 + 0.5 \times 0.6", font_size=38),
            MathTex(r"= 0.75 + 0.30", font_size=38),
            MathTex(r"= 1.05", font_size=42, color=GREEN_C),
        )

        calc_lines.arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        calc_lines.next_to(ev_title, DOWN, buff=0.6)

        for line in calc_lines[:-1]:
            self.play(Write(line), run_time=0.8)

        # Emphasize the result
        self.play(Write(calc_lines[-1]), run_time=1)

        # Box around result
        result_box = SurroundingRectangle(
            calc_lines[-1], color=GREEN_C, buff=0.2, stroke_width=3
        )
        self.play(Create(result_box))

        # Interpretation
        interp = Text(
            "On average, you gain 5% per round!",
            font_size=32, color=GREEN_B
        )
        interp.next_to(result_box, DOWN, buff=0.5)

        self.play(Write(interp))
        self.wait(1)

        # Question
        question = Text(
            "Should you play this game forever?",
            font_size=36, color=YELLOW_C
        )
        question.next_to(interp, DOWN, buff=0.6)

        self.play(Write(question))
        self.wait(2)

        # Clear for simulation
        self.ev_elements = VGroup(
            ev_title, calc_lines, result_box, interp, question
        )
        self.play(FadeOut(self.ev_elements))

    def show_simulation(self):
        """Run a visual simulation showing what really happens"""

        sim_title = Text("Let's Simulate 1000 Players", font_size=42, color=BLUE_C)
        sim_title.to_edge(UP, buff=0.5)
        self.play(Write(sim_title))

        # Create axes for wealth over time
        axes = Axes(
            x_range=[0, 100, 20],
            y_range=[0, 3, 0.5],
            x_length=10,
            y_length=5,
            axis_config={"color": BLUE_B, "include_tip": False},
            x_axis_config={"numbers_to_include": [0, 20, 40, 60, 80, 100]},
            y_axis_config={"numbers_to_include": [0, 1, 2, 3]},
        ).shift(DOWN*0.5)

        x_label = Text("Rounds Played", font_size=24, color=BLUE_B)
        x_label.next_to(axes.x_axis, DOWN, buff=0.3)
        y_label = Text("Wealth (relative to start)", font_size=24, color=BLUE_B)
        y_label.next_to(axes.y_axis, LEFT, buff=0.3).rotate(90*DEGREES)

        self.play(Create(axes), Write(x_label), Write(y_label))

        # Starting wealth line
        start_line = axes.get_horizontal_line(
            axes.c2p(100, 1), color=YELLOW_C, stroke_width=2
        )
        start_label = Text("Starting Wealth", font_size=20, color=YELLOW_C)
        start_label.next_to(start_line, RIGHT, buff=0.2)

        self.play(Create(start_line), Write(start_label))

        # Simulate multiple trajectories
        np.random.seed(42)
        n_players = 50
        n_rounds = 100

        trajectories = []
        for _ in range(n_players):
            wealth = [1.0]
            for _ in range(n_rounds):
                if np.random.random() < 0.5:
                    wealth.append(wealth[-1] * 1.5)
                else:
                    wealth.append(wealth[-1] * 0.6)
            trajectories.append(wealth)

        # Draw trajectories progressively
        trajectory_lines = VGroup()

        for i, traj in enumerate(trajectories[:20]):  # Show 20 for clarity
            points = [axes.c2p(t, min(traj[t], 3)) for t in range(len(traj))]

            # Color based on final outcome
            if traj[-1] > 1:
                color = GREEN_C
            elif traj[-1] > 0.1:
                color = YELLOW_C
            else:
                color = RED_C

            line = VMobject(color=color, stroke_width=1.5, stroke_opacity=0.6)
            line.set_points_smoothly(points)
            trajectory_lines.add(line)

        # Animate trajectories appearing
        self.play(
            LaggedStart(*[Create(line) for line in trajectory_lines], lag_ratio=0.1),
            run_time=4
        )

        self.wait(1)

        # Show statistics
        final_wealths = [traj[-1] for traj in trajectories]
        median_wealth = np.median(final_wealths)
        mean_wealth = np.mean(final_wealths)
        pct_below_start = sum(1 for w in final_wealths if w < 1) / len(final_wealths) * 100

        stats_box = RoundedRectangle(
            width=5, height=3, corner_radius=0.2,
            color=BLUE_D, fill_opacity=0.2, stroke_width=2
        ).to_edge(RIGHT, buff=0.3).shift(DOWN*0.5)

        stats_title = Text("After 100 Rounds:", font_size=28, color=BLUE_C)
        stat1 = Text(f"Median wealth: {median_wealth:.4f}", font_size=22, color=RED_C)
        stat2 = Text(f"Mean wealth: {mean_wealth:.1f}", font_size=22, color=GREEN_C)
        stat3 = Text(f"Players below start: {pct_below_start:.0f}%", font_size=22, color=RED_C)

        stats_content = VGroup(stats_title, stat1, stat2, stat3)
        stats_content.arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        stats_content.move_to(stats_box)

        self.play(Create(stats_box), Write(stats_content), run_time=2)

        self.wait(2)

        # Highlight the shocking truth
        shock = Text(
            "Most players lose everything!",
            font_size=36, color=RED_C
        )
        shock.to_edge(DOWN, buff=0.5)
        shock_box = SurroundingRectangle(shock, color=RED_C, buff=0.2)

        self.play(Write(shock), Create(shock_box))
        self.wait(2)

        # Store and clear
        self.sim_elements = VGroup(
            sim_title, axes, x_label, y_label, start_line, start_label,
            trajectory_lines, stats_box, stats_content, shock, shock_box
        )

        self.play(FadeOut(self.sim_elements), FadeOut(self.game_elements))

    def show_paradox(self):
        """Present the paradox clearly"""

        paradox_title = Text("The Paradox", font_size=56, color=PURPLE_C)
        paradox_title.to_edge(UP, buff=1)

        self.play(Write(paradox_title))

        # Two statements
        statement1 = VGroup(
            Text("The Math Says:", font_size=32, color=GREEN_C),
            Text("+5% expected return per round", font_size=28, color=GREEN_B),
            Text("\"Play forever!\"", font_size=28, color=GREEN_A)
        ).arrange(DOWN, buff=0.2)

        statement2 = VGroup(
            Text("Reality Says:", font_size=32, color=RED_C),
            Text("Almost everyone goes broke", font_size=28, color=RED_B),
            Text("\"Don't play at all!\"", font_size=28, color=RED_A)
        ).arrange(DOWN, buff=0.2)

        statement1.shift(LEFT*3.5)
        statement2.shift(RIGHT*3.5)

        vs_text = Text("VS", font_size=48, color=YELLOW_C)

        self.play(FadeIn(statement1, shift=RIGHT))
        self.play(Write(vs_text))
        self.play(FadeIn(statement2, shift=LEFT))

        self.wait(2)

        # The key question
        key_q = Text(
            "How can the math be right, but the outcome wrong?",
            font_size=36, color=YELLOW_C
        )
        key_q.shift(DOWN*1.5)

        self.play(Write(key_q))
        self.wait(1)

        # The answer hint
        answer = Text(
            "The answer lies in a concept called ERGODICITY",
            font_size=32, color=BLUE_C
        )
        answer.next_to(key_q, DOWN, buff=0.5)

        ergodicity_text = Text("ERGODICITY", font_size=64, color=BLUE_C)
        ergodicity_text.next_to(answer, DOWN, buff=0.5)

        self.play(Write(answer))
        self.play(Write(ergodicity_text), run_time=1.5)

        # Glow effect on ergodicity
        self.play(
            ergodicity_text.animate.set_color(YELLOW_C),
            rate_func=there_and_back,
            run_time=1.5
        )

        self.wait(2)


# ═══════════════════════════════════════════════════════════════════════════════
# SCENE 2: TWO TYPES OF AVERAGES
# ═══════════════════════════════════════════════════════════════════════════════

class Scene02_TwoAverages(Scene):
    """
    NARRATIVE:
    "To understand ergodicity, we first need to understand that there are
    two fundamentally different ways to compute an average.

    Time Average: Follow ONE entity through time
    Ensemble Average: Look at MANY entities at one moment

    We often assume these are the same. They're not."
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        # Title
        title = Text("Two Types of Averages", font_size=52, color=BLUE_C)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title))

        # Time average explanation
        self.show_time_average()

        # Ensemble average explanation
        self.show_ensemble_average()

        # Side by side comparison
        self.show_comparison()

        # The crucial question
        self.show_crucial_question()

    def show_time_average(self):
        """Visualize time average with a single entity moving through time"""

        time_title = Text("Time Average", font_size=36, color=GREEN_C)
        time_title.shift(UP*2 + LEFT*4)

        subtitle = Text("One entity, many moments", font_size=24, color=GREEN_B)
        subtitle.next_to(time_title, DOWN, buff=0.2)

        self.play(Write(time_title), FadeIn(subtitle))

        # Create a timeline
        timeline = NumberLine(
            x_range=[0, 10, 1],
            length=8,
            color=BLUE_B,
            include_numbers=True,
            numbers_to_include=[0, 2, 4, 6, 8, 10],
            font_size=20
        ).shift(DOWN*0.5)

        time_label = Text("Time →", font_size=24, color=BLUE_B)
        time_label.next_to(timeline, DOWN, buff=0.3)

        self.play(Create(timeline), Write(time_label))

        # Single entity (person icon represented as a dot)
        entity = Dot(color=YELLOW_C, radius=0.15)
        entity.move_to(timeline.n2p(0) + UP*0.5)

        entity_label = Text("You", font_size=20, color=YELLOW_C)
        entity_label.next_to(entity, UP, buff=0.1)

        self.play(GrowFromCenter(entity), Write(entity_label))

        # Move through time, showing values
        values = [100, 150, 90, 135, 81, 122, 73, 110, 66, 99, 60]
        value_dots = VGroup()
        value_labels = VGroup()

        wealth_text = MathTex(r"W = ", font_size=28, color=WHITE)
        wealth_value = Integer(100, font_size=28, color=YELLOW_C)
        wealth_display = VGroup(wealth_text, wealth_value).arrange(RIGHT, buff=0.1)
        wealth_display.next_to(entity, RIGHT, buff=0.5)

        self.play(Write(wealth_display))

        for i in range(1, 11):
            # Move entity
            new_pos = timeline.n2p(i) + UP*0.5

            # Create trace dot at old position
            trace_dot = Dot(color=GREEN_C, radius=0.08, fill_opacity=0.5)
            trace_dot.move_to(entity.get_center())
            value_dots.add(trace_dot)

            # Value label
            val_label = Text(f"${values[i-1]}", font_size=14, color=GREEN_B)
            val_label.next_to(trace_dot, UP, buff=0.15)
            value_labels.add(val_label)

            self.play(
                entity.animate.move_to(new_pos),
                entity_label.animate.move_to(new_pos + UP*0.25),
                wealth_display.animate.next_to(new_pos + RIGHT*0.3, RIGHT, buff=0.2),
                wealth_value.animate.set_value(values[i]),
                FadeIn(trace_dot),
                FadeIn(val_label),
                run_time=0.4
            )

        # Show time average formula
        time_avg_formula = MathTex(
            r"\bar{X}_{\text{time}} = \frac{1}{T} \sum_{t=1}^{T} X_t",
            font_size=32, color=GREEN_C
        )
        time_avg_formula.to_edge(LEFT, buff=0.5).shift(DOWN*2.5)

        self.play(Write(time_avg_formula))

        # Calculate
        avg_value = np.mean(values[1:])
        result = MathTex(
            f"= \\frac{{1}}{{10}}(150 + 90 + \\cdots) = {avg_value:.0f}",
            font_size=28, color=GREEN_B
        )
        result.next_to(time_avg_formula, DOWN, buff=0.3, aligned_edge=LEFT)

        self.play(Write(result))
        self.wait(1)

        # Store elements
        self.time_elements = VGroup(
            time_title, subtitle, timeline, time_label,
            entity, entity_label, value_dots, value_labels,
            wealth_display, time_avg_formula, result
        )

        # Fade out
        self.play(FadeOut(self.time_elements))

    def show_ensemble_average(self):
        """Visualize ensemble average with many entities at one moment"""

        ens_title = Text("Ensemble Average", font_size=36, color=PURPLE_C)
        ens_title.shift(UP*2.5)

        subtitle = Text("Many entities, one moment", font_size=24, color=PURPLE_B)
        subtitle.next_to(ens_title, DOWN, buff=0.2)

        self.play(Write(ens_title), FadeIn(subtitle))

        # Create many entities
        n_entities = 20
        np.random.seed(123)

        # Arrange in a grid-like pattern
        entities = VGroup()
        for i in range(n_entities):
            dot = Dot(color=PURPLE_C, radius=0.12)
            x = (i % 5) * 1.2 - 2.4
            y = (i // 5) * 0.8 - 1
            dot.move_to(np.array([x, y, 0]))
            entities.add(dot)

        self.play(
            LaggedStart(*[GrowFromCenter(e) for e in entities], lag_ratio=0.05),
            run_time=2
        )

        # Assign values and show them
        values = np.random.choice([60, 90, 110, 150, 200, 300], size=n_entities)
        value_labels = VGroup()

        for i, (entity, val) in enumerate(zip(entities, values)):
            label = Text(f"${val}", font_size=14, color=PURPLE_B)
            label.next_to(entity, UP, buff=0.1)
            value_labels.add(label)

        self.play(
            LaggedStart(*[FadeIn(l) for l in value_labels], lag_ratio=0.03),
            run_time=1.5
        )

        # Time indicator
        time_indicator = VGroup(
            Text("t = NOW", font_size=28, color=YELLOW_C),
            Arrow(LEFT*0.5, RIGHT*0.5, color=YELLOW_C, stroke_width=2)
        ).arrange(DOWN, buff=0.1)
        time_indicator.to_edge(RIGHT, buff=1).shift(UP*0.5)

        self.play(FadeIn(time_indicator))

        # Show ensemble average formula
        ens_avg_formula = MathTex(
            r"\bar{X}_{\text{ensemble}} = \frac{1}{N} \sum_{i=1}^{N} X_i",
            font_size=32, color=PURPLE_C
        )
        ens_avg_formula.to_edge(LEFT, buff=0.5).shift(DOWN*2.5)

        self.play(Write(ens_avg_formula))

        # Calculate
        avg_value = np.mean(values)
        result = MathTex(
            f"= \\frac{{1}}{{{n_entities}}}(60 + 90 + \\cdots) = {avg_value:.0f}",
            font_size=28, color=PURPLE_B
        )
        result.next_to(ens_avg_formula, DOWN, buff=0.3, aligned_edge=LEFT)

        self.play(Write(result))
        self.wait(1)

        # Store and fade
        self.ens_elements = VGroup(
            ens_title, subtitle, entities, value_labels,
            time_indicator, ens_avg_formula, result
        )

        self.play(FadeOut(self.ens_elements))

    def show_comparison(self):
        """Side by side comparison of the two types"""

        # Split screen
        divider = Line(UP*3, DOWN*3, color=BLUE_B, stroke_width=2)

        # Time average side
        time_side = VGroup()
        time_title = Text("Time Average", font_size=32, color=GREEN_C)
        time_title.shift(LEFT*3.5 + UP*2.5)

        time_desc = VGroup(
            Text("• One person", font_size=24),
            Text("• Many time points", font_size=24),
            Text("• Sequential experience", font_size=24)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        time_desc.next_to(time_title, DOWN, buff=0.5)

        time_visual = self.create_time_visual().scale(0.7)
        time_visual.next_to(time_desc, DOWN, buff=0.5)

        time_side.add(time_title, time_desc, time_visual)

        # Ensemble side
        ens_side = VGroup()
        ens_title = Text("Ensemble Average", font_size=32, color=PURPLE_C)
        ens_title.shift(RIGHT*3.5 + UP*2.5)

        ens_desc = VGroup(
            Text("• Many people", font_size=24),
            Text("• One time point", font_size=24),
            Text("• Parallel snapshot", font_size=24)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        ens_desc.next_to(ens_title, DOWN, buff=0.5)

        ens_visual = self.create_ensemble_visual().scale(0.7)
        ens_visual.next_to(ens_desc, DOWN, buff=0.5)

        ens_side.add(ens_title, ens_desc, ens_visual)

        self.play(
            Create(divider),
            FadeIn(time_side),
            FadeIn(ens_side)
        )

        self.wait(2)

        # The assumption
        assumption_box = RoundedRectangle(
            width=10, height=1.5, corner_radius=0.2,
            color=YELLOW_C, fill_opacity=0.2, stroke_width=3
        ).shift(DOWN*2.5)

        assumption_text = Text(
            "Common assumption: These should give the same answer",
            font_size=28, color=YELLOW_C
        )
        assumption_text.move_to(assumption_box)

        self.play(Create(assumption_box), Write(assumption_text))
        self.wait(2)

        # Store
        self.comparison_elements = VGroup(
            divider, time_side, ens_side, assumption_box, assumption_text
        )

        self.play(FadeOut(self.comparison_elements))

    def create_time_visual(self):
        """Create a simple time average visual"""
        visual = VGroup()

        # Timeline
        line = Arrow(LEFT*2, RIGHT*2, color=GREEN_C, stroke_width=2)
        visual.add(line)

        # Single dot moving
        dot = Dot(color=YELLOW_C, radius=0.1)
        dot.move_to(LEFT*1.5)
        visual.add(dot)

        # Trace
        trace_dots = VGroup()
        for x in [-1.5, -0.5, 0.5, 1.5]:
            td = Dot(color=GREEN_C, radius=0.06, fill_opacity=0.5)
            td.move_to(np.array([x, 0, 0]))
            trace_dots.add(td)
        visual.add(trace_dots)

        return visual

    def create_ensemble_visual(self):
        """Create a simple ensemble average visual"""
        visual = VGroup()

        # Many dots at one moment
        for i in range(12):
            dot = Dot(color=PURPLE_C, radius=0.1)
            x = (i % 4) * 0.8 - 1.2
            y = (i // 4) * 0.6 - 0.6
            dot.move_to(np.array([x, y, 0]))
            visual.add(dot)

        return visual

    def show_crucial_question(self):
        """Pose the crucial question"""

        question = Text(
            "When do these two averages agree?",
            font_size=42, color=BLUE_C
        )
        question.shift(UP*1)

        self.play(Write(question))
        self.wait(1)

        answer = Text(
            "When the system is ERGODIC",
            font_size=38, color=YELLOW_C
        )
        answer.next_to(question, DOWN, buff=0.8)

        self.play(Write(answer))
        self.wait(1)

        # Definition preview
        definition = VGroup(
            Text("A system is ergodic if:", font_size=28, color=WHITE),
            MathTex(
                r"\lim_{T \to \infty} \bar{X}_{\text{time}} = \bar{X}_{\text{ensemble}}",
                font_size=36, color=TEAL_C
            )
        ).arrange(DOWN, buff=0.4)
        definition.next_to(answer, DOWN, buff=0.8)

        self.play(FadeIn(definition))
        self.wait(2)


# ═══════════════════════════════════════════════════════════════════════════════
# SCENE 3: ERGODIC VS NON-ERGODIC SYSTEMS
# ═══════════════════════════════════════════════════════════════════════════════

class Scene03_ErgodicVsNonErgodic(Scene):
    """
    NARRATIVE:
    "Let's see what ergodicity looks like in practice.

    Ergodic example: A gas molecule bouncing around eventually visits
    every part of the container - its time average equals the ensemble average.

    Non-ergodic example: Wealth with multiplicative growth - one person's
    trajectory doesn't represent what everyone experiences."
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        # Title
        title = Text("Ergodic vs Non-Ergodic Systems", font_size=48, color=BLUE_C)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.wait(0.5)

        # Ergodic example
        self.show_ergodic_gas()

        # Non-ergodic example
        self.show_non_ergodic_wealth()

        # Key insight
        self.show_key_insight()

    def show_ergodic_gas(self):
        """Show gas molecules as an ergodic system"""

        # Container
        container = Rectangle(
            width=5, height=4, color=BLUE_C, stroke_width=3
        ).shift(LEFT*3.5)

        label = Text("Ergodic: Gas Molecule", font_size=28, color=GREEN_C)
        label.next_to(container, UP, buff=0.3)

        self.play(Create(container), Write(label))

        # Single molecule that bounces around
        molecule = Dot(color=YELLOW_C, radius=0.15)
        molecule.move_to(container.get_center())

        self.play(GrowFromCenter(molecule))

        # Trace its path
        path_points = []
        current_pos = container.get_center()
        np.random.seed(42)

        # Generate bouncing path
        for _ in range(30):
            # Random direction
            angle = np.random.uniform(0, 2*np.pi)
            dist = np.random.uniform(0.5, 1.5)
            new_pos = current_pos + np.array([np.cos(angle)*dist, np.sin(angle)*dist, 0])

            # Bounce off walls
            container_center = container.get_center()
            half_w, half_h = 2.3, 1.8

            new_pos[0] = np.clip(new_pos[0], container_center[0]-half_w, container_center[0]+half_w)
            new_pos[1] = np.clip(new_pos[1], container_center[1]-half_h, container_center[1]+half_h)

            path_points.append(new_pos)
            current_pos = new_pos

        # Create trace
        trace = VMobject(color=GREEN_C, stroke_width=1.5, stroke_opacity=0.4)
        trace.set_points_smoothly([molecule.get_center()] + path_points)

        # Animate movement
        self.play(
            molecule.animate.move_to(path_points[-1]),
            Create(trace),
            run_time=4
        )

        # Show coverage
        coverage_text = Text(
            "Over time, visits EVERYWHERE equally",
            font_size=20, color=GREEN_B
        )
        coverage_text.next_to(container, DOWN, buff=0.3)

        self.play(Write(coverage_text))

        # Formula
        formula = MathTex(
            r"\bar{X}_{\text{time}} = \bar{X}_{\text{ensemble}}",
            font_size=28, color=GREEN_C
        )
        formula.next_to(coverage_text, DOWN, buff=0.2)
        check = Text("✓", font_size=36, color=GREEN_C)
        check.next_to(formula, RIGHT, buff=0.3)

        self.play(Write(formula), FadeIn(check))

        # Store
        self.gas_elements = VGroup(
            container, label, molecule, trace, coverage_text, formula, check
        )

        self.wait(1)

    def show_non_ergodic_wealth(self):
        """Show wealth dynamics as non-ergodic"""

        # Container for wealth paths
        wealth_box = Rectangle(
            width=5, height=4, color=RED_C, stroke_width=3
        ).shift(RIGHT*3.5)

        label = Text("Non-Ergodic: Wealth", font_size=28, color=RED_C)
        label.next_to(wealth_box, UP, buff=0.3)

        self.play(Create(wealth_box), Write(label))

        # Multiple wealth trajectories
        np.random.seed(42)
        n_paths = 8
        n_steps = 50

        paths = VGroup()

        # Create axes inside the box
        box_center = wealth_box.get_center()
        ax_origin = box_center + LEFT*2 + DOWN*1.5

        for i in range(n_paths):
            wealth = [1.0]
            for _ in range(n_steps):
                if np.random.random() < 0.5:
                    wealth.append(wealth[-1] * 1.5)
                else:
                    wealth.append(wealth[-1] * 0.6)

            # Scale to fit box
            max_w = max(wealth)
            scaled_wealth = [min(w / max(max_w, 3), 1.0) for w in wealth]

            points = []
            for t, w in enumerate(scaled_wealth):
                x = ax_origin[0] + (t / n_steps) * 4
                y = ax_origin[1] + w * 3
                points.append(np.array([x, y, 0]))

            # Color by final outcome
            final = wealth[-1]
            if final > 1:
                color = GREEN_C
            elif final > 0.1:
                color = YELLOW_C
            else:
                color = RED_C

            path = VMobject(color=color, stroke_width=2, stroke_opacity=0.7)
            path.set_points_smoothly(points)
            paths.add(path)

        self.play(
            LaggedStart(*[Create(p) for p in paths], lag_ratio=0.15),
            run_time=3
        )

        # Highlight divergence
        diverge_text = Text(
            "Paths DIVERGE - never reunite!",
            font_size=20, color=RED_B
        )
        diverge_text.next_to(wealth_box, DOWN, buff=0.3)

        self.play(Write(diverge_text))

        # Formula with X
        formula = MathTex(
            r"\bar{X}_{\text{time}} \neq \bar{X}_{\text{ensemble}}",
            font_size=28, color=RED_C
        )
        formula.next_to(diverge_text, DOWN, buff=0.2)
        cross = Text("✗", font_size=36, color=RED_C)
        cross.next_to(formula, RIGHT, buff=0.3)

        self.play(Write(formula), FadeIn(cross))

        self.wait(2)

        # Store
        self.wealth_elements = VGroup(
            wealth_box, label, paths, diverge_text, formula, cross
        )

    def show_key_insight(self):
        """Show the key insight"""

        # Fade existing to sides
        self.play(
            self.gas_elements.animate.scale(0.5).to_corner(UL, buff=0.3),
            self.wealth_elements.animate.scale(0.5).to_corner(UR, buff=0.3),
        )

        insight_box = RoundedRectangle(
            width=12, height=3, corner_radius=0.3,
            color=YELLOW_C, fill_opacity=0.15, stroke_width=3
        )

        insight_title = Text("The Key Insight", font_size=36, color=YELLOW_C)
        insight_title.shift(UP*0.8)

        insight_text = VGroup(
            Text("In ergodic systems: what happens to the average person", font_size=26),
            Text("happens to every person (given enough time).", font_size=26),
            Text("", font_size=10),
            Text("In non-ergodic systems: what happens to the average", font_size=26),
            Text("may NEVER happen to any individual.", font_size=26, color=RED_C),
        ).arrange(DOWN, buff=0.15)
        insight_text.shift(DOWN*0.3)

        self.play(Create(insight_box))
        self.play(Write(insight_title))
        self.play(Write(insight_text), run_time=3)

        self.wait(3)


# ═══════════════════════════════════════════════════════════════════════════════
# SCENE 4: THE MATHEMATICS - Formal Definition
# ═══════════════════════════════════════════════════════════════════════════════

class Scene04_FormalMath(Scene):
    """
    NARRATIVE:
    "Now let's see the formal mathematics. This is where the beauty emerges.

    We'll see:
    - Phase space and measure theory
    - The formal definition of ergodicity
    - Birkhoff's ergodic theorem
    - Why multiplicative processes are generically non-ergodic"
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        # Title
        title = Text("The Mathematics of Ergodicity", font_size=48, color=BLUE_C)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title))

        # Phase space intro
        self.show_phase_space()

        # Formal definition
        self.show_formal_definition()

        # Birkhoff's theorem
        self.show_birkhoff()

        # Why multiplication breaks ergodicity
        self.show_multiplicative_breakdown()

    def show_phase_space(self):
        """Introduce phase space concept"""

        self.play(FadeOut(self.mobjects[-1]))  # Clear title

        ps_title = Text("Phase Space", font_size=42, color=TEAL_C)
        ps_title.to_edge(UP, buff=0.5)
        self.play(Write(ps_title))

        # Create a 2D phase space
        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            x_length=6,
            y_length=6,
            axis_config={"color": BLUE_B, "include_tip": True},
        ).shift(LEFT*2)

        x_label = MathTex(r"x", font_size=32, color=BLUE_B)
        x_label.next_to(axes.x_axis, RIGHT)
        y_label = MathTex(r"p", font_size=32, color=BLUE_B)
        y_label.next_to(axes.y_axis, UP)

        self.play(Create(axes), Write(x_label), Write(y_label))

        # Explanation
        explanation = VGroup(
            Text("Phase space contains all", font_size=24),
            Text("possible states of a system", font_size=24),
            Text("", font_size=10),
            Text("Each point = one state", font_size=24, color=YELLOW_C),
            Text("(e.g., position + velocity)", font_size=20, color=YELLOW_B),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        explanation.to_edge(RIGHT, buff=1).shift(UP*1.5)

        self.play(Write(explanation))

        # A trajectory in phase space
        t = np.linspace(0, 4*np.pi, 200)
        # Ergodic trajectory - fills the space
        trajectory_points = [
            axes.c2p(2*np.sin(ti) + 0.3*np.sin(7*ti), 2*np.cos(ti) + 0.3*np.cos(11*ti))
            for ti in t
        ]

        trajectory = VMobject(color=GREEN_C, stroke_width=2)
        trajectory.set_points_smoothly(trajectory_points)

        # Current point
        point = Dot(color=YELLOW_C, radius=0.1)
        point.move_to(trajectory_points[0])

        self.play(GrowFromCenter(point))

        # Animate trajectory
        self.play(
            Create(trajectory),
            point.animate.move_to(trajectory_points[-1]),
            run_time=5,
            rate_func=linear
        )

        # Ergodic - fills the space
        ergodic_note = Text(
            "Ergodic: trajectory visits all regions",
            font_size=24, color=GREEN_C
        )
        ergodic_note.next_to(explanation, DOWN, buff=1)

        self.play(Write(ergodic_note))
        self.wait(2)

        # Clear
        self.play(FadeOut(VGroup(
            axes, x_label, y_label, explanation, trajectory, point, ergodic_note, ps_title
        )))

    def show_formal_definition(self):
        """Show the formal measure-theoretic definition"""

        def_title = Text("Formal Definition", font_size=42, color=TEAL_C)
        def_title.to_edge(UP, buff=0.5)
        self.play(Write(def_title))

        # Setup
        setup = VGroup(
            Text("Let", font_size=28),
            MathTex(r"(\Omega, \mathcal{F}, \mu)", font_size=32, color=BLUE_C),
            Text("be a probability space", font_size=28),
        ).arrange(RIGHT, buff=0.2)
        setup.next_to(def_title, DOWN, buff=0.5)

        transform = VGroup(
            Text("and", font_size=28),
            MathTex(r"T: \Omega \to \Omega", font_size=32, color=GREEN_C),
            Text("be a measure-preserving transformation", font_size=28),
        ).arrange(RIGHT, buff=0.2)
        transform.next_to(setup, DOWN, buff=0.3)

        self.play(Write(setup))
        self.play(Write(transform))

        # Definition box
        def_box = RoundedRectangle(
            width=12, height=2.5, corner_radius=0.2,
            color=YELLOW_C, fill_opacity=0.1, stroke_width=3
        ).shift(DOWN*0.5)

        definition = VGroup(
            Text("T is ergodic if:", font_size=28, color=YELLOW_C),
            MathTex(
                r"\text{For any } A \in \mathcal{F}: \quad T^{-1}(A) = A \implies \mu(A) \in \{0, 1\}",
                font_size=30
            )
        ).arrange(DOWN, buff=0.3)
        definition.move_to(def_box)

        self.play(Create(def_box), Write(definition))

        # Interpretation
        interp = VGroup(
            Text("In words:", font_size=24, color=BLUE_C),
            Text("The only sets unchanged by T are trivial", font_size=24),
            Text("(everything or nothing)", font_size=24, color=BLUE_B),
        ).arrange(DOWN, buff=0.15)
        interp.next_to(def_box, DOWN, buff=0.5)

        self.play(Write(interp))
        self.wait(2)

        # Clear for Birkhoff
        self.play(FadeOut(VGroup(def_title, setup, transform, def_box, definition, interp)))

    def show_birkhoff(self):
        """Show Birkhoff's ergodic theorem"""

        birk_title = Text("Birkhoff's Ergodic Theorem", font_size=42, color=GOLD_C)
        birk_title.to_edge(UP, buff=0.5)

        subtitle = Text("(1931)", font_size=24, color=GOLD_B)
        subtitle.next_to(birk_title, RIGHT, buff=0.3)

        self.play(Write(birk_title), Write(subtitle))

        # The theorem
        theorem_box = RoundedRectangle(
            width=12, height=3.5, corner_radius=0.2,
            color=GOLD_C, fill_opacity=0.1, stroke_width=3
        ).shift(DOWN*0.3)

        theorem = VGroup(
            Text("If T is ergodic, then for any integrable f:", font_size=26, color=WHITE),
            MathTex(
                r"\lim_{n \to \infty} \frac{1}{n} \sum_{k=0}^{n-1} f(T^k x) = \int_\Omega f \, d\mu",
                font_size=36, color=GOLD_C
            ),
            Text("for almost every x ∈ Ω", font_size=24, color=GOLD_B)
        ).arrange(DOWN, buff=0.4)
        theorem.move_to(theorem_box)

        self.play(Create(theorem_box), Write(theorem), run_time=2)

        # Translation
        translation = VGroup(
            Text("Time Average", font_size=28, color=GREEN_C),
            Text("=", font_size=28),
            Text("Space Average", font_size=28, color=PURPLE_C),
        ).arrange(RIGHT, buff=0.5)
        translation.next_to(theorem_box, DOWN, buff=0.5)

        self.play(Write(translation))

        # Emphasis
        emphasis = Text(
            "This is why statistical mechanics works!",
            font_size=28, color=YELLOW_C
        )
        emphasis.next_to(translation, DOWN, buff=0.5)

        self.play(Write(emphasis))
        self.wait(2)

        # Clear
        self.play(FadeOut(VGroup(
            birk_title, subtitle, theorem_box, theorem, translation, emphasis
        )))

    def show_multiplicative_breakdown(self):
        """Show why multiplicative processes break ergodicity"""

        title = Text("Why Multiplication Breaks Ergodicity", font_size=38, color=RED_C)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title))

        # Additive vs Multiplicative
        additive = VGroup(
            Text("Additive:", font_size=28, color=GREEN_C),
            MathTex(r"W_{t+1} = W_t + X_t", font_size=32),
            MathTex(r"W_T = W_0 + \sum_{t} X_t", font_size=28, color=GREEN_B),
        ).arrange(DOWN, buff=0.3)
        additive.shift(LEFT*4 + UP*0.5)

        multiplicative = VGroup(
            Text("Multiplicative:", font_size=28, color=RED_C),
            MathTex(r"W_{t+1} = W_t \cdot R_t", font_size=32),
            MathTex(r"W_T = W_0 \cdot \prod_{t} R_t", font_size=28, color=RED_B),
        ).arrange(DOWN, buff=0.3)
        multiplicative.shift(RIGHT*4 + UP*0.5)

        self.play(Write(additive), Write(multiplicative))

        # The key difference
        key_box = RoundedRectangle(
            width=11, height=2.5, corner_radius=0.2,
            color=YELLOW_C, fill_opacity=0.1, stroke_width=2
        ).shift(DOWN*1.5)

        key_insight = VGroup(
            Text("For multiplicative processes:", font_size=26),
            MathTex(
                r"\mathbb{E}[\log W_T] \neq \log \mathbb{E}[W_T]",
                font_size=32, color=RED_C
            ),
            Text("Jensen's inequality - the ensemble average is misleading!", font_size=24, color=YELLOW_C)
        ).arrange(DOWN, buff=0.3)
        key_insight.move_to(key_box)

        self.play(Create(key_box), Write(key_insight))

        self.wait(3)


# ═══════════════════════════════════════════════════════════════════════════════
# SCENE 5: THE COIN FLIP EXPLAINED
# ═══════════════════════════════════════════════════════════════════════════════

class Scene05_CoinFlipExplained(Scene):
    """
    NARRATIVE:
    "Now we can finally explain the paradox from the beginning.

    The expected value calculation used ensemble thinking - averaging
    across many parallel universes. But you only live in ONE universe.

    Your wealth follows multiplicative dynamics, making it non-ergodic.
    The time average (your actual experience) differs from the ensemble average."
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        title = Text("Resolving the Paradox", font_size=48, color=BLUE_C)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title))

        # Recall the game
        self.recall_game()

        # The correct calculation
        self.correct_calculation()

        # Visual comparison
        self.visual_comparison()

        # The resolution
        self.resolution()

    def recall_game(self):
        """Briefly recall the game"""

        game_recap = VGroup(
            Text("The Game:", font_size=32, color=YELLOW_C),
            Text("Heads (+50%): multiply by 1.5", font_size=26, color=GREEN_C),
            Text("Tails (-40%): multiply by 0.6", font_size=26, color=RED_C),
            Text("Each outcome has 50% probability", font_size=26),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        game_recap.to_edge(LEFT, buff=1).shift(UP*1)

        self.play(Write(game_recap))
        self.wait(1)

        self.game_recap = game_recap

    def correct_calculation(self):
        """Show both calculations side by side"""

        # Ensemble average (wrong for individuals)
        ens_calc = VGroup(
            Text("Ensemble Average", font_size=28, color=PURPLE_C),
            Text("(Expected Value)", font_size=22, color=PURPLE_B),
            MathTex(r"\mathbb{E}[R] = 0.5(1.5) + 0.5(0.6) = 1.05", font_size=26),
            MathTex(r"\text{Growth: } +5\%", font_size=26, color=GREEN_C),
        ).arrange(DOWN, buff=0.2)
        ens_calc.to_edge(RIGHT, buff=0.8).shift(UP*1.5)

        ens_box = SurroundingRectangle(ens_calc, color=PURPLE_C, buff=0.3)

        self.play(Write(ens_calc), Create(ens_box))

        # Time average (correct for individuals)
        time_calc = VGroup(
            Text("Time Average", font_size=28, color=GREEN_C),
            Text("(What YOU experience)", font_size=22, color=GREEN_B),
            MathTex(r"\mathbb{E}[\log R] = 0.5\log(1.5) + 0.5\log(0.6)", font_size=26),
            MathTex(r"= 0.5(0.405) + 0.5(-0.511)", font_size=26),
            MathTex(r"= -0.053", font_size=26),
            MathTex(r"\text{Growth: } -5.2\%", font_size=26, color=RED_C),
        ).arrange(DOWN, buff=0.15)
        time_calc.to_edge(RIGHT, buff=0.8).shift(DOWN*1.8)

        time_box = SurroundingRectangle(time_calc, color=GREEN_C, buff=0.3)

        self.play(Write(time_calc), Create(time_box))

        # Arrow showing which is relevant
        arrow = Arrow(
            time_box.get_left() + LEFT*0.5, time_box.get_left(),
            color=YELLOW_C, stroke_width=4
        )
        relevant = Text("← This is YOUR reality", font_size=24, color=YELLOW_C)
        relevant.next_to(arrow, LEFT, buff=0.2)

        self.play(GrowArrow(arrow), Write(relevant))

        self.wait(2)

        # Store for cleanup
        self.calc_elements = VGroup(
            ens_calc, ens_box, time_calc, time_box, arrow, relevant
        )

    def visual_comparison(self):
        """Visual showing ensemble vs time"""

        self.play(
            FadeOut(self.game_recap),
            FadeOut(self.calc_elements)
        )

        # Two panels
        ens_panel = Rectangle(
            width=5.5, height=4, color=PURPLE_C, stroke_width=2
        ).shift(LEFT*3.5 + DOWN*0.5)

        time_panel = Rectangle(
            width=5.5, height=4, color=GREEN_C, stroke_width=2
        ).shift(RIGHT*3.5 + DOWN*0.5)

        ens_title = Text("Ensemble: 1000 parallel yous", font_size=22, color=PURPLE_C)
        ens_title.next_to(ens_panel, UP, buff=0.2)

        time_title = Text("Time: 1 you, 1000 rounds", font_size=22, color=GREEN_C)
        time_title.next_to(time_panel, UP, buff=0.2)

        self.play(
            Create(ens_panel), Create(time_panel),
            Write(ens_title), Write(time_title)
        )

        # Ensemble: show distribution spreading
        np.random.seed(42)
        n_ens = 30
        ens_dots = VGroup()

        ens_center = ens_panel.get_center()
        for i in range(n_ens):
            wealth = 1.0
            for _ in range(100):
                if np.random.random() < 0.5:
                    wealth *= 1.5
                else:
                    wealth *= 0.6

            # Position based on log wealth
            log_w = np.log10(max(wealth, 0.001))
            y = ens_center[1] + np.clip(log_w, -1.5, 1.5)
            x = ens_center[0] + (i % 10 - 4.5) * 0.4

            color = GREEN_C if wealth > 1 else RED_C
            dot = Dot(point=np.array([x, y, 0]), color=color, radius=0.08)
            ens_dots.add(dot)

        self.play(LaggedStart(*[GrowFromCenter(d) for d in ens_dots], lag_ratio=0.02))

        # Average line
        avg_line = Line(
            ens_panel.get_left() + RIGHT*0.2 + UP*0.3,
            ens_panel.get_right() + LEFT*0.2 + UP*0.3,
            color=YELLOW_C, stroke_width=2
        )
        avg_label = Text("Mean (above start!)", font_size=16, color=YELLOW_C)
        avg_label.next_to(avg_line, UP, buff=0.1)

        self.play(Create(avg_line), Write(avg_label))

        # Time: show single trajectory
        time_center = time_panel.get_center()

        wealth_path = [1.0]
        np.random.seed(7)  # Choose seed that shows decline
        for _ in range(100):
            if np.random.random() < 0.5:
                wealth_path.append(wealth_path[-1] * 1.5)
            else:
                wealth_path.append(wealth_path[-1] * 0.6)

        path_points = []
        for i, w in enumerate(wealth_path):
            x = time_center[0] - 2.5 + (i / 100) * 5
            log_w = np.log10(max(w, 0.001))
            y = time_center[1] + np.clip(log_w, -1.5, 1.5)
            path_points.append(np.array([x, y, 0]))

        path = VMobject(color=YELLOW_C, stroke_width=2)
        path.set_points_smoothly(path_points)

        start_line = Line(
            time_panel.get_left() + RIGHT*0.2,
            time_panel.get_right() + LEFT*0.2,
            color=WHITE, stroke_width=1, stroke_opacity=0.5
        )
        start_label = Text("Starting wealth", font_size=14, color=WHITE)
        start_label.next_to(start_line, RIGHT, buff=0.1)

        self.play(Create(start_line), Write(start_label))
        self.play(Create(path), run_time=3)

        # End labels
        final_wealth = wealth_path[-1]
        end_label = Text(f"Final: ${final_wealth*100:.0f}", font_size=18, color=RED_C)
        end_label.move_to(path_points[-1] + UP*0.3)
        self.play(Write(end_label))

        self.wait(2)

        # Store
        self.visual_elements = VGroup(
            ens_panel, time_panel, ens_title, time_title,
            ens_dots, avg_line, avg_label, path, start_line, start_label, end_label
        )

    def resolution(self):
        """Show the resolution"""

        self.play(FadeOut(self.visual_elements))

        resolution_box = RoundedRectangle(
            width=12, height=4.5, corner_radius=0.3,
            color=BLUE_C, fill_opacity=0.15, stroke_width=3
        )

        resolution_text = VGroup(
            Text("The Resolution", font_size=36, color=BLUE_C),
            Text("", font_size=10),
            Text("The expected value (+5%) describes parallel universes.", font_size=26),
            Text("But you live in ONE universe, sequentially through time.", font_size=26),
            Text("", font_size=10),
            Text("The game is NON-ERGODIC because:", font_size=26, color=YELLOW_C),
            Text("Time average ≠ Ensemble average", font_size=28, color=RED_C),
            Text("", font_size=10),
            Text("Your typical experience: lose ~5% per round", font_size=26, color=RED_B),
        ).arrange(DOWN, buff=0.2)
        resolution_text.move_to(resolution_box)

        self.play(Create(resolution_box), Write(resolution_text), run_time=3)

        self.wait(3)


# ═══════════════════════════════════════════════════════════════════════════════
# SCENE 6: DEEPER IMPLICATIONS
# ═══════════════════════════════════════════════════════════════════════════════

class Scene06_DeeperImplications(Scene):
    """
    NARRATIVE:
    "This isn't just about gambling. Ergodicity has profound implications.

    - Statistical mechanics assumes ergodicity - that's why it works
    - Economics often ignores non-ergodicity - explaining many paradoxes
    - The Kelly criterion emerges naturally from ergodic thinking
    - Risk management is fundamentally about managing non-ergodicity"
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        title = Text("Why This Matters", font_size=48, color=BLUE_C)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title))

        # Areas of impact
        self.show_applications()

        # Kelly criterion
        self.show_kelly()

        # Final message
        self.final_message()

    def show_applications(self):
        """Show areas where ergodicity matters"""

        areas = VGroup(
            self.create_area_card(
                "Physics",
                "Statistical mechanics works\nbecause gas molecules ARE ergodic",
                GREEN_C
            ),
            self.create_area_card(
                "Economics",
                "Many 'paradoxes' arise from\nassuming ergodicity when absent",
                RED_C
            ),
            self.create_area_card(
                "Finance",
                "Risk management is about\nsurviving non-ergodicity",
                GOLD_C
            ),
            self.create_area_card(
                "Evolution",
                "Survival requires time-average\nthinking, not expectation",
                PURPLE_C
            ),
        )

        areas.arrange_in_grid(rows=2, cols=2, buff=0.5)
        areas.next_to(self.mobjects[-1], DOWN, buff=0.8)

        for area in areas:
            self.play(FadeIn(area, scale=0.9), run_time=0.8)

        self.wait(2)

        # Clear
        self.play(FadeOut(areas))

    def create_area_card(self, title, description, color):
        """Create an application area card"""
        card = RoundedRectangle(
            width=5, height=2.5, corner_radius=0.2,
            color=color, fill_opacity=0.15, stroke_width=2
        )

        title_text = Text(title, font_size=28, color=color)
        title_text.move_to(card.get_top() + DOWN*0.4)

        desc_text = Text(description, font_size=18, color=WHITE)
        desc_text.move_to(card.get_center() + DOWN*0.2)

        return VGroup(card, title_text, desc_text)

    def show_kelly(self):
        """Show the Kelly criterion as optimal response to non-ergodicity"""

        kelly_title = Text("The Kelly Criterion", font_size=38, color=GOLD_C)
        kelly_title.shift(UP*2.5)

        subtitle = Text("The optimal response to non-ergodicity", font_size=26, color=GOLD_B)
        subtitle.next_to(kelly_title, DOWN, buff=0.2)

        self.play(Write(kelly_title), Write(subtitle))

        # The formula
        kelly_box = RoundedRectangle(
            width=10, height=3, corner_radius=0.2,
            color=GOLD_C, fill_opacity=0.1, stroke_width=2
        ).shift(DOWN*0.5)

        kelly_content = VGroup(
            Text("Don't bet everything. Bet the Kelly fraction:", font_size=24),
            MathTex(
                r"f^* = \frac{p \cdot b - q}{b}",
                font_size=40, color=GOLD_C
            ),
            MathTex(
                r"\text{where } p = P(\text{win}), \, q = 1-p, \, b = \text{odds}",
                font_size=24, color=GOLD_B
            )
        ).arrange(DOWN, buff=0.3)
        kelly_content.move_to(kelly_box)

        self.play(Create(kelly_box), Write(kelly_content))

        # For our game
        our_game = VGroup(
            Text("For our coin flip game:", font_size=24, color=YELLOW_C),
            MathTex(r"f^* = \frac{0.5 \times 1.5 - 0.5}{1.5} = 0.167", font_size=28),
            Text("Bet only 16.7% of wealth each round!", font_size=24, color=GREEN_C)
        ).arrange(DOWN, buff=0.2)
        our_game.next_to(kelly_box, DOWN, buff=0.5)

        self.play(Write(our_game))

        self.wait(2)

        # Clear
        self.play(FadeOut(VGroup(kelly_title, subtitle, kelly_box, kelly_content, our_game)))

    def final_message(self):
        """Deliver the final message"""

        final_box = RoundedRectangle(
            width=12, height=5, corner_radius=0.3,
            color=BLUE_C, fill_opacity=0.1, stroke_width=3
        )

        final_content = VGroup(
            Text("The Lesson", font_size=42, color=BLUE_C),
            Text("", font_size=15),
            Text("When you hear an expected value or average,", font_size=28),
            Text("ask yourself:", font_size=28, color=YELLOW_C),
            Text("", font_size=10),
            Text("\"Is this the average I'll actually experience?\"", font_size=32, color=YELLOW_C),
            Text("\"Or the average across parallel universes?\"", font_size=32, color=YELLOW_C),
            Text("", font_size=15),
            Text("That distinction is ERGODICITY.", font_size=32, color=TEAL_C),
        ).arrange(DOWN, buff=0.15)
        final_content.move_to(final_box)

        self.play(Create(final_box), run_time=0.5)
        self.play(Write(final_content), run_time=4)

        self.wait(3)


# ═══════════════════════════════════════════════════════════════════════════════
# SCENE 7: CREDITS AND CLOSING
# ═══════════════════════════════════════════════════════════════════════════════

class Scene07_Closing(Scene):
    """Final credits and closing"""

    def construct(self):
        self.camera.background_color = BG_COLOR

        # Ergodicity text
        ergodicity = Text("ERGODICITY", font_size=72, color=BLUE_C)
        self.play(Write(ergodicity), run_time=2)

        self.play(
            ergodicity.animate.scale(0.5).to_edge(UP, buff=1),
            run_time=1
        )

        # Key takeaways
        takeaways = VGroup(
            Text("Key Takeaways:", font_size=36, color=YELLOW_C),
            Text("", font_size=10),
            Text("• Time average ≠ Ensemble average (in general)", font_size=26),
            Text("• Systems where they're equal are ERGODIC", font_size=26),
            Text("• Multiplicative dynamics are typically non-ergodic", font_size=26),
            Text("• Expected value can mislead in non-ergodic systems", font_size=26),
            Text("• Your life is ONE trajectory, not an average!", font_size=26, color=TEAL_C),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        takeaways.shift(DOWN*0.5)

        self.play(Write(takeaways), run_time=4)

        self.wait(2)

        # References
        refs = VGroup(
            Text("Further Reading:", font_size=24, color=BLUE_B),
            Text("• Ole Peters - Ergodicity Economics", font_size=20),
            Text("• LML Research - www.lml.org.uk", font_size=20),
            Text("• Birkhoff (1931) - Proof of the Ergodic Theorem", font_size=20),
        ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        refs.to_edge(DOWN, buff=0.5)

        self.play(FadeIn(refs))

        self.wait(3)


# ═══════════════════════════════════════════════════════════════════════════════
# BONUS: Phase Space Animation
# ═══════════════════════════════════════════════════════════════════════════════

class BonusPhaseSpace(Scene):
    """
    Beautiful visualization of ergodic vs non-ergodic in phase space
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        title = Text("Phase Space: Ergodic vs Non-Ergodic", font_size=42, color=BLUE_C)
        title.to_edge(UP, buff=0.4)
        self.play(Write(title))

        # Create two phase space views
        axes_left = Axes(
            x_range=[-2, 2, 0.5],
            y_range=[-2, 2, 0.5],
            x_length=5,
            y_length=5,
            axis_config={"color": GREEN_C, "include_tip": False},
        ).shift(LEFT*3.5 + DOWN*0.3)

        axes_right = Axes(
            x_range=[-2, 2, 0.5],
            y_range=[-2, 2, 0.5],
            x_length=5,
            y_length=5,
            axis_config={"color": RED_C, "include_tip": False},
        ).shift(RIGHT*3.5 + DOWN*0.3)

        label_left = Text("Ergodic", font_size=28, color=GREEN_C)
        label_left.next_to(axes_left, UP, buff=0.2)

        label_right = Text("Non-Ergodic", font_size=28, color=RED_C)
        label_right.next_to(axes_right, UP, buff=0.2)

        self.play(
            Create(axes_left), Create(axes_right),
            Write(label_left), Write(label_right)
        )

        # Ergodic trajectory - fills the space
        t = np.linspace(0, 20*np.pi, 1000)
        ergodic_points = [
            axes_left.c2p(
                1.5*np.sin(ti) + 0.4*np.sin(7*ti + 0.5),
                1.5*np.cos(ti) + 0.4*np.cos(11*ti)
            ) for ti in t
        ]

        ergodic_traj = VMobject(color=GREEN_C, stroke_width=1.5, stroke_opacity=0.7)
        ergodic_traj.set_points_smoothly(ergodic_points)

        # Non-ergodic - confined trajectories (multiple separate orbits)
        non_ergodic_trajs = VGroup()

        for r, color in [(0.5, RED_B), (1.0, RED_C), (1.5, RED_D)]:
            t = np.linspace(0, 2*np.pi, 100)
            points = [axes_right.c2p(r*np.cos(ti), r*np.sin(ti)) for ti in t]
            traj = VMobject(color=color, stroke_width=2)
            traj.set_points_smoothly(points + [points[0]])
            non_ergodic_trajs.add(traj)

        # Animate both
        self.play(
            Create(ergodic_traj),
            LaggedStart(*[Create(t) for t in non_ergodic_trajs], lag_ratio=0.3),
            run_time=5
        )

        # Annotations
        erg_note = Text(
            "Visits ALL regions\n(time avg = space avg)",
            font_size=18, color=GREEN_B
        )
        erg_note.next_to(axes_left, DOWN, buff=0.3)

        non_erg_note = Text(
            "Confined to rings\n(different trajectories,\ndifferent averages)",
            font_size=18, color=RED_B
        )
        non_erg_note.next_to(axes_right, DOWN, buff=0.3)

        self.play(Write(erg_note), Write(non_erg_note))

        self.wait(3)


# ═══════════════════════════════════════════════════════════════════════════════
# FULL VIDEO: Combine all scenes
# ═══════════════════════════════════════════════════════════════════════════════

class FullErgodicityVideo(Scene):
    """
    This would combine all scenes into one continuous video.
    For rendering, it's better to render scenes separately and combine.
    """

    def construct(self):
        # This is a placeholder - in practice, render each scene separately
        # and use video editing software to combine them.

        text = Text(
            "Render each Scene class separately,\nthen combine with video editor",
            font_size=32
        )
        self.add(text)
        self.wait(2)


# ═══════════════════════════════════════════════════════════════════════════════
# RENDER INSTRUCTIONS
# ═══════════════════════════════════════════════════════════════════════════════

"""
To render individual scenes:

# Preview (low quality, fast)
manim -pql ergodicity_video.py Scene01_TheHook

# Production quality
manim -pqh ergodicity_video.py Scene01_TheHook

# All scenes at high quality
manim -qh ergodicity_video.py Scene01_TheHook Scene02_TwoAverages Scene03_ErgodicVsNonErgodic Scene04_FormalMath Scene05_CoinFlipExplained Scene06_DeeperImplications Scene07_Closing BonusPhaseSpace

# 4K quality
manim -qk ergodicity_video.py Scene01_TheHook

Recommended render order:
1. Scene01_TheHook - The hook (paradox)
2. Scene02_TwoAverages - Time vs ensemble
3. Scene03_ErgodicVsNonErgodic - Examples
4. Scene04_FormalMath - Mathematical beauty
5. Scene05_CoinFlipExplained - Resolution
6. Scene06_DeeperImplications - Why it matters
7. Scene07_Closing - Takeaways
8. BonusPhaseSpace - Beautiful visualization

Total estimated runtime: ~20-25 minutes
"""
