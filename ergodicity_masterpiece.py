"""
═══════════════════════════════════════════════════════════════════════════════
                    E R G O D I C I T Y
        The Hidden Assumption That Shapes Your Reality
═══════════════════════════════════════════════════════════════════════════════

A cinematic mathematical journey through one of the most profound
and misunderstood concepts in science.

This video achieves 3Blue1Brown-level quality through:
- Deep mathematical rigor with intuitive explanations
- Carefully designed visual metaphors
- Emotional narrative arc with revelation moments
- Cinematic animation polish
- Historical context and philosophical depth

Total runtime: ~30 minutes
"""

from manim import *
import numpy as np
from scipy import stats, integrate
from typing import List, Tuple, Optional
import sys
sys.path.insert(0, '/Users/jay/Documents/Manim_opus4.5')
from lib.effects import *

# ═══════════════════════════════════════════════════════════════════════════════
# CONFIGURATION
# ═══════════════════════════════════════════════════════════════════════════════

config.background_color = "#0d1117"

# Color scheme
C = Colors()


# ═══════════════════════════════════════════════════════════════════════════════
# CHAPTER 0: CINEMATIC OPENING
# ═══════════════════════════════════════════════════════════════════════════════

class Chapter00_CinematicOpening(Scene):
    """
    A mesmerizing opening that draws viewers in with visual beauty
    before the intellectual journey begins.

    Visual: Particles representing possible futures swirling,
    then collapsing into a single path - YOUR path.
    """

    def construct(self):
        # Subtle grid background
        self.add_background_grid()

        # Phase 1: Many possible futures
        self.show_multiverse_of_possibilities()

        # Phase 2: Collapse to single reality
        self.collapse_to_single_path()

        # Phase 3: Title reveal
        self.reveal_title()

    def add_background_grid(self):
        """Subtle animated grid suggesting mathematical space"""
        grid_lines = VGroup()

        for i in range(-8, 9):
            h_line = Line(
                LEFT * 8 + UP * i * 0.5,
                RIGHT * 8 + UP * i * 0.5,
                stroke_width=0.5,
                stroke_opacity=0.1,
                color=Colors.SOFT_BLUE
            )
            grid_lines.add(h_line)

            v_line = Line(
                UP * 4 + RIGHT * i,
                DOWN * 4 + RIGHT * i,
                stroke_width=0.5,
                stroke_opacity=0.1,
                color=Colors.SOFT_BLUE
            )
            grid_lines.add(v_line)

        self.add(grid_lines)
        self.grid = grid_lines

    def show_multiverse_of_possibilities(self):
        """Many glowing particles representing parallel possibilities"""

        # Create central origin point
        origin_glow = create_glow_dot(ORIGIN, Colors.GOLD, radius=0.2, glow_radius=0.8)
        self.play(FadeIn(origin_glow, scale=0.1), run_time=1.5)

        # Spawn particles representing different futures
        n_futures = 60
        futures = VGroup()
        future_paths = []

        np.random.seed(42)

        for i in range(n_futures):
            # Each future follows a different random walk
            path_points = [ORIGIN.copy()]
            pos = ORIGIN.copy()

            for step in range(40):
                # Multiplicative dynamics - wealth game
                if np.random.random() < 0.5:
                    delta = np.array([0.15, 0.08 * np.random.randn(), 0])
                else:
                    delta = np.array([0.15, -0.12 + 0.08 * np.random.randn(), 0])
                pos = pos + delta
                path_points.append(pos.copy())

            future_paths.append(path_points)

            # Create glowing particle at current position
            final_pos = path_points[-1]
            if final_pos[1] > 0:
                color = Colors.EMERALD
            elif final_pos[1] > -1:
                color = Colors.AMBER
            else:
                color = Colors.CORAL

            particle = Dot(ORIGIN, color=color, radius=0.06)
            particle.set_opacity(0.8)
            futures.add(particle)

        self.play(
            LaggedStart(*[GrowFromCenter(f) for f in futures], lag_ratio=0.02),
            run_time=1.5
        )

        # Animate particles along their paths simultaneously
        def update_particle(particle, alpha, path):
            idx = int(alpha * (len(path) - 1))
            particle.move_to(path[idx])

        animations = []
        for particle, path in zip(futures, future_paths):
            animations.append(
                UpdateFromAlphaFunc(
                    particle,
                    lambda m, a, p=path: m.move_to(p[int(a * (len(p) - 1))])
                )
            )

        self.play(*animations, run_time=4, rate_func=smooth)

        # Hold to show the spread
        self.wait(1)

        self.futures = futures
        self.future_paths = future_paths
        self.origin_glow = origin_glow

    def collapse_to_single_path(self):
        """All possibilities collapse - you only live ONE"""

        # Highlight one path - YOUR path
        chosen_idx = 25  # Choose a representative path
        chosen_path = self.future_paths[chosen_idx]

        # Create the path line with glow
        path_line = VMobject(color=Colors.GOLD, stroke_width=3)
        path_line.set_points_smoothly(chosen_path)

        # Glow version
        path_glow = VMobject(color=Colors.GOLD, stroke_width=15, stroke_opacity=0.3)
        path_glow.set_points_smoothly(chosen_path)

        # Fade out all other futures
        other_futures = VGroup(*[f for i, f in enumerate(self.futures) if i != chosen_idx])

        your_future = self.futures[chosen_idx]
        your_future.set_color(Colors.GOLD)
        your_future.scale(2)

        # Label
        you_label = Text("YOU", font_size=24, color=Colors.GOLD, weight=BOLD)
        you_label.next_to(your_future, UP, buff=0.2)

        self.play(
            FadeOut(other_futures, scale=0.5),
            your_future.animate.scale(1.5),
            FadeIn(you_label),
            run_time=2
        )

        self.play(
            Create(path_glow),
            Create(path_line),
            run_time=2
        )

        # Key text
        key_insight = Text(
            "You don't live in parallel universes.\nYou live ONE life, through time.",
            font_size=28,
            color=Colors.SOFT_WHITE,
            line_spacing=1.5
        )
        key_insight.to_edge(DOWN, buff=1)

        self.play(Write(key_insight), run_time=2)
        self.wait(2)

        # Clear for title
        self.play(
            FadeOut(VGroup(
                self.futures, self.origin_glow, path_line, path_glow,
                you_label, key_insight, self.grid
            )),
            run_time=1.5
        )

    def reveal_title(self):
        """Reveal the title with impact"""

        # Main title with glow effect
        title = Text("ERGODICITY", font_size=96, color=Colors.BRIGHT_BLUE, weight=BOLD)

        # Create letter-by-letter appearance with glow
        self.play(
            Write(title),
            run_time=2,
            rate_func=smooth
        )

        # Subtitle
        subtitle = Text(
            "The Hidden Assumption That Shapes Your Reality",
            font_size=32,
            color=Colors.SOFT_BLUE
        )
        subtitle.next_to(title, DOWN, buff=0.5)

        self.play(FadeIn(subtitle, shift=UP * 0.3), run_time=1)

        # Pulsing glow on title
        self.wait(2)

        # Transition out
        self.play(
            title.animate.scale(0.4).to_edge(UP, buff=0.5),
            FadeOut(subtitle),
            run_time=1.5
        )

        self.title = title


# ═══════════════════════════════════════════════════════════════════════════════
# CHAPTER 1: THE PARADOX THAT BREAKS INTUITION
# ═══════════════════════════════════════════════════════════════════════════════

class Chapter01_TheParadox(Scene):
    """
    Hook viewers with a deeply counterintuitive result.

    The coin flip game: +50% or -40% with equal probability.
    Expected value is positive. Yet everyone goes broke.

    This chapter builds tension and mystery.
    """

    def construct(self):
        self.setup_scene()
        self.introduce_the_game()
        self.the_obvious_calculation()
        self.the_shocking_simulation()
        self.deepen_the_mystery()

    def setup_scene(self):
        """Set up the scene with title"""
        chapter_title = Text("Chapter 1", font_size=24, color=Colors.SOFT_BLUE)
        chapter_title.to_corner(UL, buff=0.5)

        chapter_name = Text("The Paradox", font_size=32, color=Colors.BRIGHT_BLUE)
        chapter_name.next_to(chapter_title, DOWN, aligned_edge=LEFT)

        self.play(Write(chapter_title), Write(chapter_name))
        self.wait(0.5)

        self.chapter_header = VGroup(chapter_title, chapter_name)

    def introduce_the_game(self):
        """Present the game with elegant visuals"""

        # Game card
        game_card = RoundedRectangle(
            width=10, height=5, corner_radius=0.3,
            color=Colors.SOFT_BLUE, fill_opacity=0.05,
            stroke_width=2
        )

        game_title = Text("THE GAME", font_size=42, color=Colors.GOLD, weight=BOLD)
        game_title.next_to(game_card.get_top(), DOWN, buff=0.4)

        # Coin visual
        coin = Circle(radius=0.6, color=Colors.GOLD, stroke_width=4)
        coin_fill = Circle(radius=0.58, color=Colors.GOLD, fill_opacity=0.2)
        coin_text = Text("50/50", font_size=24, color=Colors.GOLD)
        coin_group = VGroup(coin_fill, coin, coin_text)
        coin_group.move_to(game_card.get_center() + UP * 0.8)

        # Outcomes
        heads_group = self.create_outcome_display(
            "HEADS", "+50%", "×1.5", Colors.EMERALD, LEFT * 3
        )
        tails_group = self.create_outcome_display(
            "TAILS", "-40%", "×0.6", Colors.CORAL, RIGHT * 3
        )

        heads_group.shift(DOWN * 0.8)
        tails_group.shift(DOWN * 0.8)

        # Arrows from coin
        arrow_left = Arrow(
            coin_group.get_bottom() + LEFT * 0.3,
            heads_group.get_top() + UP * 0.1,
            color=Colors.EMERALD,
            stroke_width=3,
            buff=0.1
        )
        arrow_right = Arrow(
            coin_group.get_bottom() + RIGHT * 0.3,
            tails_group.get_top() + UP * 0.1,
            color=Colors.CORAL,
            stroke_width=3,
            buff=0.1
        )

        # Animate
        self.play(Create(game_card), Write(game_title), run_time=1)
        self.play(
            GrowFromCenter(coin_group),
            run_time=1
        )
        self.play(
            GrowArrow(arrow_left),
            GrowArrow(arrow_right),
            run_time=0.8
        )
        self.play(
            FadeIn(heads_group, shift=DOWN * 0.3),
            FadeIn(tails_group, shift=DOWN * 0.3),
            run_time=1
        )

        # Question
        question = Text(
            "Would you play this game repeatedly?",
            font_size=28, color=Colors.SOFT_WHITE
        )
        question.next_to(game_card, DOWN, buff=0.5)

        self.play(Write(question))
        self.wait(2)

        # Store and minimize
        self.game_visual = VGroup(
            game_card, game_title, coin_group,
            arrow_left, arrow_right, heads_group, tails_group, question
        )

        self.play(
            self.game_visual.animate.scale(0.35).to_corner(UR, buff=0.3),
            run_time=1.5
        )

    def create_outcome_display(self, title, pct, mult, color, position):
        """Create a polished outcome display"""
        box = RoundedRectangle(
            width=2.5, height=2, corner_radius=0.15,
            color=color, fill_opacity=0.1, stroke_width=2
        )
        box.move_to(position)

        title_text = Text(title, font_size=22, color=color, weight=BOLD)
        title_text.next_to(box.get_top(), DOWN, buff=0.2)

        pct_text = Text(pct, font_size=36, color=color)
        pct_text.move_to(box.get_center())

        mult_text = MathTex(mult, font_size=28, color=color)
        mult_text.set_opacity(0.7)
        mult_text.next_to(pct_text, DOWN, buff=0.15)

        return VGroup(box, title_text, pct_text, mult_text)

    def the_obvious_calculation(self):
        """Show the expected value calculation - building false confidence"""

        calc_title = Text(
            "The 'Obvious' Calculation",
            font_size=36, color=Colors.BRIGHT_BLUE
        )
        calc_title.to_edge(UP, buff=0.8).shift(LEFT * 2)

        self.play(Write(calc_title))

        # Build up calculation with dramatic pacing
        ev_label = MathTex(r"\mathbb{E}[\text{return}]", font_size=40)
        ev_label.next_to(calc_title, DOWN, buff=0.8).shift(LEFT * 1)

        equals1 = MathTex(r"=", font_size=40)
        equals1.next_to(ev_label, RIGHT, buff=0.3)

        # First expansion
        expansion = MathTex(
            r"0.5 \times (+50\%) + 0.5 \times (-40\%)",
            font_size=36
        )
        expansion.next_to(equals1, RIGHT, buff=0.3)

        self.play(Write(ev_label))
        self.play(Write(equals1), Write(expansion), run_time=1.5)

        # Numerical calculation
        calc_line = MathTex(
            r"= 0.5 \times 0.5 + 0.5 \times (-0.4)",
            font_size=36
        )
        calc_line.next_to(ev_label, DOWN, buff=0.6, aligned_edge=LEFT)

        self.play(Write(calc_line))

        # Result
        result_line = MathTex(
            r"= 0.25 - 0.20 = ",
            font_size=36
        )
        result_line.next_to(calc_line, DOWN, buff=0.4, aligned_edge=LEFT)

        result_value = MathTex(
            r"+5\%",
            font_size=48, color=Colors.EMERALD
        )
        result_value.next_to(result_line, RIGHT, buff=0.2)

        self.play(Write(result_line))
        self.play(
            Write(result_value),
            run_time=1
        )

        # Highlight box
        result_box = SurroundingRectangle(
            result_value, color=Colors.EMERALD, buff=0.15, stroke_width=3
        )
        self.play(Create(result_box))

        # Confident conclusion
        conclusion = Text(
            "Average gain of 5% per round!",
            font_size=28, color=Colors.EMERALD
        )
        conclusion.next_to(result_box, DOWN, buff=0.5)

        self.play(Write(conclusion))

        # "Therefore..."
        therefore = Text(
            "Play forever and become infinitely rich?",
            font_size=26, color=Colors.SOFT_GREEN
        )
        therefore.next_to(conclusion, DOWN, buff=0.3)

        self.play(Write(therefore))
        self.wait(1)

        # Store
        self.calc_elements = VGroup(
            calc_title, ev_label, equals1, expansion,
            calc_line, result_line, result_value, result_box,
            conclusion, therefore
        )

        # Dramatic pause, then wipe
        self.wait(1)
        self.play(FadeOut(self.calc_elements))

    def the_shocking_simulation(self):
        """The simulation that reveals the truth"""

        sim_title = Text(
            "But let's actually simulate it...",
            font_size=36, color=Colors.AMBER
        )
        sim_title.to_edge(UP, buff=0.8)

        self.play(Write(sim_title))

        # Create wealth evolution chart
        axes = Axes(
            x_range=[0, 200, 50],
            y_range=[-6, 4, 2],
            x_length=9,
            y_length=5,
            axis_config={
                "color": Colors.SOFT_BLUE,
                "include_tip": True,
                "tip_width": 0.15,
                "tip_height": 0.15,
            },
        ).shift(DOWN * 0.5 + LEFT * 0.5)

        # Custom axis labels
        x_label = Text("Rounds Played", font_size=20, color=Colors.SOFT_BLUE)
        x_label.next_to(axes.x_axis, DOWN, buff=0.3)

        y_label = Text("log₁₀(Wealth)", font_size=20, color=Colors.SOFT_BLUE)
        y_label.next_to(axes.y_axis, LEFT, buff=0.3).rotate(90 * DEGREES)

        # Starting wealth reference
        start_line = DashedLine(
            axes.c2p(0, 0), axes.c2p(200, 0),
            color=Colors.SOFT_WHITE, stroke_width=1,
            dash_length=0.1
        )
        start_label = Text("$100 start", font_size=16, color=Colors.SOFT_WHITE)
        start_label.next_to(start_line.get_right(), RIGHT, buff=0.1)

        self.play(Create(axes), Write(x_label), Write(y_label))
        self.play(Create(start_line), Write(start_label))

        # Simulate many trajectories
        np.random.seed(42)
        n_players = 100
        n_rounds = 200

        all_trajectories = []

        for _ in range(n_players):
            wealth = 100.0
            trajectory = [wealth]

            for _ in range(n_rounds):
                if np.random.random() < 0.5:
                    wealth *= 1.5
                else:
                    wealth *= 0.6
                trajectory.append(wealth)

            all_trajectories.append(trajectory)

        # Create and animate trajectories
        trajectory_lines = VGroup()

        for i, traj in enumerate(all_trajectories[:50]):  # Show 50 for clarity
            log_traj = [np.log10(max(w, 1e-10)) for w in traj]
            points = [
                axes.c2p(t, np.clip(log_traj[t], -6, 4))
                for t in range(len(log_traj))
            ]

            # Color by final outcome
            final = traj[-1]
            if final > 100:
                color = Colors.EMERALD
                opacity = 0.8
            elif final > 1:
                color = Colors.AMBER
                opacity = 0.6
            else:
                color = Colors.CORAL
                opacity = 0.5

            line = VMobject(color=color, stroke_width=1.5, stroke_opacity=opacity)
            line.set_points_smoothly(points[:50])  # Start with partial
            trajectory_lines.add(line)

        # Animate trajectories growing
        self.play(
            LaggedStart(*[Create(line) for line in trajectory_lines], lag_ratio=0.02),
            run_time=3
        )

        # Continue trajectories
        for line, traj in zip(trajectory_lines, all_trajectories[:50]):
            log_traj = [np.log10(max(w, 1e-10)) for w in traj]
            points = [
                axes.c2p(t, np.clip(log_traj[t], -6, 4))
                for t in range(len(log_traj))
            ]
            line.set_points_smoothly(points)

        self.play(
            *[line.animate for line in trajectory_lines],
            run_time=2
        )

        self.wait(1)

        # Statistics reveal
        stats_box = RoundedRectangle(
            width=4, height=3.5, corner_radius=0.15,
            color=Colors.CORAL, fill_opacity=0.1, stroke_width=2
        ).to_corner(DR, buff=0.4)

        stats_title = Text("After 200 rounds:", font_size=22, color=Colors.CORAL)
        stats_title.next_to(stats_box.get_top(), DOWN, buff=0.3)

        # Calculate actual stats
        final_wealths = [traj[-1] for traj in all_trajectories]
        median = np.median(final_wealths)
        mean = np.mean(final_wealths)
        pct_broke = sum(1 for w in final_wealths if w < 1) / len(final_wealths) * 100

        stat_lines = VGroup(
            Text(f"Median: ${median:.6f}", font_size=18, color=Colors.CORAL),
            Text(f"Mean: ${mean:,.0f}", font_size=18, color=Colors.EMERALD),
            Text(f"Broke (<$1): {pct_broke:.0f}%", font_size=18, color=Colors.CORAL),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        stat_lines.next_to(stats_title, DOWN, buff=0.4)

        self.play(Create(stats_box), Write(stats_title))

        for stat in stat_lines:
            self.play(Write(stat), run_time=0.7)

        self.wait(1)

        # The shocking reveal
        shock_text = Text(
            "The MEDIAN player has less than a penny!",
            font_size=26, color=Colors.CORAL, weight=BOLD
        )
        shock_text.next_to(axes, DOWN, buff=0.8)

        self.play(Write(shock_text))
        self.wait(2)

        # Store for later
        self.sim_elements = VGroup(
            sim_title, axes, x_label, y_label, start_line, start_label,
            trajectory_lines, stats_box, stats_title, stat_lines, shock_text
        )

    def deepen_the_mystery(self):
        """Pose the central question with weight"""

        self.play(FadeOut(self.sim_elements), FadeOut(self.game_visual))

        # The paradox framed dramatically
        paradox_frame = Rectangle(
            width=11, height=5, color=Colors.VIOLET, stroke_width=3
        )

        paradox_title = Text(
            "THE PARADOX",
            font_size=48, color=Colors.VIOLET, weight=BOLD
        )
        paradox_title.next_to(paradox_frame.get_top(), DOWN, buff=0.4)

        # Two contradictory facts
        fact1 = VGroup(
            Text("Mathematical fact:", font_size=24, color=Colors.EMERALD),
            MathTex(r"\mathbb{E}[\text{return}] = +5\%", font_size=32),
            Text("per round", font_size=20, color=Colors.SOFT_GREEN)
        ).arrange(DOWN, buff=0.15)
        fact1.shift(LEFT * 3 + DOWN * 0.5)

        fact2 = VGroup(
            Text("Empirical fact:", font_size=24, color=Colors.CORAL),
            Text("Almost everyone", font_size=28),
            Text("goes BROKE", font_size=32, color=Colors.CORAL, weight=BOLD)
        ).arrange(DOWN, buff=0.15)
        fact2.shift(RIGHT * 3 + DOWN * 0.5)

        vs = Text("VS", font_size=36, color=Colors.AMBER)
        vs.shift(DOWN * 0.5)

        self.play(Create(paradox_frame), Write(paradox_title))
        self.play(
            FadeIn(fact1, shift=RIGHT),
            Write(vs),
            FadeIn(fact2, shift=LEFT),
            run_time=1.5
        )

        self.wait(2)

        # The question
        question = Text(
            "How can the math be right, yet everyone loses?",
            font_size=30, color=Colors.GOLD
        )
        question.next_to(paradox_frame, DOWN, buff=0.5)

        self.play(Write(question))
        self.wait(1)

        # The answer preview
        answer = Text(
            "The answer reveals a hidden assumption in all of probability.",
            font_size=26, color=Colors.SOFT_BLUE
        )
        answer.next_to(question, DOWN, buff=0.4)

        self.play(Write(answer))
        self.wait(2)


# ═══════════════════════════════════════════════════════════════════════════════
# CHAPTER 2: THE TWO FACES OF AVERAGE
# ═══════════════════════════════════════════════════════════════════════════════

class Chapter02_TwoAverages(Scene):
    """
    The deep dive into time vs ensemble averages.

    This is where we build true understanding through
    carefully designed visual metaphors.
    """

    def construct(self):
        self.setup_scene()
        self.what_is_an_average()
        self.time_average_deep_dive()
        self.ensemble_average_deep_dive()
        self.the_critical_distinction()
        self.when_are_they_equal()

    def setup_scene(self):
        chapter_title = Text("Chapter 2", font_size=24, color=Colors.SOFT_BLUE)
        chapter_title.to_corner(UL, buff=0.5)

        chapter_name = Text("Two Faces of Average", font_size=32, color=Colors.BRIGHT_BLUE)
        chapter_name.next_to(chapter_title, DOWN, aligned_edge=LEFT)

        self.play(Write(chapter_title), Write(chapter_name))
        self.wait(0.5)

        self.chapter_header = VGroup(chapter_title, chapter_name)

    def what_is_an_average(self):
        """Philosophical setup: what does 'average' even mean?"""

        question = Text(
            "What do we mean by 'average'?",
            font_size=42, color=Colors.SOFT_WHITE
        )
        question.shift(UP * 2)

        self.play(Write(question))

        # Two interpretations
        interp1 = Text(
            "What happens to ONE thing over TIME?",
            font_size=28, color=Colors.EMERALD
        )
        interp1.shift(UP * 0.5)

        interp2 = Text(
            "What happens to MANY things at ONCE?",
            font_size=28, color=Colors.VIOLET
        )
        interp2.shift(DOWN * 0.5)

        or_text = Text("OR", font_size=32, color=Colors.AMBER)

        self.play(Write(interp1))
        self.play(Write(or_text))
        self.play(Write(interp2))

        self.wait(1)

        # These seem the same...
        same_note = Text(
            "These sound like they should be the same thing...",
            font_size=24, color=Colors.SOFT_BLUE
        )
        same_note.shift(DOWN * 1.5)

        self.play(Write(same_note))
        self.wait(1)

        # But they're not
        but_text = Text(
            "But they're not.",
            font_size=32, color=Colors.CORAL, weight=BOLD
        )
        but_text.shift(DOWN * 2.2)

        self.play(Write(but_text))
        self.wait(2)

        self.play(FadeOut(VGroup(
            question, interp1, interp2, or_text, same_note, but_text
        )))

    def time_average_deep_dive(self):
        """Deep exploration of time average with beautiful visuals"""

        title = Text("Time Average", font_size=42, color=Colors.EMERALD)
        title.to_edge(UP, buff=0.8)
        subtitle = Text(
            "Following ONE entity through its journey",
            font_size=24, color=Colors.SOFT_GREEN
        )
        subtitle.next_to(title, DOWN, buff=0.2)

        self.play(Write(title), FadeIn(subtitle))

        # Create a timeline with beautiful design
        timeline = NumberLine(
            x_range=[0, 10, 1],
            length=10,
            color=Colors.SOFT_BLUE,
            include_numbers=True,
            font_size=18,
            line_to_number_buff=0.2
        )
        timeline.shift(UP * 0.5)

        time_label = Text("Time →", font_size=20, color=Colors.SOFT_BLUE)
        time_label.next_to(timeline, RIGHT, buff=0.3)

        self.play(Create(timeline), Write(time_label))

        # Create "YOU" - a glowing entity
        you = create_glow_dot(
            timeline.n2p(0) + UP * 1.5,
            Colors.GOLD, radius=0.15, glow_radius=0.4
        )

        you_label = Text("YOU", font_size=22, color=Colors.GOLD, weight=BOLD)
        you_label.next_to(you, UP, buff=0.1)

        self.play(FadeIn(you), Write(you_label))

        # Journey through time with wealth values
        wealth_values = [100, 150, 90, 135, 81, 122, 73, 110, 66, 99, 60]
        value_displays = VGroup()
        path_dots = VGroup()

        wealth_counter = VGroup(
            Text("Wealth: $", font_size=24, color=Colors.GOLD),
            Integer(100, font_size=28, color=Colors.GOLD)
        ).arrange(RIGHT, buff=0.1)
        wealth_counter.to_corner(UR, buff=0.5)

        self.play(FadeIn(wealth_counter))

        for i in range(1, 11):
            new_pos = timeline.n2p(i) + UP * 1.5

            # Trail dot at old position (core dot is last element in glow group)
            trail_dot = Dot(you[-1].get_center(), color=Colors.EMERALD, radius=0.06)
            trail_dot.set_opacity(0.5)
            path_dots.add(trail_dot)

            # Value label
            val_text = Text(f"${wealth_values[i-1]}", font_size=14, color=Colors.SOFT_GREEN)
            val_text.next_to(trail_dot, DOWN, buff=0.15)
            value_displays.add(val_text)

            self.play(
                you.animate.move_to(new_pos),
                you_label.animate.move_to(new_pos + UP * 0.35),
                FadeIn(trail_dot),
                FadeIn(val_text),
                run_time=0.5
            )
            # Update wealth counter separately
            wealth_counter[1].set_value(wealth_values[i])

        # Show the formula beautifully
        formula_box = RoundedRectangle(
            width=8, height=2, corner_radius=0.2,
            color=Colors.EMERALD, fill_opacity=0.1, stroke_width=2
        )
        formula_box.shift(DOWN * 2)

        formula = MathTex(
            r"\bar{X}_{\text{time}} = \lim_{T \to \infty} \frac{1}{T} \sum_{t=1}^{T} X_t",
            font_size=36
        )
        formula[0][0:6].set_color(Colors.EMERALD)  # X_time
        formula.move_to(formula_box)

        self.play(Create(formula_box), Write(formula))

        interpretation = Text(
            "The average of YOUR sequential experiences",
            font_size=22, color=Colors.SOFT_GREEN
        )
        interpretation.next_to(formula_box, DOWN, buff=0.3)

        self.play(Write(interpretation))
        self.wait(2)

        # Clear for ensemble
        self.play(FadeOut(VGroup(
            title, subtitle, timeline, time_label, you, you_label,
            path_dots, value_displays, wealth_counter, formula_box,
            formula, interpretation
        )))

    def ensemble_average_deep_dive(self):
        """Deep exploration of ensemble average"""

        title = Text("Ensemble Average", font_size=42, color=Colors.VIOLET)
        title.to_edge(UP, buff=0.8)
        subtitle = Text(
            "Looking at MANY entities at a single moment",
            font_size=24, color=Colors.SOFT_PURPLE
        )
        subtitle.next_to(title, DOWN, buff=0.2)

        self.play(Write(title), FadeIn(subtitle))

        # Create many entities arranged beautifully
        n_entities = 25
        entities = VGroup()
        values = VGroup()

        np.random.seed(42)
        wealth_samples = np.random.choice([50, 75, 100, 150, 200, 400], n_entities)

        for i in range(n_entities):
            row = i // 5
            col = i % 5

            x = (col - 2) * 1.8
            y = (2 - row) * 1.2 - 0.5

            entity = create_glow_dot(
                np.array([x, y, 0]),
                Colors.VIOLET, radius=0.12, glow_radius=0.3, n_layers=8
            )
            entities.add(entity)

            val = Text(f"${wealth_samples[i]}", font_size=14, color=Colors.SOFT_PURPLE)
            val.move_to(np.array([x, y - 0.35, 0]))
            values.add(val)

        self.play(
            LaggedStart(*[FadeIn(e) for e in entities], lag_ratio=0.03),
            run_time=2
        )
        self.play(
            LaggedStart(*[FadeIn(v) for v in values], lag_ratio=0.02),
            run_time=1.5
        )

        # Time indicator
        time_indicator = VGroup(
            Text("t = NOW", font_size=24, color=Colors.AMBER),
            Line(LEFT * 0.3, RIGHT * 0.3, color=Colors.AMBER, stroke_width=3)
        ).arrange(DOWN, buff=0.1)
        time_indicator.to_edge(RIGHT, buff=1)

        self.play(FadeIn(time_indicator))

        # Formula
        formula_box = RoundedRectangle(
            width=8, height=2, corner_radius=0.2,
            color=Colors.VIOLET, fill_opacity=0.1, stroke_width=2
        )
        formula_box.shift(DOWN * 2.8)

        formula = MathTex(
            r"\bar{X}_{\text{ensemble}} = \lim_{N \to \infty} \frac{1}{N} \sum_{i=1}^{N} X_i",
            font_size=36
        )
        formula[0][0:10].set_color(Colors.VIOLET)
        formula.move_to(formula_box)

        self.play(Create(formula_box), Write(formula))

        interpretation = Text(
            "The average across parallel possibilities",
            font_size=22, color=Colors.SOFT_PURPLE
        )
        interpretation.next_to(formula_box, DOWN, buff=0.3)

        self.play(Write(interpretation))
        self.wait(2)

        # Store and clear
        self.ensemble_elements = VGroup(
            title, subtitle, entities, values, time_indicator,
            formula_box, formula, interpretation
        )
        self.play(FadeOut(self.ensemble_elements))

    def the_critical_distinction(self):
        """Highlight the critical distinction"""

        title = Text(
            "The Critical Distinction",
            font_size=42, color=Colors.GOLD
        )
        title.to_edge(UP, buff=0.8)

        self.play(Write(title))

        # Two columns
        time_col = VGroup(
            Text("TIME AVERAGE", font_size=28, color=Colors.EMERALD, weight=BOLD),
            Text("", font_size=10),
            Text("• One entity", font_size=22),
            Text("• Many time steps", font_size=22),
            Text("• Sequential experience", font_size=22),
            Text("• YOUR journey", font_size=22, color=Colors.EMERALD),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        time_col.shift(LEFT * 3.5)

        ens_col = VGroup(
            Text("ENSEMBLE AVERAGE", font_size=28, color=Colors.VIOLET, weight=BOLD),
            Text("", font_size=10),
            Text("• Many entities", font_size=22),
            Text("• Single moment", font_size=22),
            Text("• Parallel snapshot", font_size=22),
            Text("• Statistical abstraction", font_size=22, color=Colors.VIOLET),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        ens_col.shift(RIGHT * 3.5)

        divider = Line(UP * 2, DOWN * 1.5, color=Colors.SOFT_BLUE, stroke_width=2)

        self.play(
            FadeIn(time_col, shift=RIGHT),
            FadeIn(ens_col, shift=LEFT),
            Create(divider)
        )

        self.wait(2)

        # The assumption
        assumption_box = RoundedRectangle(
            width=10, height=1.5, corner_radius=0.2,
            color=Colors.CORAL, fill_opacity=0.15, stroke_width=2
        )
        assumption_box.shift(DOWN * 2.5)

        assumption = Text(
            "Standard probability theory assumes these are EQUAL",
            font_size=24, color=Colors.CORAL
        )
        assumption.move_to(assumption_box)

        self.play(Create(assumption_box), Write(assumption))
        self.wait(2)

    def when_are_they_equal(self):
        """When are these two equal? The ergodic hypothesis."""

        # Clear all except chapter header
        to_remove = [m for m in self.mobjects[1:] if isinstance(m, VMobject)]
        if to_remove:
            self.play(*[FadeOut(m) for m in to_remove])

        question = Text(
            "When ARE they equal?",
            font_size=42, color=Colors.BRIGHT_BLUE
        )
        question.shift(UP * 2)

        self.play(Write(question))

        answer = Text(
            "When the system is ERGODIC",
            font_size=38, color=Colors.GOLD
        )
        answer.next_to(question, DOWN, buff=0.8)

        self.play(Write(answer))

        # Definition
        definition = VGroup(
            Text("A system is ergodic if:", font_size=26, color=Colors.SOFT_WHITE),
            MathTex(
                r"\lim_{T \to \infty} \bar{X}_{\text{time}} = \bar{X}_{\text{ensemble}}",
                font_size=36
            ),
            Text(
                "Your individual journey represents the whole.",
                font_size=24, color=Colors.SOFT_BLUE
            )
        ).arrange(DOWN, buff=0.4)
        definition.shift(DOWN * 0.8)

        self.play(FadeIn(definition))

        self.wait(2)


# ═══════════════════════════════════════════════════════════════════════════════
# CHAPTER 3: SEEING ERGODICITY
# ═══════════════════════════════════════════════════════════════════════════════

class Chapter03_SeeingErgodicity(Scene):
    """
    Visual demonstrations that make ergodicity tangible.

    Two contrasting systems:
    1. Gas molecules - ergodic (beautiful mixing visualization)
    2. Wealth dynamics - non-ergodic (paths diverge forever)
    """

    def construct(self):
        self.setup_scene()
        self.ergodic_gas_simulation()
        self.non_ergodic_wealth_simulation()
        self.side_by_side_revelation()

    def setup_scene(self):
        chapter_title = Text("Chapter 3", font_size=24, color=Colors.SOFT_BLUE)
        chapter_title.to_corner(UL, buff=0.5)

        chapter_name = Text("Seeing Ergodicity", font_size=32, color=Colors.BRIGHT_BLUE)
        chapter_name.next_to(chapter_title, DOWN, aligned_edge=LEFT)

        self.play(Write(chapter_title), Write(chapter_name))
        self.chapter_header = VGroup(chapter_title, chapter_name)

    def ergodic_gas_simulation(self):
        """Beautiful simulation of ergodic gas dynamics"""

        title = Text("Ergodic System: Gas Molecules", font_size=36, color=Colors.EMERALD)
        title.shift(UP * 3)

        self.play(Write(title))

        # Container
        container = Rectangle(
            width=7, height=5,
            color=Colors.EMERALD,
            stroke_width=3
        )

        self.play(Create(container))

        # Track ONE molecule's journey
        np.random.seed(42)

        molecule = create_glow_dot(ORIGIN, Colors.GOLD, radius=0.15, glow_radius=0.35)
        trail = VMobject(color=Colors.EMERALD, stroke_width=2, stroke_opacity=0.6)

        you_label = Text("ONE molecule", font_size=20, color=Colors.GOLD)
        you_label.next_to(container, DOWN, buff=0.3)

        self.play(FadeIn(molecule), Write(you_label))

        # Simulate bouncing
        positions = [ORIGIN.copy()]
        pos = ORIGIN.copy()
        vel = np.array([0.5, 0.3, 0])

        for _ in range(200):
            pos = pos + vel * 0.15

            # Bounce off walls
            if abs(pos[0]) > 3.3:
                vel[0] *= -1
                pos[0] = np.clip(pos[0], -3.3, 3.3)
            if abs(pos[1]) > 2.3:
                vel[1] *= -1
                pos[1] = np.clip(pos[1], -2.3, 2.3)

            # Random perturbation
            vel += np.array([np.random.randn() * 0.1, np.random.randn() * 0.1, 0])
            vel = vel / np.linalg.norm(vel) * 0.5

            positions.append(pos.copy())

        # Animate in chunks
        chunk_size = 20
        for i in range(0, len(positions) - chunk_size, chunk_size):
            chunk = positions[i:i + chunk_size + 1]
            trail.set_points_smoothly(positions[:i + chunk_size + 1])

            self.play(
                molecule.animate.move_to(chunk[-1]),
                run_time=0.3,
                rate_func=linear
            )

        self.add(trail)

        # Show coverage
        coverage_note = Text(
            "Over time, visits EVERY region equally",
            font_size=22, color=Colors.SOFT_GREEN
        )
        coverage_note.next_to(container, RIGHT, buff=0.5)

        self.play(Write(coverage_note))

        # Key point
        key_point = VGroup(
            MathTex(r"\bar{X}_{\text{time}} = \bar{X}_{\text{space}}", font_size=32),
            Text("Time average = Space average", font_size=20, color=Colors.EMERALD)
        ).arrange(DOWN, buff=0.2)
        key_point.next_to(coverage_note, DOWN, buff=0.5)

        self.play(FadeIn(key_point))

        self.wait(2)

        # Store and clear
        self.gas_elements = VGroup(
            title, container, molecule, trail, you_label, coverage_note, key_point
        )
        self.play(FadeOut(self.gas_elements))

    def non_ergodic_wealth_simulation(self):
        """Simulation showing non-ergodic wealth dynamics"""

        title = Text("Non-Ergodic System: Wealth", font_size=36, color=Colors.CORAL)
        title.shift(UP * 3)

        self.play(Write(title))

        # Axes for log wealth
        axes = Axes(
            x_range=[0, 100, 20],
            y_range=[-4, 4, 2],
            x_length=9,
            y_length=5,
            axis_config={"color": Colors.SOFT_BLUE},
        ).shift(DOWN * 0.3)

        x_label = Text("Time", font_size=20, color=Colors.SOFT_BLUE)
        x_label.next_to(axes.x_axis, DOWN)

        y_label = Text("log(Wealth)", font_size=20, color=Colors.SOFT_BLUE)
        y_label.next_to(axes.y_axis, LEFT).rotate(90 * DEGREES)

        self.play(Create(axes), Write(x_label), Write(y_label))

        # Start line
        start_line = DashedLine(
            axes.c2p(0, 0), axes.c2p(100, 0),
            color=Colors.SOFT_WHITE, stroke_width=1
        )
        self.play(Create(start_line))

        # Multiple wealth trajectories starting together
        np.random.seed(123)
        n_paths = 20
        n_steps = 100

        paths = []
        path_lines = VGroup()

        for i in range(n_paths):
            wealth = [1.0]
            for _ in range(n_steps):
                if np.random.random() < 0.5:
                    wealth.append(wealth[-1] * 1.5)
                else:
                    wealth.append(wealth[-1] * 0.6)
            paths.append(wealth)

            log_wealth = [np.log10(max(w, 1e-10)) for w in wealth]
            points = [
                axes.c2p(t, np.clip(log_wealth[t], -4, 4))
                for t in range(len(log_wealth))
            ]

            color = Colors.EMERALD if wealth[-1] > 1 else Colors.CORAL
            line = VMobject(color=color, stroke_width=2, stroke_opacity=0.7)
            line.set_points_smoothly(points)
            path_lines.add(line)

        # All start together
        start_dot = create_glow_dot(axes.c2p(0, 0), Colors.GOLD, 0.1, 0.3)
        start_label = Text("All start equal", font_size=18, color=Colors.GOLD)
        start_label.next_to(start_dot, LEFT, buff=0.2)

        self.play(FadeIn(start_dot), Write(start_label))

        # Animate divergence
        self.play(
            LaggedStart(*[Create(line) for line in path_lines], lag_ratio=0.05),
            run_time=4
        )

        # Key observation
        diverge_note = Text(
            "Paths DIVERGE and NEVER reconnect!",
            font_size=24, color=Colors.CORAL, weight=BOLD
        )
        diverge_note.next_to(axes, RIGHT, buff=0.3).shift(UP)

        self.play(Write(diverge_note))

        key_point = VGroup(
            MathTex(r"\bar{X}_{\text{time}} \neq \bar{X}_{\text{ensemble}}", font_size=32),
            Text("Your path ≠ The average", font_size=20, color=Colors.CORAL)
        ).arrange(DOWN, buff=0.2)
        key_point.next_to(diverge_note, DOWN, buff=0.5)

        self.play(FadeIn(key_point))

        self.wait(2)

        self.wealth_elements = VGroup(
            title, axes, x_label, y_label, start_line, start_dot,
            start_label, path_lines, diverge_note, key_point
        )
        self.play(FadeOut(self.wealth_elements))

    def side_by_side_revelation(self):
        """The key insight shown side by side"""

        # Split screen
        left_title = Text("ERGODIC", font_size=36, color=Colors.EMERALD)
        left_title.shift(LEFT * 3.5 + UP * 3)

        right_title = Text("NON-ERGODIC", font_size=36, color=Colors.CORAL)
        right_title.shift(RIGHT * 3.5 + UP * 3)

        divider = Line(UP * 3.5, DOWN * 3, color=Colors.SOFT_BLUE, stroke_width=2)

        self.play(
            Write(left_title), Write(right_title), Create(divider)
        )

        # Left: mixing visualization
        left_box = Rectangle(width=4, height=3, color=Colors.EMERALD).shift(LEFT * 3.5)
        left_desc = Text(
            "ONE path explores\nEVERYWHERE",
            font_size=20, color=Colors.SOFT_GREEN,
            line_spacing=1.3
        )
        left_desc.next_to(left_box, DOWN, buff=0.3)

        # Right: diverging paths
        right_box = Rectangle(width=4, height=3, color=Colors.CORAL).shift(RIGHT * 3.5)
        right_desc = Text(
            "Paths SEPARATE\nforever",
            font_size=20, color=Colors.SOFT_RED,
            line_spacing=1.3
        )
        right_desc.next_to(right_box, DOWN, buff=0.3)

        self.play(
            Create(left_box), Create(right_box),
            Write(left_desc), Write(right_desc)
        )

        # Simplified visuals inside boxes
        # Left: single trajectory filling space
        np.random.seed(42)
        left_trajectory = VMobject(color=Colors.EMERALD, stroke_width=1.5, stroke_opacity=0.7)
        points = []
        pos = np.array([-3.5, 0, 0])
        for _ in range(100):
            pos = pos + np.array([np.random.randn() * 0.2, np.random.randn() * 0.2, 0])
            pos[0] = np.clip(pos[0], -5.3, -1.7)
            pos[1] = np.clip(pos[1], -1.3, 1.3)
            points.append(pos.copy())
        left_trajectory.set_points_smoothly(points)

        # Right: multiple diverging lines
        right_paths = VGroup()
        for i in range(8):
            start = np.array([1.7, 0, 0])
            end_y = (i - 3.5) * 0.35
            end = np.array([5.3, end_y, 0])
            color = Colors.EMERALD if end_y > 0 else Colors.CORAL
            path = Line(start, end, color=color, stroke_width=2)
            right_paths.add(path)

        self.play(
            Create(left_trajectory),
            LaggedStart(*[Create(p) for p in right_paths], lag_ratio=0.1),
            run_time=2
        )

        # The profound insight
        insight_box = RoundedRectangle(
            width=11, height=2, corner_radius=0.2,
            color=Colors.GOLD, fill_opacity=0.15, stroke_width=2
        ).shift(DOWN * 2.8)

        insight = Text(
            "In ergodic systems, your individual experience represents everyone's.\n"
            "In non-ergodic systems, the 'average' may apply to NO ONE.",
            font_size=22, color=Colors.GOLD,
            line_spacing=1.4
        )
        insight.move_to(insight_box)

        self.play(Create(insight_box), Write(insight), run_time=2)

        self.wait(3)


# ═══════════════════════════════════════════════════════════════════════════════
# CHAPTER 4: THE MATHEMATICAL HEART
# ═══════════════════════════════════════════════════════════════════════════════

class Chapter04_MathematicalHeart(Scene):
    """
    The deep mathematics - measure theory, Birkhoff's theorem,
    and why multiplication destroys ergodicity.

    This chapter reveals the mathematical beauty.
    """

    def construct(self):
        self.setup_scene()
        self.phase_space_visualization()
        self.birkhoff_theorem()
        self.why_multiplication_fails()
        self.the_log_transformation()

    def setup_scene(self):
        chapter_title = Text("Chapter 4", font_size=24, color=Colors.SOFT_BLUE)
        chapter_title.to_corner(UL, buff=0.5)

        chapter_name = Text("The Mathematical Heart", font_size=32, color=Colors.BRIGHT_BLUE)
        chapter_name.next_to(chapter_title, DOWN, aligned_edge=LEFT)

        self.play(Write(chapter_title), Write(chapter_name))
        self.chapter_header = VGroup(chapter_title, chapter_name)

    def phase_space_visualization(self):
        """Beautiful visualization of phase space and trajectories"""

        title = Text("Phase Space", font_size=42, color=Colors.BRIGHT_BLUE)
        title.to_edge(UP, buff=0.5)

        self.play(Write(title))

        # 3D-like phase space representation
        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            x_length=6,
            y_length=6,
            axis_config={"color": Colors.SOFT_BLUE, "include_tip": True}
        ).shift(LEFT * 2)

        x_label = MathTex("x", color=Colors.SOFT_BLUE)
        x_label.next_to(axes.x_axis, RIGHT)
        y_label = MathTex("p", color=Colors.SOFT_BLUE)
        y_label.next_to(axes.y_axis, UP)

        self.play(Create(axes), Write(x_label), Write(y_label))

        # Explanation
        explanation = VGroup(
            Text("Every possible state of", font_size=22),
            Text("a system is a POINT", font_size=22),
            Text("in phase space.", font_size=22),
            Text("", font_size=10),
            Text("Time evolution is a", font_size=22),
            Text("TRAJECTORY through", font_size=22),
            Text("this space.", font_size=22),
        ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        explanation.to_edge(RIGHT, buff=1).shift(UP * 0.5)

        self.play(Write(explanation), run_time=2)

        # Ergodic trajectory - fills the space
        t = np.linspace(0, 30, 1000)
        ergodic_points = [
            axes.c2p(
                2 * np.sin(ti) + 0.5 * np.sin(5 * ti),
                2 * np.cos(ti) + 0.5 * np.cos(7 * ti)
            ) for ti in t
        ]

        trajectory = VMobject(color=Colors.EMERALD, stroke_width=2, stroke_opacity=0.7)
        trajectory.set_points_smoothly(ergodic_points[:100])

        current_dot = Dot(color=Colors.GOLD, radius=0.1)
        current_dot.move_to(ergodic_points[0])

        self.play(GrowFromCenter(current_dot))

        # Animate trajectory
        for i in range(1, 10):
            end_idx = 100 * i
            trajectory.set_points_smoothly(ergodic_points[:end_idx])
            self.play(
                current_dot.animate.move_to(ergodic_points[end_idx - 1]),
                Create(trajectory.copy()),
                run_time=0.5
            )

        self.add(trajectory)

        ergodic_note = Text(
            "Ergodic: trajectory visits EVERYWHERE",
            font_size=20, color=Colors.EMERALD
        )
        ergodic_note.next_to(axes, DOWN, buff=0.5)

        self.play(Write(ergodic_note))

        self.wait(2)

        self.play(FadeOut(VGroup(
            title, axes, x_label, y_label, explanation,
            trajectory, current_dot, ergodic_note
        )))

    def birkhoff_theorem(self):
        """Birkhoff's ergodic theorem - the crown jewel"""

        title = Text("Birkhoff's Ergodic Theorem", font_size=42, color=Colors.GOLD)
        subtitle = Text("(1931)", font_size=24, color=Colors.SOFT_GOLD)
        subtitle.next_to(title, RIGHT, buff=0.3)

        title_group = VGroup(title, subtitle)
        title_group.to_edge(UP, buff=0.5)

        self.play(Write(title), FadeIn(subtitle))

        # Build up the theorem beautifully
        setup = Text(
            "For an ergodic system with measure μ:",
            font_size=26, color=Colors.SOFT_WHITE
        )
        setup.next_to(title_group, DOWN, buff=0.8)

        self.play(Write(setup))

        # The theorem in beautiful form
        theorem_box = RoundedRectangle(
            width=11, height=3, corner_radius=0.2,
            color=Colors.GOLD, fill_opacity=0.1, stroke_width=3
        )
        theorem_box.shift(DOWN * 0.3)

        theorem = MathTex(
            r"\lim_{n \to \infty}",
            r"\frac{1}{n}",
            r"\sum_{k=0}^{n-1}",
            r"f(T^k x)",
            r"=",
            r"\int_\Omega f \, d\mu",
            font_size=42
        )
        theorem[0].set_color(Colors.BRIGHT_BLUE)  # limit
        theorem[1].set_color(Colors.AMBER)  # 1/n
        theorem[2].set_color(Colors.SOFT_BLUE)  # sum
        theorem[3].set_color(Colors.EMERALD)  # f(T^k x)
        theorem[5].set_color(Colors.VIOLET)  # integral
        theorem.move_to(theorem_box)

        self.play(Create(theorem_box))

        # Animate each part with explanation
        self.play(Write(theorem[0]), run_time=0.8)
        note1 = Text("As time → ∞", font_size=18, color=Colors.BRIGHT_BLUE)
        note1.next_to(theorem_box, DOWN, buff=0.3)
        self.play(FadeIn(note1))
        self.wait(0.3)
        self.play(FadeOut(note1))

        self.play(Write(theorem[1:4]), run_time=1.2)
        note2 = Text("Time average of observations", font_size=18, color=Colors.EMERALD)
        note2.next_to(theorem_box, DOWN, buff=0.3)
        self.play(FadeIn(note2))
        self.wait(0.3)
        self.play(FadeOut(note2))

        self.play(Write(theorem[4]), run_time=0.5)

        self.play(Write(theorem[5]), run_time=0.8)
        note3 = Text("Space (ensemble) average", font_size=18, color=Colors.VIOLET)
        note3.next_to(theorem_box, DOWN, buff=0.3)
        self.play(FadeIn(note3))
        self.wait(0.3)
        self.play(FadeOut(note3))

        # The profound meaning
        meaning = VGroup(
            Text("Time Average", font_size=28, color=Colors.EMERALD),
            Text("=", font_size=28),
            Text("Space Average", font_size=28, color=Colors.VIOLET)
        ).arrange(RIGHT, buff=0.5)
        meaning.next_to(theorem_box, DOWN, buff=0.6)

        self.play(Write(meaning))

        implication = Text(
            "Your individual journey captures the whole system.",
            font_size=24, color=Colors.GOLD
        )
        implication.next_to(meaning, DOWN, buff=0.4)

        self.play(Write(implication))

        self.wait(2)

        self.play(FadeOut(VGroup(
            title_group, setup, theorem_box, theorem, meaning, implication
        )))

    def why_multiplication_fails(self):
        """Why multiplicative dynamics break ergodicity"""

        title = Text("Why Multiplication Breaks Everything", font_size=38, color=Colors.CORAL)
        title.to_edge(UP, buff=0.5)

        self.play(Write(title))

        # Additive vs Multiplicative
        additive = VGroup(
            Text("ADDITIVE", font_size=28, color=Colors.EMERALD, weight=BOLD),
            MathTex(r"W_{t+1} = W_t + X_t", font_size=32),
            Text("Add gains and losses", font_size=20, color=Colors.SOFT_GREEN),
            Text("", font_size=10),
            MathTex(r"W_T = W_0 + \sum_t X_t", font_size=28),
            Text("Linear accumulation", font_size=18, color=Colors.SOFT_GREEN),
        ).arrange(DOWN, buff=0.2)
        additive.shift(LEFT * 3.5)

        multiplicative = VGroup(
            Text("MULTIPLICATIVE", font_size=28, color=Colors.CORAL, weight=BOLD),
            MathTex(r"W_{t+1} = W_t \times R_t", font_size=32),
            Text("Multiply by returns", font_size=20, color=Colors.SOFT_RED),
            Text("", font_size=10),
            MathTex(r"W_T = W_0 \times \prod_t R_t", font_size=28),
            Text("Exponential dynamics", font_size=18, color=Colors.SOFT_RED),
        ).arrange(DOWN, buff=0.2)
        multiplicative.shift(RIGHT * 3.5)

        self.play(FadeIn(additive, shift=RIGHT), FadeIn(multiplicative, shift=LEFT))

        self.wait(1)

        # The key insight
        key_box = RoundedRectangle(
            width=11, height=2.5, corner_radius=0.2,
            color=Colors.AMBER, fill_opacity=0.1, stroke_width=2
        ).shift(DOWN * 2)

        key_insight = VGroup(
            Text("Jensen's Inequality:", font_size=24, color=Colors.AMBER),
            MathTex(
                r"\mathbb{E}[\log W] \neq \log \mathbb{E}[W]",
                font_size=32
            ),
            Text(
                "The average of logs ≠ log of averages",
                font_size=22, color=Colors.SOFT_GOLD
            )
        ).arrange(DOWN, buff=0.3)
        key_insight.move_to(key_box)

        self.play(Create(key_box), Write(key_insight), run_time=1.5)

        self.wait(2)

        self.play(FadeOut(VGroup(title, additive, multiplicative, key_box, key_insight)))

    def the_log_transformation(self):
        """The log transformation reveals the truth"""

        title = Text("The Logarithm Reveals Truth", font_size=38, color=Colors.BRIGHT_BLUE)
        title.to_edge(UP, buff=0.5)

        self.play(Write(title))

        # For our coin flip game
        game_recall = Text("For our +50% / -40% game:", font_size=26, color=Colors.SOFT_WHITE)
        game_recall.next_to(title, DOWN, buff=0.6)

        self.play(Write(game_recall))

        # Ensemble average (misleading)
        ens_calc = VGroup(
            Text("Ensemble Average:", font_size=24, color=Colors.VIOLET),
            MathTex(r"\mathbb{E}[R] = 0.5(1.5) + 0.5(0.6) = 1.05", font_size=28),
            Text("+5% per round", font_size=22, color=Colors.EMERALD),
        ).arrange(DOWN, buff=0.15)
        ens_calc.shift(LEFT * 3.5 + DOWN * 0.5)

        ens_box = SurroundingRectangle(ens_calc, color=Colors.VIOLET, buff=0.2)
        ens_label = Text("MISLEADING", font_size=18, color=Colors.CORAL)
        ens_label.next_to(ens_box, DOWN, buff=0.1)

        # Time average (true)
        time_calc = VGroup(
            Text("Time Average (log):", font_size=24, color=Colors.EMERALD),
            MathTex(r"\mathbb{E}[\log R] = 0.5 \log(1.5) + 0.5 \log(0.6)", font_size=26),
            MathTex(r"= 0.5(0.405) + 0.5(-0.511)", font_size=26),
            MathTex(r"= -0.053", font_size=28, color=Colors.CORAL),
            Text("-5.2% per round", font_size=22, color=Colors.CORAL),
        ).arrange(DOWN, buff=0.12)
        time_calc.shift(RIGHT * 3.5 + DOWN * 0.5)

        time_box = SurroundingRectangle(time_calc, color=Colors.EMERALD, buff=0.2)
        time_label = Text("YOUR REALITY", font_size=18, color=Colors.GOLD)
        time_label.next_to(time_box, DOWN, buff=0.1)

        self.play(
            FadeIn(ens_calc), Create(ens_box), Write(ens_label),
            run_time=1.5
        )
        self.play(
            FadeIn(time_calc), Create(time_box), Write(time_label),
            run_time=1.5
        )

        # Arrow pointing to truth
        arrow = Arrow(
            time_box.get_left() + LEFT * 0.5,
            time_box.get_left(),
            color=Colors.GOLD, stroke_width=4
        )

        self.play(GrowArrow(arrow))

        # Final insight
        insight = Text(
            "The time-average growth rate is NEGATIVE!",
            font_size=28, color=Colors.GOLD, weight=BOLD
        )
        insight.shift(DOWN * 2.8)

        self.play(Write(insight))

        self.wait(3)


# ═══════════════════════════════════════════════════════════════════════════════
# CHAPTER 5: THE PROFOUND IMPLICATIONS
# ═══════════════════════════════════════════════════════════════════════════════

class Chapter05_Implications(Scene):
    """
    The deep implications across physics, economics, and life.

    This is where we show why ergodicity matters for everything.
    """

    def construct(self):
        self.setup_scene()
        self.physics_implications()
        self.economics_implications()
        self.kelly_criterion()
        self.life_philosophy()

    def setup_scene(self):
        chapter_title = Text("Chapter 5", font_size=24, color=Colors.SOFT_BLUE)
        chapter_title.to_corner(UL, buff=0.5)

        chapter_name = Text("Profound Implications", font_size=32, color=Colors.BRIGHT_BLUE)
        chapter_name.next_to(chapter_title, DOWN, aligned_edge=LEFT)

        self.play(Write(chapter_title), Write(chapter_name))
        self.chapter_header = VGroup(chapter_title, chapter_name)

    def physics_implications(self):
        """Why statistical mechanics works"""

        title = Text("Why Physics Works", font_size=42, color=Colors.EMERALD)
        title.shift(UP * 2.5)

        self.play(Write(title))

        explanation = VGroup(
            Text("Statistical mechanics assumes ergodicity:", font_size=26),
            Text("", font_size=10),
            Text("• Gas molecules explore all states", font_size=24, color=Colors.SOFT_GREEN),
            Text("• One molecule's journey ≈ all molecules", font_size=24, color=Colors.SOFT_GREEN),
            Text("• Macroscopic properties are predictable", font_size=24, color=Colors.SOFT_GREEN),
            Text("", font_size=10),
            Text("This is why thermodynamics works!", font_size=26, color=Colors.EMERALD),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        explanation.shift(DOWN * 0.5)

        self.play(Write(explanation), run_time=3)

        self.wait(2)
        self.play(FadeOut(VGroup(title, explanation)))

    def economics_implications(self):
        """Why economics often fails"""

        title = Text("Why Economics Struggles", font_size=42, color=Colors.CORAL)
        title.shift(UP * 2.5)

        self.play(Write(title))

        explanation = VGroup(
            Text("Economics often ignores non-ergodicity:", font_size=26),
            Text("", font_size=10),
            Text("• Assumes representative agents", font_size=24, color=Colors.SOFT_RED),
            Text("• Uses expected value for decisions", font_size=24, color=Colors.SOFT_RED),
            Text("• Ignores that you only live once", font_size=24, color=Colors.SOFT_RED),
            Text("", font_size=10),
            Text("Result: policies that hurt real people", font_size=26, color=Colors.CORAL),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        explanation.shift(DOWN * 0.5)

        self.play(Write(explanation), run_time=3)

        self.wait(2)
        self.play(FadeOut(VGroup(title, explanation)))

    def kelly_criterion(self):
        """The Kelly criterion as optimal response"""

        title = Text("The Kelly Criterion", font_size=42, color=Colors.GOLD)
        subtitle = Text("Optimal betting in a non-ergodic world", font_size=24, color=Colors.SOFT_GOLD)
        subtitle.next_to(title, DOWN, buff=0.2)

        title_group = VGroup(title, subtitle)
        title_group.to_edge(UP, buff=0.5)

        self.play(Write(title), FadeIn(subtitle))

        # The formula
        formula_box = RoundedRectangle(
            width=8, height=2.5, corner_radius=0.2,
            color=Colors.GOLD, fill_opacity=0.1, stroke_width=2
        )
        formula_box.shift(UP * 0.3)

        formula = MathTex(
            r"f^* = \frac{p \cdot b - q}{b}",
            font_size=48, color=Colors.GOLD
        )
        formula.move_to(formula_box)

        legend = MathTex(
            r"p = P(\text{win}), \quad q = 1-p, \quad b = \text{payout odds}",
            font_size=24, color=Colors.SOFT_GOLD
        )
        legend.next_to(formula_box, DOWN, buff=0.3)

        self.play(Create(formula_box), Write(formula))
        self.play(Write(legend))

        # For our game
        example = VGroup(
            Text("For our coin flip game:", font_size=24, color=Colors.SOFT_WHITE),
            MathTex(r"f^* = \frac{0.5 \times 0.5 - 0.5}{0.5} \approx 0", font_size=28),
            Text("Kelly says: don't bet at all!", font_size=24, color=Colors.CORAL),
            Text("(Or bet a tiny fraction)", font_size=20, color=Colors.SOFT_RED),
        ).arrange(DOWN, buff=0.2)
        example.shift(DOWN * 2)

        self.play(FadeIn(example))

        self.wait(2)
        self.play(FadeOut(VGroup(title_group, formula_box, formula, legend, example)))

    def life_philosophy(self):
        """The philosophical implications"""

        title = Text("The Philosophy", font_size=42, color=Colors.BRIGHT_BLUE)
        title.to_edge(UP, buff=0.5)

        self.play(Write(title))

        insights = VGroup(
            Text("You don't live in parallel universes.", font_size=28),
            Text("You live ONE life, sequentially through time.", font_size=28),
            Text("", font_size=20),
            Text("The 'expected value' describes parallel possibilities.", font_size=26, color=Colors.VIOLET),
            Text("Your experience is a single thread through time.", font_size=26, color=Colors.EMERALD),
            Text("", font_size=20),
            Text("Survival is about time-average thinking.", font_size=28, color=Colors.GOLD),
            Text("Not ensemble-average hoping.", font_size=28, color=Colors.GOLD),
        ).arrange(DOWN, buff=0.25)

        self.play(Write(insights), run_time=5)

        self.wait(3)


# ═══════════════════════════════════════════════════════════════════════════════
# FINALE: THE REVELATION
# ═══════════════════════════════════════════════════════════════════════════════

class ChapterFinale_Revelation(Scene):
    """
    The powerful conclusion that brings it all together.
    """

    def construct(self):
        # The key question
        question = Text(
            "When you hear an 'expected value'...",
            font_size=36, color=Colors.SOFT_WHITE
        )
        question.shift(UP * 2)

        self.play(Write(question))
        self.wait(1)

        # The questions to ask
        ask = VGroup(
            Text("Ask yourself:", font_size=32, color=Colors.GOLD),
            Text("", font_size=15),
            Text("Is this the average I will experience?", font_size=28, color=Colors.EMERALD),
            Text("Or an average across possibilities I'll never live?", font_size=28, color=Colors.VIOLET),
        ).arrange(DOWN, buff=0.3)
        ask.next_to(question, DOWN, buff=0.8)

        self.play(Write(ask), run_time=3)

        self.wait(2)

        # Clear
        self.play(FadeOut(VGroup(question, ask)))

        # Final message
        final = Text(
            "ERGODICITY",
            font_size=96, color=Colors.BRIGHT_BLUE, weight=BOLD
        )
        self.play(Write(final), run_time=2)

        self.play(final.animate.shift(UP * 1.5))

        tagline = Text(
            "The distinction that changes everything.",
            font_size=32, color=Colors.GOLD
        )
        tagline.next_to(final, DOWN, buff=0.8)

        self.play(Write(tagline))

        # The deepest insight
        deepest = Text(
            "The average doesn't live anyone's life.\nYou live yours.",
            font_size=28, color=Colors.SOFT_WHITE,
            line_spacing=1.5
        )
        deepest.next_to(tagline, DOWN, buff=0.8)

        self.play(Write(deepest), run_time=2)

        self.wait(4)


# ═══════════════════════════════════════════════════════════════════════════════
# RENDER INSTRUCTIONS
# ═══════════════════════════════════════════════════════════════════════════════

"""
RENDER COMMANDS:

Preview (fast, low quality):
    manim -pql ergodicity_masterpiece.py Chapter00_CinematicOpening
    manim -pql ergodicity_masterpiece.py Chapter01_TheParadox
    manim -pql ergodicity_masterpiece.py Chapter02_TwoAverages
    manim -pql ergodicity_masterpiece.py Chapter03_SeeingErgodicity
    manim -pql ergodicity_masterpiece.py Chapter04_MathematicalHeart
    manim -pql ergodicity_masterpiece.py Chapter05_Implications
    manim -pql ergodicity_masterpiece.py ChapterFinale_Revelation

Production quality (1080p):
    manim -qh ergodicity_masterpiece.py Chapter00_CinematicOpening

4K quality:
    manim -qk ergodicity_masterpiece.py Chapter00_CinematicOpening

Full video render script:
    ./render_all.sh hd
"""
