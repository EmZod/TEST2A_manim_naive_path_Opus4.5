"""
PREMIUM SCENES: Enhanced Visual Elements for Ergodicity Video
These scenes add extra polish, beautiful transitions, and stunning visualizations.
"""

from manim import *
import numpy as np

# Colors
BG_COLOR = "#1a1a2e"
BLUE_C = "#58C4DD"
BLUE_D = "#29ABCA"
GREEN_C = "#83C167"
YELLOW_C = "#FFFF00"
RED_C = "#FC6255"
GOLD_C = "#F0AC5F"
PURPLE_C = "#9A72AC"
TEAL_C = "#5CD0B3"


class PremiumIntro(Scene):
    """
    Stunning intro with particle systems and emergent text
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        # Create particle field
        particles = self.create_particle_field(100)
        self.add(particles)

        # Animate particles converging
        self.play(
            *[p.animate.move_to(ORIGIN + np.random.randn(3)*0.5) for p in particles],
            run_time=2,
            rate_func=smooth
        )

        # Form the word ERGODICITY
        title = Text("ERGODICITY", font_size=72, color=BLUE_C, weight=BOLD)

        # Particles explode outward while title appears
        self.play(
            *[p.animate.move_to(p.get_center() + np.random.randn(3)*5) for p in particles],
            Write(title),
            run_time=2.5
        )

        self.play(FadeOut(particles))

        # Subtitle with elegant fade
        subtitle = Text(
            "The Hidden Assumption That Shapes Reality",
            font_size=32,
            color=TEAL_C
        )
        subtitle.next_to(title, DOWN, buff=0.5)

        self.play(FadeIn(subtitle, shift=UP*0.3))

        self.wait(1)

        # Elegant transition - title moves up
        self.play(
            title.animate.scale(0.6).to_edge(UP, buff=0.5),
            FadeOut(subtitle),
            run_time=1.5
        )

        # The hook question
        hook = Text(
            "What if the average doesn't apply to you?",
            font_size=36,
            color=YELLOW_C
        )
        self.play(Write(hook))

        self.wait(2)

    def create_particle_field(self, n):
        particles = VGroup()
        for _ in range(n):
            p = Dot(
                point=np.array([
                    np.random.uniform(-7, 7),
                    np.random.uniform(-4, 4),
                    0
                ]),
                color=random_bright_color(),
                radius=0.03 + np.random.random()*0.04
            )
            p.set_opacity(0.6 + np.random.random()*0.4)
            particles.add(p)
        return particles


class BeautifulWealthDynamics(Scene):
    """
    Stunning visualization of wealth trajectories diverging
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        title = Text("The Divergence of Fortunes", font_size=42, color=BLUE_C)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title))

        # Create beautiful axes
        axes = Axes(
            x_range=[0, 100, 10],
            y_range=[-3, 3, 1],  # Log scale representation
            x_length=11,
            y_length=6,
            axis_config={
                "color": BLUE_D,
                "include_tip": True,
                "tip_width": 0.2,
                "tip_height": 0.2,
            },
        ).shift(DOWN*0.3)

        # Labels
        x_label = Text("Time (rounds)", font_size=22, color=BLUE_D)
        x_label.next_to(axes.x_axis, DOWN, buff=0.3)

        y_label = Text("log₁₀(Wealth)", font_size=22, color=BLUE_D)
        y_label.next_to(axes.y_axis, LEFT, buff=0.3).rotate(90*DEGREES)

        self.play(Create(axes), Write(x_label), Write(y_label))

        # Starting line
        start_line = DashedLine(
            axes.c2p(0, 0), axes.c2p(100, 0),
            color=WHITE, stroke_width=1, dash_length=0.1
        )
        start_label = Text("Starting wealth", font_size=16, color=WHITE)
        start_label.next_to(start_line, RIGHT, buff=0.2).shift(UP*0.2)

        self.play(Create(start_line), Write(start_label))

        # Generate and animate wealth trajectories
        np.random.seed(42)
        n_trajectories = 30
        n_rounds = 100

        trajectories = []
        final_wealths = []

        for i in range(n_trajectories):
            wealth = [1.0]
            for _ in range(n_rounds):
                if np.random.random() < 0.5:
                    wealth.append(wealth[-1] * 1.5)
                else:
                    wealth.append(wealth[-1] * 0.6)
            trajectories.append(wealth)
            final_wealths.append(wealth[-1])

        # Sort by final wealth for visual effect
        sorted_indices = np.argsort(final_wealths)[::-1]

        # Create trajectory lines
        traj_lines = VGroup()

        for idx in sorted_indices:
            traj = trajectories[idx]
            final = traj[-1]

            # Color gradient based on outcome
            if final > 10:
                color = GREEN_C
            elif final > 1:
                color = YELLOW_C
            elif final > 0.1:
                color = GOLD_C
            else:
                color = RED_C

            points = []
            for t in range(len(traj)):
                log_w = np.log10(max(traj[t], 0.001))
                log_w = np.clip(log_w, -3, 3)
                points.append(axes.c2p(t, log_w))

            line = VMobject(color=color, stroke_width=1.5, stroke_opacity=0.7)
            line.set_points_smoothly(points)
            traj_lines.add(line)

        # Animate trajectories appearing with lag
        self.play(
            LaggedStart(*[Create(line) for line in traj_lines], lag_ratio=0.05),
            run_time=5
        )

        # Highlight the spread
        spread_annotation = VGroup(
            Text("Same game", font_size=20, color=WHITE),
            Text("Same probabilities", font_size=20, color=WHITE),
            Text("Wildly different outcomes", font_size=20, color=RED_C),
        ).arrange(DOWN, buff=0.2)
        spread_annotation.to_corner(UR, buff=0.5)

        self.play(Write(spread_annotation))

        # Show the median (typical experience) vs mean
        median_wealth = np.median(final_wealths)
        mean_wealth = np.mean(final_wealths)

        median_line = DashedLine(
            axes.c2p(95, np.log10(max(median_wealth, 0.001))),
            axes.c2p(100, np.log10(max(median_wealth, 0.001))),
            color=PURPLE_C, stroke_width=3
        )
        median_label = Text(f"Median: ${median_wealth*100:.0f}", font_size=16, color=PURPLE_C)
        median_label.next_to(median_line, RIGHT, buff=0.1)

        mean_y = min(np.log10(mean_wealth), 2.8)
        mean_line = DashedLine(
            axes.c2p(95, mean_y),
            axes.c2p(100, mean_y),
            color=GREEN_C, stroke_width=3
        )
        mean_label = Text(f"Mean: ${mean_wealth*100:.0f}", font_size=16, color=GREEN_C)
        mean_label.next_to(mean_line, RIGHT, buff=0.1)

        self.play(
            Create(median_line), Write(median_label),
            Create(mean_line), Write(mean_label)
        )

        # The key insight
        insight_box = RoundedRectangle(
            width=8, height=1.5, corner_radius=0.2,
            color=YELLOW_C, fill_opacity=0.2, stroke_width=2
        ).to_edge(DOWN, buff=0.3)

        insight = Text(
            "The mean is inflated by rare winners.\nThe median shows what YOU will likely experience.",
            font_size=22, color=YELLOW_C
        )
        insight.move_to(insight_box)

        self.play(Create(insight_box), Write(insight))

        self.wait(3)


class MathematicalBeauty(Scene):
    """
    Beautiful visualization of the Birkhoff ergodic theorem
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        title = Text("The Birkhoff Ergodic Theorem", font_size=42, color=GOLD_C)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title))

        year = Text("(1931)", font_size=24, color=GOLD_C)
        year.next_to(title, RIGHT, buff=0.3)
        self.play(FadeIn(year))

        # The beautiful theorem statement
        theorem = MathTex(
            r"\lim_{n \to \infty}",
            r"\frac{1}{n}",
            r"\sum_{k=0}^{n-1}",
            r"f(T^k x)",
            r"=",
            r"\int_\Omega f \, d\mu",
            font_size=48
        )
        theorem[0].set_color(BLUE_C)  # limit
        theorem[1].set_color(YELLOW_C)  # 1/n
        theorem[2].set_color(TEAL_C)  # sum
        theorem[3].set_color(GREEN_C)  # f(T^k x)
        theorem[5].set_color(PURPLE_C)  # integral

        theorem.shift(UP*0.5)

        # Animate each part with explanation
        self.play(Write(theorem[0]), run_time=0.8)

        limit_note = Text("As time goes to infinity...", font_size=20, color=BLUE_C)
        limit_note.next_to(theorem, DOWN, buff=0.8)
        self.play(FadeIn(limit_note))
        self.wait(0.5)
        self.play(FadeOut(limit_note))

        self.play(Write(theorem[1:4]), run_time=1.5)

        time_note = Text("The time average of observations", font_size=20, color=GREEN_C)
        time_note.next_to(theorem, DOWN, buff=0.8)
        self.play(FadeIn(time_note))
        self.wait(0.5)
        self.play(FadeOut(time_note))

        self.play(Write(theorem[4]), run_time=0.5)

        self.play(Write(theorem[5]), run_time=1)

        space_note = Text("Equals the space (ensemble) average", font_size=20, color=PURPLE_C)
        space_note.next_to(theorem, DOWN, buff=0.8)
        self.play(FadeIn(space_note))
        self.wait(0.5)
        self.play(FadeOut(space_note))

        # Box the theorem
        theorem_box = SurroundingRectangle(
            theorem, color=GOLD_C, buff=0.3, stroke_width=3
        )
        self.play(Create(theorem_box))

        # Visual representation
        self.play(
            VGroup(theorem, theorem_box).animate.shift(UP*1),
            run_time=1
        )

        # Create visual showing convergence
        visual_title = Text("Visual Intuition", font_size=28, color=WHITE)
        visual_title.shift(DOWN*0.5)
        self.play(Write(visual_title))

        # Left: time average building up
        time_vis = self.create_time_average_visual()
        time_vis.scale(0.8).shift(LEFT*3.5 + DOWN*2)

        # Right: space average
        space_vis = self.create_space_average_visual()
        space_vis.scale(0.8).shift(RIGHT*3.5 + DOWN*2)

        # Arrow showing equality
        equals = MathTex(r"\rightarrow", font_size=48, color=YELLOW_C)
        equals.shift(DOWN*2)

        self.play(
            FadeIn(time_vis),
            FadeIn(space_vis),
            Write(equals)
        )

        time_label = Text("Time Average", font_size=20, color=GREEN_C)
        time_label.next_to(time_vis, DOWN, buff=0.2)

        space_label = Text("Space Average", font_size=20, color=PURPLE_C)
        space_label.next_to(space_vis, DOWN, buff=0.2)

        self.play(Write(time_label), Write(space_label))

        self.wait(3)

    def create_time_average_visual(self):
        """Create a visual showing time average accumulation"""
        vis = VGroup()

        # A single dot traversing
        circle = Circle(radius=1.2, color=GREEN_C, stroke_width=2)
        vis.add(circle)

        # Trace showing path
        t = np.linspace(0, 4*np.pi, 100)
        points = [
            np.array([
                1.0*np.cos(ti) + 0.2*np.sin(5*ti),
                1.0*np.sin(ti) + 0.2*np.cos(7*ti),
                0
            ]) for ti in t
        ]
        trace = VMobject(color=GREEN_C, stroke_width=1.5, stroke_opacity=0.6)
        trace.set_points_smoothly(points)
        vis.add(trace)

        # Current position
        dot = Dot(color=YELLOW_C, radius=0.1)
        dot.move_to(points[-1])
        vis.add(dot)

        return vis

    def create_space_average_visual(self):
        """Create a visual showing space average"""
        vis = VGroup()

        # Many dots distributed
        circle = Circle(radius=1.2, color=PURPLE_C, stroke_width=2)
        vis.add(circle)

        np.random.seed(123)
        for _ in range(30):
            r = np.sqrt(np.random.random()) * 1.1
            theta = np.random.random() * 2 * np.pi
            dot = Dot(
                point=np.array([r*np.cos(theta), r*np.sin(theta), 0]),
                color=PURPLE_C,
                radius=0.06
            )
            vis.add(dot)

        return vis


class ElegantConclusion(Scene):
    """
    Beautiful conclusion with key takeaways
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        # Elegant title reveal
        title = Text("ERGODICITY", font_size=64, color=BLUE_C)
        self.play(Write(title), run_time=2)

        self.play(title.animate.to_edge(UP, buff=0.8))

        # Key insight with beautiful animation
        insight_lines = [
            ("Time Average", GREEN_C, "Your actual experience over time"),
            ("≠", YELLOW_C, "does NOT always equal"),
            ("Ensemble Average", PURPLE_C, "The average across parallel possibilities"),
        ]

        insight_group = VGroup()
        for text, color, subtext in insight_lines:
            main = Text(text, font_size=36, color=color)
            sub = Text(subtext, font_size=18, color=color)
            sub.set_opacity(0.7)
            sub.next_to(main, DOWN, buff=0.1)
            group = VGroup(main, sub)
            insight_group.add(group)

        insight_group.arrange(DOWN, buff=0.5)
        insight_group.shift(UP*0.3)

        for group in insight_group:
            self.play(FadeIn(group, shift=UP*0.3), run_time=0.8)
            self.wait(0.3)

        self.wait(1)

        # Move up and show implications
        self.play(insight_group.animate.scale(0.7).shift(UP*1))

        # Three columns of implications
        implications = VGroup(
            self.create_implication_card(
                "In Ergodic Systems",
                "What happens to the average\nhappens to everyone\n(given enough time)",
                GREEN_C
            ),
            self.create_implication_card(
                "In Non-Ergodic Systems",
                "Your path may NEVER\nresemble the average\n(like wealth accumulation)",
                RED_C
            ),
            self.create_implication_card(
                "The Wisdom",
                "When making decisions,\nask: which average\napplies to ME?",
                YELLOW_C
            ),
        )

        implications.arrange(RIGHT, buff=0.4)
        implications.shift(DOWN*1.2)

        for card in implications:
            self.play(FadeIn(card, scale=0.9), run_time=0.7)

        self.wait(2)

        # Final fade to black with message
        final_message = Text(
            "The average doesn't live anyone's life.\nYou live yours.",
            font_size=32,
            color=TEAL_C
        )
        final_message.to_edge(DOWN, buff=0.5)

        self.play(Write(final_message), run_time=2)

        self.wait(3)

    def create_implication_card(self, title_text, body_text, color):
        card = RoundedRectangle(
            width=4, height=3, corner_radius=0.2,
            color=color, fill_opacity=0.15, stroke_width=2
        )

        title = Text(title_text, font_size=20, color=color)
        title.move_to(card.get_top() + DOWN*0.4)

        body = Text(body_text, font_size=16, color=WHITE, line_spacing=1.3)
        body.move_to(card.get_center() + DOWN*0.2)

        return VGroup(card, title, body)


class InteractiveWealth(Scene):
    """
    Shows interactive-style wealth comparison
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        title = Text("Your Wealth vs 'Expected' Wealth", font_size=38, color=BLUE_C)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title))

        # Create two wealth trackers
        you_label = Text("YOUR Wealth (one path)", font_size=24, color=YELLOW_C)
        you_label.shift(LEFT*3.5 + UP*1.5)

        expected_label = Text("Expected Wealth (average)", font_size=24, color=GREEN_C)
        expected_label.shift(RIGHT*3.5 + UP*1.5)

        self.play(Write(you_label), Write(expected_label))

        # Your wealth number
        you_wealth = DecimalNumber(
            100,
            num_decimal_places=0,
            font_size=48,
            color=YELLOW_C
        )
        you_wealth.shift(LEFT*3.5 + UP*0.5)

        you_dollar = Text("$", font_size=48, color=YELLOW_C)
        you_dollar.next_to(you_wealth, LEFT, buff=0.1)

        # Expected wealth number
        exp_wealth = DecimalNumber(
            100,
            num_decimal_places=0,
            font_size=48,
            color=GREEN_C
        )
        exp_wealth.shift(RIGHT*3.5 + UP*0.5)

        exp_dollar = Text("$", font_size=48, color=GREEN_C)
        exp_dollar.next_to(exp_wealth, LEFT, buff=0.1)

        self.play(
            FadeIn(you_wealth), FadeIn(you_dollar),
            FadeIn(exp_wealth), FadeIn(exp_dollar)
        )

        # Round counter
        round_counter = Text("Round: 0", font_size=28, color=WHITE)
        round_counter.to_edge(DOWN, buff=1)
        self.play(FadeIn(round_counter))

        # Simulate rounds
        np.random.seed(7)
        your_val = 100.0
        exp_val = 100.0

        for round_num in range(1, 21):
            # Update round counter
            new_counter = Text(f"Round: {round_num}", font_size=28, color=WHITE)
            new_counter.to_edge(DOWN, buff=1)

            # Your random outcome
            if np.random.random() < 0.5:
                outcome = "HEADS +50%"
                outcome_color = GREEN_C
                your_val *= 1.5
            else:
                outcome = "TAILS -40%"
                outcome_color = RED_C
                your_val *= 0.6

            # Expected always grows by 5%
            exp_val *= 1.05

            # Show outcome
            outcome_text = Text(outcome, font_size=32, color=outcome_color)
            outcome_text.move_to(ORIGIN)

            self.play(
                FadeIn(outcome_text, scale=1.5),
                Transform(round_counter, new_counter),
                run_time=0.3
            )

            # Update numbers
            self.play(
                you_wealth.animate.set_value(your_val),
                exp_wealth.animate.set_value(exp_val),
                FadeOut(outcome_text),
                run_time=0.4
            )

            # Change color if below starting
            if your_val < 100:
                you_wealth.set_color(RED_C)
                you_dollar.set_color(RED_C)

        # Final comparison
        comparison = VGroup(
            Text(f"Your final: ${your_val:.0f}", font_size=28, color=YELLOW_C if your_val >= 100 else RED_C),
            Text(f"'Expected' final: ${exp_val:.0f}", font_size=28, color=GREEN_C),
            Text("", font_size=10),
            Text(f"Difference: ${exp_val - your_val:.0f}", font_size=28, color=RED_C),
        ).arrange(DOWN, buff=0.3)
        comparison.shift(DOWN*0.5)

        self.play(FadeIn(comparison))

        # Message
        message = Text(
            "The 'expected' value isn't YOUR expectation!",
            font_size=28, color=PURPLE_C
        )
        message.next_to(comparison, DOWN, buff=0.5)

        self.play(Write(message))

        self.wait(3)


class GasVsWealth(Scene):
    """
    Side-by-side comparison of ergodic gas vs non-ergodic wealth
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        title = Text("Ergodic vs Non-Ergodic", font_size=42, color=BLUE_C)
        title.to_edge(UP, buff=0.4)
        self.play(Write(title))

        # Two boxes
        left_box = Rectangle(
            width=5.5, height=5, color=GREEN_C, stroke_width=3
        ).shift(LEFT*3.5 + DOWN*0.3)

        right_box = Rectangle(
            width=5.5, height=5, color=RED_C, stroke_width=3
        ).shift(RIGHT*3.5 + DOWN*0.3)

        left_label = Text("Gas Molecules (Ergodic)", font_size=22, color=GREEN_C)
        left_label.next_to(left_box, UP, buff=0.2)

        right_label = Text("Wealth Dynamics (Non-Ergodic)", font_size=22, color=RED_C)
        right_label.next_to(right_box, UP, buff=0.2)

        self.play(
            Create(left_box), Create(right_box),
            Write(left_label), Write(right_label)
        )

        # Gas molecules - particles bouncing
        gas_particles = VGroup()
        left_center = left_box.get_center()

        np.random.seed(42)
        for _ in range(15):
            x = left_center[0] + np.random.uniform(-2.5, 2.5)
            y = left_center[1] + np.random.uniform(-2.2, 2.2)
            particle = Dot(
                point=np.array([x, y, 0]),
                color=GREEN_C,
                radius=0.12
            )
            gas_particles.add(particle)

        # Wealth particles - start together, diverge
        wealth_particles = VGroup()
        right_center = right_box.get_center()

        for i in range(15):
            particle = Dot(
                point=right_center + UP*2,  # Start at top
                color=YELLOW_C,
                radius=0.12
            )
            wealth_particles.add(particle)

        self.play(
            LaggedStart(*[GrowFromCenter(p) for p in gas_particles], lag_ratio=0.05),
            LaggedStart(*[GrowFromCenter(p) for p in wealth_particles], lag_ratio=0.05),
        )

        # Animate gas bouncing around (simplified)
        gas_anims = []
        for particle in gas_particles:
            target = left_center + np.array([
                np.random.uniform(-2.3, 2.3),
                np.random.uniform(-2, 2),
                0
            ])
            gas_anims.append(particle.animate.move_to(target))

        # Animate wealth diverging
        np.random.seed(123)
        wealth_final_positions = []
        for i in range(15):
            # Simulate wealth
            w = 1.0
            for _ in range(50):
                if np.random.random() < 0.5:
                    w *= 1.5
                else:
                    w *= 0.6

            # Position based on final wealth (log scale on y-axis)
            log_w = np.log10(max(w, 0.001))
            y = right_center[1] + np.clip(log_w, -2, 2)
            x = right_center[0] + (i % 5 - 2) * 0.8
            wealth_final_positions.append(np.array([x, y, 0]))

        wealth_anims = [
            particle.animate.move_to(pos)
            for particle, pos in zip(wealth_particles, wealth_final_positions)
        ]

        # Color wealth particles by outcome
        for i, particle in enumerate(wealth_particles):
            if wealth_final_positions[i][1] > right_center[1]:
                particle.set_color(GREEN_C)
            else:
                particle.set_color(RED_C)

        self.play(*gas_anims, *wealth_anims, run_time=3)

        # Annotations
        gas_note = Text(
            "All particles explore\nthe same space\n→ Time avg = Space avg",
            font_size=16, color=GREEN_C, line_spacing=1.2
        )
        gas_note.next_to(left_box, DOWN, buff=0.3)

        wealth_note = Text(
            "Paths diverge forever\nWinners & losers separate\n→ Time avg ≠ Space avg",
            font_size=16, color=RED_C, line_spacing=1.2
        )
        wealth_note.next_to(right_box, DOWN, buff=0.3)

        self.play(Write(gas_note), Write(wealth_note))

        self.wait(3)


# ═══════════════════════════════════════════════════════════════════════════════
# RENDER COMMANDS
# ═══════════════════════════════════════════════════════════════════════════════

"""
# Preview individual premium scenes:
manim -pql premium_scenes.py PremiumIntro
manim -pql premium_scenes.py BeautifulWealthDynamics
manim -pql premium_scenes.py MathematicalBeauty
manim -pql premium_scenes.py ElegantConclusion
manim -pql premium_scenes.py InteractiveWealth
manim -pql premium_scenes.py GasVsWealth

# High quality:
manim -pqh premium_scenes.py BeautifulWealthDynamics
"""
