"""
ADVANCED ANIMATION EFFECTS LIBRARY
Cinematic-quality effects for 3Blue1Brown-style videos

This module provides:
- Glow effects and auras
- Particle systems
- Smooth camera movements
- Custom rate functions
- Trail effects
- Dynamic color transitions
- Text reveals and effects
"""

from manim import *
import numpy as np
from typing import Callable, List, Tuple, Optional
from functools import partial

# ═══════════════════════════════════════════════════════════════════════════════
# ENHANCED COLOR PALETTE
# ═══════════════════════════════════════════════════════════════════════════════

class Colors:
    """Carefully curated color palette for mathematical visualization"""

    # Primary blues (trust, depth, mathematics)
    DEEP_BLUE = "#1a237e"
    BRIGHT_BLUE = "#58C4DD"
    SOFT_BLUE = "#82b1ff"
    CYAN = "#00bcd4"

    # Greens (growth, positive, ergodic)
    EMERALD = "#2ecc71"
    SOFT_GREEN = "#81c784"
    DARK_GREEN = "#1b5e20"

    # Reds/Oranges (warning, loss, non-ergodic)
    CORAL = "#ff6b6b"
    SOFT_RED = "#ef5350"
    AMBER = "#ffb300"

    # Purples (mystery, ensemble)
    VIOLET = "#9c27b0"
    SOFT_PURPLE = "#b39ddb"
    DEEP_PURPLE = "#4a148c"

    # Golds (importance, highlight)
    GOLD = "#ffd700"
    SOFT_GOLD = "#ffe082"

    # Neutrals
    CREAM = "#fafafa"
    SOFT_WHITE = "#e8eaf6"
    CHARCOAL = "#263238"

    # Background gradients
    BG_DARK = "#0d1117"
    BG_MEDIUM = "#161b22"
    BG_ACCENT = "#1a1a2e"


# ═══════════════════════════════════════════════════════════════════════════════
# CUSTOM RATE FUNCTIONS
# ═══════════════════════════════════════════════════════════════════════════════

def smooth_step(t: float) -> float:
    """Smoother step function with zero first and second derivatives at endpoints"""
    return t * t * t * (t * (6 * t - 15) + 10)

def elastic_out(t: float) -> float:
    """Elastic bounce at the end"""
    if t == 0 or t == 1:
        return t
    p = 0.3
    s = p / 4
    return pow(2, -10 * t) * np.sin((t - s) * (2 * np.pi) / p) + 1

def bounce_out(t: float) -> float:
    """Bouncing effect at the end"""
    if t < 1/2.75:
        return 7.5625 * t * t
    elif t < 2/2.75:
        t -= 1.5/2.75
        return 7.5625 * t * t + 0.75
    elif t < 2.5/2.75:
        t -= 2.25/2.75
        return 7.5625 * t * t + 0.9375
    else:
        t -= 2.625/2.75
        return 7.5625 * t * t + 0.984375

def anticipate(t: float) -> float:
    """Pull back before moving forward"""
    return t * t * ((2.5 + 1) * t - 2.5)

def overshoot(t: float) -> float:
    """Overshoot and come back"""
    t = t - 1
    return t * t * ((2.5 + 1) * t + 2.5) + 1

def expo_out(t: float) -> float:
    """Exponential ease out"""
    return 1 if t == 1 else 1 - pow(2, -10 * t)

def expo_in(t: float) -> float:
    """Exponential ease in"""
    return 0 if t == 0 else pow(2, 10 * (t - 1))


# ═══════════════════════════════════════════════════════════════════════════════
# GLOW AND AURA EFFECTS
# ═══════════════════════════════════════════════════════════════════════════════

class GlowingObject(VGroup):
    """Wrap any mobject with a beautiful glow effect"""

    def __init__(
        self,
        mobject: Mobject,
        glow_color: str = Colors.BRIGHT_BLUE,
        n_layers: int = 20,
        max_radius: float = 0.3,
        opacity_falloff: float = 2.0,
        **kwargs
    ):
        super().__init__(**kwargs)

        # Create glow layers (back to front)
        for i in range(n_layers, 0, -1):
            t = i / n_layers
            radius = max_radius * t
            opacity = (1 - t) ** opacity_falloff * 0.5

            glow_layer = mobject.copy()
            glow_layer.set_stroke(glow_color, width=radius * 20, opacity=opacity)
            glow_layer.set_fill(opacity=0)
            self.add(glow_layer)

        # Add the main object on top
        self.add(mobject.copy())
        self.main_object = mobject


class PulsatingGlow(Animation):
    """Makes an object pulse with a glowing effect"""

    def __init__(
        self,
        mobject: Mobject,
        glow_color: str = Colors.GOLD,
        pulse_rate: float = 2.0,
        max_glow: float = 0.5,
        **kwargs
    ):
        self.glow_color = glow_color
        self.pulse_rate = pulse_rate
        self.max_glow = max_glow
        super().__init__(mobject, **kwargs)

    def interpolate_mobject(self, alpha: float) -> None:
        pulse = (1 + np.sin(2 * np.pi * self.pulse_rate * alpha)) / 2
        glow_width = self.max_glow * pulse * 20

        self.mobject.set_stroke(
            self.glow_color,
            width=glow_width,
            opacity=pulse * 0.5
        )


def create_glow_dot(
    center: np.ndarray,
    color: str = Colors.GOLD,
    radius: float = 0.15,
    glow_radius: float = 0.4,
    n_layers: int = 15
) -> VGroup:
    """Create a dot with a soft glowing aura"""
    group = VGroup()

    for i in range(n_layers, 0, -1):
        t = i / n_layers
        r = radius + (glow_radius - radius) * t
        opacity = (1 - t) ** 2 * 0.6

        layer = Circle(radius=r, color=color, fill_opacity=opacity, stroke_width=0)
        layer.move_to(center)
        group.add(layer)

    # Core dot
    core = Dot(center, color=color, radius=radius)
    group.add(core)

    return group


# ═══════════════════════════════════════════════════════════════════════════════
# PARTICLE SYSTEMS
# ═══════════════════════════════════════════════════════════════════════════════

class Particle:
    """Single particle with physics properties"""

    def __init__(
        self,
        position: np.ndarray,
        velocity: np.ndarray,
        color: str,
        radius: float = 0.05,
        lifetime: float = float('inf'),
        mass: float = 1.0
    ):
        self.position = position.copy()
        self.velocity = velocity.copy()
        self.color = color
        self.radius = radius
        self.lifetime = lifetime
        self.age = 0.0
        self.mass = mass
        self.alive = True


class ParticleSystem(VGroup):
    """Advanced particle system for beautiful effects"""

    def __init__(
        self,
        n_particles: int = 100,
        spawn_point: np.ndarray = ORIGIN,
        spawn_radius: float = 0.5,
        velocity_range: Tuple[float, float] = (0.5, 2.0),
        colors: List[str] = None,
        particle_radius: float = 0.03,
        lifetime_range: Tuple[float, float] = (1.0, 3.0),
        gravity: np.ndarray = None,
        **kwargs
    ):
        super().__init__(**kwargs)

        self.particles: List[Particle] = []
        self.spawn_point = spawn_point
        self.spawn_radius = spawn_radius
        self.velocity_range = velocity_range
        self.colors = colors or [Colors.BRIGHT_BLUE, Colors.CYAN, Colors.SOFT_BLUE]
        self.particle_radius = particle_radius
        self.lifetime_range = lifetime_range
        self.gravity = gravity if gravity is not None else np.array([0, 0, 0])

        # Create initial particles
        for _ in range(n_particles):
            self._spawn_particle()

        self._update_mobjects()

    def _spawn_particle(self) -> None:
        # Random position within spawn radius
        angle = np.random.uniform(0, 2 * np.pi)
        r = np.sqrt(np.random.uniform(0, 1)) * self.spawn_radius
        offset = np.array([r * np.cos(angle), r * np.sin(angle), 0])
        position = self.spawn_point + offset

        # Random velocity
        speed = np.random.uniform(*self.velocity_range)
        vel_angle = np.random.uniform(0, 2 * np.pi)
        vel_z = np.random.uniform(-0.5, 0.5)
        velocity = speed * np.array([np.cos(vel_angle), np.sin(vel_angle), vel_z])

        # Random color and lifetime
        color = np.random.choice(self.colors)
        lifetime = np.random.uniform(*self.lifetime_range)

        particle = Particle(position, velocity, color, self.particle_radius, lifetime)
        self.particles.append(particle)

    def _update_mobjects(self) -> None:
        self.submobjects = []
        for p in self.particles:
            if p.alive:
                opacity = 1 - (p.age / p.lifetime) if p.lifetime < float('inf') else 1
                dot = Dot(p.position, color=p.color, radius=p.radius)
                dot.set_opacity(opacity)
                self.add(dot)

    def update_particles(self, dt: float) -> None:
        """Update particle positions and states"""
        for p in self.particles:
            if not p.alive:
                continue

            # Apply gravity
            p.velocity += self.gravity * dt

            # Update position
            p.position += p.velocity * dt

            # Age particle
            p.age += dt
            if p.age >= p.lifetime:
                p.alive = False

        # Remove dead particles
        self.particles = [p for p in self.particles if p.alive]
        self._update_mobjects()


class ParticleExplosion(Animation):
    """Particles exploding outward from a point"""

    def __init__(
        self,
        center: np.ndarray,
        n_particles: int = 50,
        colors: List[str] = None,
        max_radius: float = 3.0,
        **kwargs
    ):
        self.center = center
        self.n_particles = n_particles
        self.colors = colors or [Colors.GOLD, Colors.AMBER, Colors.SOFT_GOLD]
        self.max_radius = max_radius

        # Pre-compute particle trajectories
        self.trajectories = []
        for _ in range(n_particles):
            angle = np.random.uniform(0, 2 * np.pi)
            speed = np.random.uniform(0.5, 1.0) * max_radius
            direction = np.array([np.cos(angle), np.sin(angle), 0])
            self.trajectories.append((direction, speed, np.random.choice(self.colors)))

        particles = VGroup(*[
            Dot(center, color=c, radius=0.05)
            for _, _, c in self.trajectories
        ])

        super().__init__(particles, **kwargs)

    def interpolate_mobject(self, alpha: float) -> None:
        eased = smooth_step(alpha)
        opacity = 1 - alpha

        for i, (dot, (direction, speed, color)) in enumerate(
            zip(self.mobject.submobjects, self.trajectories)
        ):
            pos = self.center + direction * speed * eased
            dot.move_to(pos)
            dot.set_opacity(opacity)


# ═══════════════════════════════════════════════════════════════════════════════
# TEXT EFFECTS
# ═══════════════════════════════════════════════════════════════════════════════

class TypewriterText(Animation):
    """Text appearing character by character"""

    def __init__(self, text_mobject: Text, cursor: bool = True, **kwargs):
        self.text_mobject = text_mobject
        self.cursor = cursor
        self.original_text = text_mobject.text
        super().__init__(text_mobject, **kwargs)

    def interpolate_mobject(self, alpha: float) -> None:
        n_chars = len(self.original_text)
        visible_chars = int(alpha * n_chars)

        for i, char in enumerate(self.mobject):
            if i < visible_chars:
                char.set_opacity(1)
            else:
                char.set_opacity(0)


class RevealText(Animation):
    """Text revealed with a sweeping effect"""

    def __init__(
        self,
        text_mobject: Mobject,
        direction: np.ndarray = RIGHT,
        **kwargs
    ):
        self.direction = direction
        super().__init__(text_mobject, **kwargs)

        # Store original positions
        self.original_positions = [m.get_center() for m in text_mobject]

    def interpolate_mobject(self, alpha: float) -> None:
        eased = smooth_step(alpha)

        for i, (submob, orig_pos) in enumerate(
            zip(self.mobject.submobjects, self.original_positions)
        ):
            # Calculate reveal threshold based on position
            proj = np.dot(orig_pos, self.direction)
            min_proj = min(np.dot(p, self.direction) for p in self.original_positions)
            max_proj = max(np.dot(p, self.direction) for p in self.original_positions)

            if max_proj == min_proj:
                threshold = 0
            else:
                threshold = (proj - min_proj) / (max_proj - min_proj)

            # Reveal based on threshold
            if eased > threshold:
                local_alpha = min(1, (eased - threshold) * 3)
                submob.set_opacity(local_alpha)
            else:
                submob.set_opacity(0)


# ═══════════════════════════════════════════════════════════════════════════════
# TRAIL AND PATH EFFECTS
# ═══════════════════════════════════════════════════════════════════════════════

class TrailEffect(VGroup):
    """Creates a fading trail behind a moving object"""

    def __init__(
        self,
        mobject: Mobject,
        trail_length: int = 20,
        trail_color: str = None,
        fade_rate: float = 0.9,
        **kwargs
    ):
        super().__init__(**kwargs)

        self.tracked_mobject = mobject
        self.trail_length = trail_length
        self.trail_color = trail_color or mobject.get_color()
        self.fade_rate = fade_rate
        self.positions: List[np.ndarray] = []

    def update_trail(self) -> None:
        """Call this each frame to update the trail"""
        current_pos = self.tracked_mobject.get_center()
        self.positions.append(current_pos.copy())

        if len(self.positions) > self.trail_length:
            self.positions.pop(0)

        # Rebuild trail
        self.submobjects = []
        for i, pos in enumerate(self.positions):
            opacity = (i / len(self.positions)) ** self.fade_rate
            dot = Dot(pos, color=self.trail_color, radius=0.03)
            dot.set_opacity(opacity)
            self.add(dot)


class GlowingPath(VMobject):
    """A path with a glowing effect"""

    def __init__(
        self,
        points: List[np.ndarray],
        glow_color: str = Colors.BRIGHT_BLUE,
        stroke_color: str = Colors.SOFT_WHITE,
        glow_width: float = 20,
        stroke_width: float = 3,
        n_glow_layers: int = 10,
        **kwargs
    ):
        super().__init__(**kwargs)

        # Create glow layers
        for i in range(n_glow_layers, 0, -1):
            t = i / n_glow_layers
            width = glow_width * t
            opacity = (1 - t) ** 2 * 0.3

            glow = VMobject(
                stroke_color=glow_color,
                stroke_width=width,
                stroke_opacity=opacity
            )
            glow.set_points_smoothly(points)
            self.add(glow)

        # Main stroke
        main = VMobject(
            stroke_color=stroke_color,
            stroke_width=stroke_width
        )
        main.set_points_smoothly(points)
        self.add(main)


# ═══════════════════════════════════════════════════════════════════════════════
# NUMBER AND VALUE ANIMATIONS
# ═══════════════════════════════════════════════════════════════════════════════

class CountingAnimation(Animation):
    """Smoothly animate a number counting up or down"""

    def __init__(
        self,
        decimal_number: DecimalNumber,
        start_value: float,
        end_value: float,
        **kwargs
    ):
        self.start_value = start_value
        self.end_value = end_value
        super().__init__(decimal_number, **kwargs)

    def interpolate_mobject(self, alpha: float) -> None:
        value = self.start_value + (self.end_value - self.start_value) * smooth_step(alpha)
        self.mobject.set_value(value)


# ═══════════════════════════════════════════════════════════════════════════════
# GEOMETRIC TRANSFORMATIONS
# ═══════════════════════════════════════════════════════════════════════════════

class MorphShape(Animation):
    """Smoothly morph one shape into another"""

    def __init__(
        self,
        source: VMobject,
        target: VMobject,
        **kwargs
    ):
        self.target = target
        self.source_points = source.get_points().copy()
        self.target_points = target.get_points().copy()

        # Align number of points
        if len(self.source_points) != len(self.target_points):
            # Resample to match
            n = max(len(self.source_points), len(self.target_points))
            self.source_points = self._resample_points(self.source_points, n)
            self.target_points = self._resample_points(self.target_points, n)

        super().__init__(source, **kwargs)

    def _resample_points(self, points: np.ndarray, n: int) -> np.ndarray:
        if len(points) == 0:
            return np.zeros((n, 3))

        indices = np.linspace(0, len(points) - 1, n)
        return np.array([points[int(i)] for i in indices])

    def interpolate_mobject(self, alpha: float) -> None:
        eased = smooth_step(alpha)
        new_points = (1 - eased) * self.source_points + eased * self.target_points
        self.mobject.set_points(new_points)


# ═══════════════════════════════════════════════════════════════════════════════
# CAMERA UTILITIES
# ═══════════════════════════════════════════════════════════════════════════════

def smooth_camera_move(
    scene: Scene,
    target_center: np.ndarray,
    target_width: float = None,
    duration: float = 2.0
) -> None:
    """Smoothly move the camera to focus on a point"""
    if hasattr(scene.camera, 'frame'):
        animations = [
            scene.camera.frame.animate.move_to(target_center)
        ]
        if target_width:
            animations.append(
                scene.camera.frame.animate.set_width(target_width)
            )
        scene.play(*animations, run_time=duration, rate_func=smooth_step)


# ═══════════════════════════════════════════════════════════════════════════════
# UTILITY FUNCTIONS
# ═══════════════════════════════════════════════════════════════════════════════

def create_gradient_background(
    top_color: str = Colors.BG_DARK,
    bottom_color: str = Colors.BG_MEDIUM,
    width: float = 16,
    height: float = 9
) -> Rectangle:
    """Create a gradient background rectangle"""
    bg = Rectangle(
        width=width, height=height,
        fill_opacity=1,
        stroke_width=0
    )
    bg.set_color([top_color, bottom_color])
    return bg


def create_spotlight(
    center: np.ndarray,
    radius: float = 2.0,
    color: str = Colors.SOFT_WHITE,
    n_layers: int = 20
) -> VGroup:
    """Create a spotlight effect"""
    spotlight = VGroup()

    for i in range(n_layers):
        t = i / n_layers
        r = radius * (1 - t)
        opacity = t ** 2 * 0.3

        circle = Circle(
            radius=r,
            color=color,
            fill_opacity=opacity,
            stroke_width=0
        )
        circle.move_to(center)
        spotlight.add(circle)

    return spotlight


def lerp_color(color1: str, color2: str, t: float) -> str:
    """Linearly interpolate between two colors"""
    c1 = color_to_rgb(color1)
    c2 = color_to_rgb(color2)
    result = (1 - t) * np.array(c1) + t * np.array(c2)
    return rgb_to_color(result)
