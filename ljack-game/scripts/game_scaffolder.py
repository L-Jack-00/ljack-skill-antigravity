#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
[LJack Game Protocol v1.6.0] Multi-Engine Game Scaffolder
=========================================================
Instantly generates structured Game Harness scaffolding
across 5 major engine ecosystems:
  1. Pygame (Python 2D / 2.5D with F1 Live Tuner, Audio Safety & Dummy Headless Guard)
  2. Tauri + HTML5 (Canvas / WebGL with Accumulator Loop, WebAudio Gesture Guard & Node Headless Runner)
  3. Godot Engine 4.x (GDScript with Headless 10k-Tick Rig, AudioServer Bus & CanvasLayer F1 Tuner)
  4. Rust + Python Hybrid (High-Speed Rust Core Simulation + Python Pygame Display & Audio Rig)
  5. LÖVE / Love2D (Pure Lua 60Hz Core + data/ui_layout.json F1/F2/F5 Tuner + Tiled .tmj Map)

Usage:
    python game_scaffolder.py <target_dir> --type pygame|tauri|godot|rust_pygame|love2d [--title "MyGame"]
"""

import os
import sys
import argparse

# UTF-8 Output Guard for Windows CP949 consoles
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

# ═══════════════════════════════════════════════════════════════════════════
# 1. PYGAME TEMPLATES
# ═══════════════════════════════════════════════════════════════════════════

TEMPLATE_PYGAME_STATE = '''# -*- coding: utf-8 -*-
from dataclasses import dataclass, field
from enum import Enum, auto
from typing import List, Tuple

class GamePhase(Enum):
    TITLE = auto()
    PLAYING = auto()
    PAUSED = auto()
    GAME_OVER = auto()
    VICTORY = auto()

@dataclass
class Platform:
    x: float
    y: float
    w: float
    h: float

@dataclass
class PlayerState:
    x: float = 100.0
    y: float = 400.0
    vx: float = 0.0
    vy: float = 0.0
    w: float = 32.0
    h: float = 48.0
    is_grounded: bool = False
    coyote_timer: int = 0
    jump_buffer_timer: int = 0
    hp: int = 100
    score: int = 0

@dataclass
class GameWorld:
    tick_count: int = 0
    phase: GamePhase = GamePhase.TITLE
    player: PlayerState = field(default_factory=PlayerState)
    
    # Live Game-Feel Tuning Parameters (F1/F2)
    gravity: float = 0.55
    speed: float = 5.20
    jump_strength: float = -11.50
    coyote_ticks_max: int = 6
    jump_buffer_ticks_max: int = 6
    fall_multiplier: float = 1.60
    
    level_bounds: Tuple[float, float, float, float] = (0, 0, 800, 600)
    platforms: List[Platform] = field(default_factory=lambda: [
        Platform(0, 520, 800, 80),
        Platform(200, 420, 140, 20),
        Platform(400, 320, 140, 20),
        Platform(600, 230, 120, 20),
    ])
'''

TEMPLATE_PYGAME_SIM = '''# -*- coding: utf-8 -*-
from typing import Set
from .state import GameWorld, GamePhase, Platform

class GameEngine:
    def __init__(self, world: GameWorld = None):
        self.world = world or GameWorld()

    def step_tick(self, active_inputs: Set[str]) -> GameWorld:
        w = self.world
        w.tick_count += 1
        if w.phase != GamePhase.PLAYING:
            return w

        p = w.player
        if "LEFT" in active_inputs: p.vx = -w.speed
        elif "RIGHT" in active_inputs: p.vx = w.speed
        else: p.vx = 0.0
        p.x += p.vx

        if p.is_grounded: p.coyote_timer = w.coyote_ticks_max
        elif p.coyote_timer > 0: p.coyote_timer -= 1

        if "JUMP" in active_inputs: p.jump_buffer_timer = w.jump_buffer_ticks_max
        elif p.jump_buffer_timer > 0: p.jump_buffer_timer -= 1

        if p.jump_buffer_timer > 0 and (p.is_grounded or p.coyote_timer > 0):
            p.vy = w.jump_strength
            p.is_grounded = False
            p.coyote_timer = 0
            p.jump_buffer_timer = 0

        eff_gravity = w.gravity * w.fall_multiplier if p.vy > 0 else w.gravity
        p.vy += eff_gravity
        p.y += p.vy

        p.is_grounded = False
        for plat in w.platforms:
            if p.vy >= 0:
                prev_bottom = (p.y - p.vy) + p.h
                curr_bottom = p.y + p.h
                if prev_bottom <= plat.y + 4 and curr_bottom >= plat.y:
                    if p.x + p.w > plat.x and p.x < plat.x + plat.w:
                        p.y = plat.y - p.h
                        p.vy = 0.0
                        p.is_grounded = True
                        break

        bx1, by1, bx2, by2 = w.level_bounds
        p.x = max(bx1, min(p.x, bx2 - p.w))
        return w
'''

TEMPLATE_PYGAME_TEST = '''# -*- coding: utf-8 -*-
import os
import sys
import time
import unittest

os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from src.core.state import GameWorld, GamePhase
from src.core.simulation import GameEngine

class TestGameHeadlessSim(unittest.TestCase):
    def test_01_deterministic_landing(self):
        world = GameWorld()
        world.phase = GamePhase.PLAYING
        engine = GameEngine(world)
        for _ in range(60): engine.step_tick(set())
        self.assertTrue(world.player.is_grounded)
        self.assertEqual(world.player.vy, 0.0)

    def test_02_stress_10000_ticks(self):
        world = GameWorld()
        world.phase = GamePhase.PLAYING
        engine = GameEngine(world)
        start = time.perf_counter()
        for i in range(10000):
            engine.step_tick({"RIGHT", "JUMP"} if i % 10 == 0 else set())
        elapsed = time.perf_counter() - start
        self.assertEqual(world.tick_count, 10000)
        self.assertLess(elapsed, 0.5)

if __name__ == '__main__':
    suite = unittest.TestLoader().loadTestsFromTestCase(TestGameHeadlessSim)
    sys.exit(0 if unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful() else 1)
'''

TEMPLATE_PYGAME_AUDIO = '''# -*- coding: utf-8 -*-
"""
Audio Safety & Sound Runtime Harness (Pygame Dummy Fallback + 3-Bus Volume)
"""
import os
import pygame

class AudioHarness:
    def __init__(self):
        self.audio_available = False
        self.master_vol = 1.0
        self.bgm_vol = 0.8
        self.sfx_vol = 1.0
        self.sfx_cooldowns = {}
        try:
            pygame.mixer.pre_init(44100, -16, 2, 512)
            pygame.mixer.init()
            pygame.mixer.set_num_channels(16)
            self.audio_available = True
        except pygame.error:
            os.environ["SDL_AUDIODRIVER"] = "dummy"
            self.audio_available = False

    def set_volume(self, master=1.0, bgm=0.8, sfx=1.0):
        self.master_vol = max(0.0, min(1.0, master))
        self.bgm_vol = max(0.0, min(1.0, bgm))
        self.sfx_vol = max(0.0, min(1.0, sfx))
        if self.audio_available:
            pygame.mixer.music.set_volume(self.master_vol * self.bgm_vol)

    def play_bgm(self, file_path: str, loop: bool = True, fade_ms: int = 1000):
        if not self.audio_available or not os.path.exists(file_path):
            return
        try:
            pygame.mixer.music.fadeout(fade_ms)
            pygame.mixer.music.load(file_path)
            pygame.mixer.music.set_volume(self.master_vol * self.bgm_vol)
            pygame.mixer.music.play(-1 if loop else 0, fade_ms=fade_ms)
        except Exception:
            pass
'''

# ═══════════════════════════════════════════════════════════════════════════
# 2. TAURI + HTML5 TEMPLATES
# ═══════════════════════════════════════════════════════════════════════════

TEMPLATE_TAURI_STATE_JS = '''// src/core/state.js
export const GamePhase = {
    TITLE: "TITLE",
    PLAYING: "PLAYING",
    PAUSED: "PAUSED",
    GAME_OVER: "GAME_OVER",
    VICTORY: "VICTORY"
};

export class GameWorld {
    constructor() {
        this.tickCount = 0;
        this.phase = GamePhase.PLAYING;
        this.player = {
            x: 100, y: 350, vx: 0, vy: 0,
            w: 32, h: 48, isGrounded: false,
            coyoteTimer: 0, jumpBufferTimer: 0,
            hp: 100, score: 0
        };
        // Live Game-Feel Tuning Parameters
        this.gravity = 0.55;
        this.speed = 5.20;
        this.jumpStrength = -11.50;
        this.fallMultiplier = 1.60;
        this.coyoteMax = 6;
        this.jumpBufferMax = 6;

        this.platforms = [
            { x: 0, y: 520, w: 800, h: 80 },
            { x: 200, y: 420, w: 140, h: 20 },
            { x: 400, y: 320, w: 140, h: 20 },
            { x: 600, y: 230, w: 120, h: 20 },
        ];
    }
}
'''

TEMPLATE_TAURI_SIM_JS = '''// src/core/simulation.js
export class GameEngine {
    constructor(world) {
        this.world = world;
    }

    stepTick(activeInputs) {
        const w = this.world;
        w.tickCount += 1;
        if (w.phase !== "PLAYING") return w;

        const p = w.player;
        if (activeInputs.has("LEFT")) p.vx = -w.speed;
        else if (activeInputs.has("RIGHT")) p.vx = w.speed;
        else p.vx = 0.0;
        p.x += p.vx;

        if (p.isGrounded) p.coyoteTimer = w.coyoteMax;
        else if (p.coyoteTimer > 0) p.coyoteTimer -= 1;

        if (activeInputs.has("JUMP")) p.jumpBufferTimer = w.jumpBufferMax;
        else if (p.jumpBufferTimer > 0) p.jumpBufferTimer -= 1;

        if (p.jumpBufferTimer > 0 && (p.isGrounded || p.coyoteTimer > 0)) {
            p.vy = w.jumpStrength;
            p.isGrounded = false;
            p.coyoteTimer = 0;
            p.jumpBufferTimer = 0;
        }

        const effGravity = p.vy > 0 ? w.gravity * w.fallMultiplier : w.gravity;
        p.vy += effGravity;
        p.y += p.vy;

        p.isGrounded = false;
        for (const plat of w.platforms) {
            if (p.vy >= 0) {
                const prevBottom = (p.y - p.vy) + p.h;
                const currBottom = p.y + p.h;
                if (prevBottom <= plat.y + 4 && currBottom >= plat.y) {
                    if (p.x + p.w > plat.x && p.x < plat.x + plat.w) {
                        p.y = plat.y - p.h;
                        p.vy = 0.0;
                        p.isGrounded = true;
                        break;
                    }
                }
            }
        }
        return w;
    }
}
'''

TEMPLATE_TAURI_INDEX_HTML = '''<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <title>__GAME_TITLE__</title>
    <style>
        body { margin: 0; background: #0f172a; display: flex; flex-direction: column; align-items: center; justify-content: center; height: 100vh; overflow: hidden; font-family: monospace; }
        #canvas-wrap { position: relative; width: 800px; height: 600px; box-shadow: 0 10px 30px rgba(0,0,0,0.6); border: 2px solid #334155; }
        canvas { background: #1e293b; display: block; }
        #tuner-overlay { display: none; position: absolute; top: 15px; left: 15px; width: 340px; background: rgba(15, 23, 42, 0.92); border: 2px solid #ec4899; border-radius: 8px; padding: 16px; color: #f8fafc; z-index: 100; }
        .tuner-row { display: flex; justify-content: space-between; margin: 8px 0; }
        .tuner-title { font-weight: bold; color: #f472b6; margin-bottom: 12px; }
    </style>
</head>
<body>
    <div id="canvas-wrap">
        <canvas id="gameCanvas" width="800" height="600"></canvas>
        <div id="tuner-overlay">
            <div class="tuner-title">🕹️ LIVE GAME-FEEL TUNER (F1)</div>
            <div class="tuner-row"><span>Gravity:</span><input type="range" id="t-grav" min="0.1" max="1.5" step="0.05"><span id="v-grav"></span></div>
            <div class="tuner-row"><span>Speed:</span><input type="range" id="t-spd" min="1" max="12" step="0.5"><span id="v-spd"></span></div>
            <div class="tuner-row"><span>Jump:</span><input type="range" id="t-jmp" min="-20" max="-5" step="0.5"><span id="v-jmp"></span></div>
            <div style="font-size: 11px; color: #34d399; margin-top: 10px;">[F2]: Auto-saved to LocalStorage/Tauri</div>
        </div>
    </div>
    <script type="module">
        import { GameWorld } from './src/core/state.js';
        import { GameEngine } from './src/core/simulation.js';

        const canvas = document.getElementById('gameCanvas');
        const ctx = canvas.getContext('2d');
        const world = new GameWorld();
        const engine = new GameEngine(world);

        // Load saved balance
        const saved = localStorage.getItem("game_balance");
        if (saved) Object.assign(world, JSON.parse(saved));

        const activeInputs = new Set();
        window.addEventListener('keydown', (e) => {
            if (e.key === 'a' || e.key === 'ArrowLeft') activeInputs.add("LEFT");
            if (e.key === 'd' || e.key === 'ArrowRight') activeInputs.add("RIGHT");
            if (e.key === ' ') activeInputs.add("JUMP");
            if (e.key === 'F1') {
                const t = document.getElementById('tuner-overlay');
                t.style.display = t.style.display === 'block' ? 'none' : 'block';
            }
            if (e.key === 'F2') {
                localStorage.setItem("game_balance", JSON.stringify({
                    gravity: world.gravity, speed: world.speed, jumpStrength: world.jumpStrength
                }));
                alert("Game-Feel saved to disk/localStorage!");
            }
        });
        window.addEventListener('keyup', (e) => {
            if (e.key === 'a' || e.key === 'ArrowLeft') activeInputs.delete("LEFT");
            if (e.key === 'd' || e.key === 'ArrowRight') activeInputs.delete("RIGHT");
            if (e.key === ' ') activeInputs.delete("JUMP");
        });

        // Accumulator 60Hz Fixed Game Loop (Pillar 1)
        const FIXED_DT = 1 / 60;
        let accumulator = 0;
        let lastTime = performance.now();

        function loop(now) {
            const dt = Math.min((now - lastTime) / 1000, 0.25);
            lastTime = now;
            accumulator += dt;

            while (accumulator >= FIXED_DT) {
                engine.stepTick(activeInputs);
                accumulator -= FIXED_DT;
            }

            // Draw
            ctx.fillStyle = "#1e293b";
            ctx.fillRect(0, 0, 800, 600);
            ctx.fillStyle = "#64748b";
            for (const p of world.platforms) ctx.fillRect(p.x, p.y, p.w, p.h);
            ctx.fillStyle = world.player.isGrounded ? "#38bdf8" : "#fbbf24";
            ctx.fillRect(world.player.x, world.player.y, world.player.w, world.player.h);

            ctx.fillStyle = "#94a3b8";
            ctx.font = "14px monospace";
            ctx.fillText(`Tick: ${world.tickCount} | Press [F1] for Live Tuner`, 15, 25);

            requestAnimationFrame(loop);
        }
        requestAnimationFrame(loop);
    </script>
</body>
</html>
'''

TEMPLATE_TAURI_HEADLESS_TEST_JS = '''// tests/test_sim_headless.js
// Node.js Headless 10,000-Tick Simulator Rig
import { GameWorld } from '../src/core/state.js';
import { GameEngine } from '../src/core/simulation.js';

console.log("=================================================================");
console.log(" [LJack Game Protocol] Tauri/HTML5 Headless 10k-Tick Rig");
console.log("=================================================================");

const world = new GameWorld();
const engine = new GameEngine(world);

const start = performance.now();
for (let i = 0; i < 10000; i++) {
    const inputs = new Set();
    if (i % 8 === 0) inputs.add("JUMP");
    if (i % 2 === 0) inputs.add("RIGHT");
    engine.stepTick(inputs);
}
const elapsed = performance.now() - start;

console.log(`[PASS] 10,000 Ticks simulated in ${elapsed.toFixed(1)} ms (${(10000/(elapsed/1000)).toFixed(0)} ticks/sec)`);
console.log(`[STATE] Grounded: ${world.player.isGrounded} | Y: ${world.player.y.toFixed(1)} | X: ${world.player.x.toFixed(1)}`);
console.log("=================================================================");
if (elapsed > 500) process.exit(1);
process.exit(0);
'''

TEMPLATE_TAURI_AUDIO_JS = '''// src/core/audio.js
/**
 * WebAudio 3-Bus Harness with User Gesture Unlock & Tab Focus Mute
 */
export class WebAudioHarness {
    constructor() {
        this.ctx = null;
        this.masterGain = null;
        this.bgmGain = null;
        this.sfxGain = null;
        this.isUnlocked = false;

        const AudioCtx = window.AudioContext || window.webkitAudioContext;
        if (AudioCtx) {
            this.ctx = new AudioCtx();
            this.masterGain = this.ctx.createGain();
            this.bgmGain = this.ctx.createGain();
            this.sfxGain = this.ctx.createGain();

            this.bgmGain.connect(this.masterGain);
            this.sfxGain.connect(this.masterGain);
            this.masterGain.connect(this.ctx.destination);

            this.masterGain.gain.value = 1.0;
            this.bgmGain.gain.value = 0.8;
            this.sfxGain.gain.value = 1.0;
        }

        this._attachGestureUnlock();
        document.addEventListener("visibilitychange", () => {
            if (document.hidden && this.ctx && this.ctx.state === "running") {
                this.ctx.suspend();
            } else if (!document.hidden && this.ctx && this.isUnlocked && this.ctx.state === "suspended") {
                this.ctx.resume();
            }
        });
    }

    _attachGestureUnlock() {
        const unlock = () => {
            if (this.ctx && this.ctx.state === "suspended") {
                this.ctx.resume().then(() => { this.isUnlocked = true; });
            } else {
                this.isUnlocked = true;
            }
            window.removeEventListener("pointerdown", unlock);
            window.removeEventListener("keydown", unlock);
        };
        window.addEventListener("pointerdown", unlock, { once: true });
        window.addEventListener("keydown", unlock, { once: true });
    }

    setVolume(master = 1.0, bgm = 0.8, sfx = 1.0) {
        if (!this.ctx) return;
        const now = this.ctx.currentTime;
        this.masterGain.gain.linearRampToValueAtTime(master, now + 0.02);
        this.bgmGain.gain.linearRampToValueAtTime(bgm, now + 0.02);
        this.sfxGain.gain.linearRampToValueAtTime(sfx, now + 0.02);
    }
}
'''

# ═══════════════════════════════════════════════════════════════════════════
# 3. GODOT ENGINE 4.x TEMPLATES
# ═══════════════════════════════════════════════════════════════════════════

TEMPLATE_GODOT_PROJECT = '''config_version=5

[application]

config/name="{game_title}"
run/main_scene="res://scenes/main.tscn"
config/features=PackedStringArray("4.3", "Forward Plus")

[display]

window/size/viewport_width=800
window/size/viewport_height=600
window/stretch/mode="canvas_items"

[physics]

common/physics_ticks_per_second=60
'''

TEMPLATE_GODOT_STATE_GD = '''# scripts/core/state.gd
class_name GameWorld extends RefCounted

var tick_count: int = 0
var phase: String = "PLAYING"

# Player State
var px: float = 100.0
var py: float = 350.0
var vx: float = 0.0
var vy: float = 0.0
var pw: float = 32.0
var ph: float = 48.0
var is_grounded: bool = false
var coyote_timer: int = 0
var jump_buffer_timer: int = 0

# Game-Feel Tuning Parameters (F1/F2)
var gravity: float = 0.55
var speed: float = 5.20
var jump_strength: float = -11.50
var fall_multiplier: float = 1.60
var coyote_max: int = 6
var jump_buffer_max: int = 6

var platforms = [
    Rect2(0, 520, 800, 80),
    Rect2(200, 420, 140, 20),
    Rect2(400, 320, 140, 20),
    Rect2(600, 230, 120, 20)
]
'''

TEMPLATE_GODOT_SIM_GD = '''# scripts/core/simulation.gd
class_name GameEngine extends RefCounted

var world: GameWorld

func _init(p_world: GameWorld):
    world = p_world

func step_tick(inputs: Dictionary) -> void:
    world.tick_count += 1
    if world.phase != "PLAYING":
        return

    # 1. Horizontal Movement
    if inputs.get("LEFT", false):
        world.vx = -world.speed
    elif inputs.get("RIGHT", false):
        world.vx = world.speed
    else:
        world.vx = 0.0
    world.px += world.vx

    # 2. Coyote & Jump Buffering
    if world.is_grounded:
        world.coyote_timer = world.coyote_max
    elif world.coyote_timer > 0:
        world.coyote_timer -= 1

    if inputs.get("JUMP", false):
        world.jump_buffer_timer = world.jump_buffer_max
    elif world.jump_buffer_timer > 0:
        world.jump_buffer_timer -= 1

    if world.jump_buffer_timer > 0 and (world.is_grounded or world.coyote_timer > 0):
        world.vy = world.jump_strength
        world.is_grounded = false
        world.coyote_timer = 0
        world.jump_buffer_timer = 0

    # 3. Fall Multiplier Gravity
    var eff_grav = world.gravity * world.fall_multiplier if world.vy > 0 else world.gravity
    world.vy += eff_grav
    world.py += world.vy

    # 4. Platform Collision
    world.is_grounded = false
    for plat in world.platforms:
        if world.vy >= 0:
            var prev_bottom = (world.py - world.vy) + world.ph
            var curr_bottom = world.py + world.ph
            if prev_bottom <= plat.position.y + 4 and curr_bottom >= plat.position.y:
                if world.px + world.pw > plat.position.x and world.px < plat.position.x + plat.size.x:
                    world.py = plat.position.y - world.ph
                    world.vy = 0.0
                    world.is_grounded = true
                    break
'''

TEMPLATE_GODOT_HEADLESS_TEST = '''# tests/test_sim_headless.gd
extends SceneTree

func _init():
    print("=================================================================")
    print(" [LJack Game Protocol] Godot 4.x Headless 10k-Tick Rig")
    print("=================================================================")
    
    var StateScript = load("res://scripts/core/state.gd")
    var SimScript = load("res://scripts/core/simulation.gd")
    
    var world = StateScript.new()
    var engine = SimScript.new(world)
    
    var start = Time.get_ticks_msec()
    for i in range(10000):
        var inputs = {}
        if i % 10 == 0: inputs["JUMP"] = true
        if i % 2 == 0: inputs["RIGHT"] = true
        engine.step_tick(inputs)
    var elapsed = Time.get_ticks_msec() - start
    
    print("[PASS] 10,000 Godot Physics Ticks completed in ", elapsed, " ms")
    print("[STATE] Grounded: ", world.is_grounded, " | X: ", world.px, " | Y: ", world.py)
    print("=================================================================")
    quit(0 if elapsed < 500 else 1)
'''

TEMPLATE_GODOT_AUDIO_GD = '''# scripts/core/audio_harness.gd
class_name AudioHarness extends RefCounted

const BUS_MASTER = 0
const BUS_BGM = 1
const BUS_SFX = 2

static func set_master_volume(linear: float) -> void:
    AudioServer.set_bus_volume_db(BUS_MASTER, linear_to_db(clampf(linear, 0.0001, 1.0)))

static func set_bgm_volume(linear: float) -> void:
    AudioServer.set_bus_volume_db(BUS_BGM, linear_to_db(clampf(linear, 0.0001, 1.0)))

static func set_sfx_volume(linear: float) -> void:
    AudioServer.set_bus_volume_db(BUS_SFX, linear_to_db(clampf(linear, 0.0001, 1.0)))
'''

# ═══════════════════════════════════════════════════════════════════════════
# 4. RUST CORE + PYTHON (PYGAME) HYBRID TEMPLATES
# ═══════════════════════════════════════════════════════════════════════════

TEMPLATE_RUST_GAME_CARGO = '''[package]
name = "{crate_name}"
version = "0.1.0"
edition = "2021"

[lib]
crate-type = ["cdylib", "rlib"]

[dependencies]
'''

TEMPLATE_RUST_GAME_LIB_RS = '''// core_rust/src/lib.rs
// LJack Game Protocol: Pure Deterministic Game Simulation in Rust (Fixed 60Hz)

#[repr(C)]
#[derive(Debug, Clone, Copy)]
pub struct PlayerState {
    pub x: f32,
    pub y: f32,
    pub vx: f32,
    pub vy: f32,
    pub is_grounded: bool,
    pub hp: i32,
    pub score: i32,
}

#[repr(C)]
pub struct GameWorld {
    pub tick_count: u64,
    pub player: PlayerState,
    pub gravity: f32,
    pub speed: f32,
    pub jump_strength: f32,
}

#[no_mangle]
pub extern "C" fn rust_game_create() -> *mut GameWorld {
    let world = Box::new(GameWorld {
        tick_count: 0,
        player: PlayerState {
            x: 100.0,
            y: 350.0,
            vx: 0.0,
            vy: 0.0,
            is_grounded: false,
            hp: 100,
            score: 0,
        },
        gravity: 0.55,
        speed: 5.20,
        jump_strength: -11.50,
    });
    Box::into_raw(world)
}

#[no_mangle]
pub extern "C" fn rust_game_destroy(ptr: *mut GameWorld) {
    if !ptr.is_null() {
        unsafe { drop(Box::from_raw(ptr)) };
    }
}

#[no_mangle]
pub extern "C" fn rust_game_step_tick(ptr: *mut GameWorld, input_left: bool, input_right: bool, input_jump: bool) {
    if ptr.is_null() { return; }
    let w = unsafe { &mut *ptr };
    w.tick_count += 1;

    // Horizontal Movement
    if input_left { w.player.vx = -w.speed; }
    else if input_right { w.player.vx = w.speed; }
    else { w.player.vx = 0.0; }
    w.player.x += w.player.vx;

    // Jump & Gravity
    if input_jump && w.player.is_grounded {
        w.player.vy = w.jump_strength;
        w.player.is_grounded = false;
    }
    w.player.vy += w.gravity;
    w.player.y += w.player.vy;

    // Floor collision
    if w.player.y >= 500.0 {
        w.player.y = 500.0;
        w.player.vy = 0.0;
        w.player.is_grounded = true;
    }

    // World boundary
    if w.player.x < 0.0 { w.player.x = 0.0; }
    if w.player.x > 768.0 { w.player.x = 768.0; }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_headless_10k_ticks_rust() {
        let ptr = rust_game_create();
        for i in 0..10_000 {
            rust_game_step_tick(ptr, i % 2 == 0, false, i % 10 == 0);
        }
        let w = unsafe { &*ptr };
        assert_eq!(w.tick_count, 10_000);
        rust_game_destroy(ptr);
    }
}
'''

TEMPLATE_RUST_GAME_BRIDGE_PY = '''# -*- coding: utf-8 -*-
"""
Rust Core Engine ctypes FFI Bridge
Connects Pygame rendering & input to the high-performance Rust physics engine.
"""
import os
import sys
import ctypes

class PlayerStruct(ctypes.Structure):
    _fields_ = [
        ("x", ctypes.c_float),
        ("y", ctypes.c_float),
        ("vx", ctypes.c_float),
        ("vy", ctypes.c_float),
        ("is_grounded", ctypes.c_bool),
        ("hp", ctypes.c_int32),
        ("score", ctypes.c_int32),
    ]

class GameWorldStruct(ctypes.Structure):
    _fields_ = [
        ("tick_count", ctypes.c_uint64),
        ("player", PlayerStruct),
        ("gravity", ctypes.c_float),
        ("speed", ctypes.c_float),
        ("jump_strength", ctypes.c_float),
    ]

class RustGameBridge:
    def __init__(self, dll_path: str = None):
        self._lib = None
        self._ptr = None
        self.mock_mode = False

        candidates = []
        if dll_path:
            candidates.append(dll_path)
        base = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "core_rust", "target"))
        candidates.extend([
            os.path.join(base, "release", "core_rust.dll"),
            os.path.join(base, "debug", "core_rust.dll"),
            os.path.join(base, "release", "libcore_rust.so"),
            os.path.join(base, "release", "libcore_rust.dylib"),
        ])

        for c in candidates:
            if os.path.exists(c):
                try:
                    self._lib = ctypes.CDLL(c)
                    break
                except Exception:
                    pass

        if self._lib:
            self._lib.rust_game_create.restype = ctypes.POINTER(GameWorldStruct)
            self._lib.rust_game_destroy.argtypes = [ctypes.POINTER(GameWorldStruct)]
            self._lib.rust_game_step_tick.argtypes = [
                ctypes.POINTER(GameWorldStruct),
                ctypes.c_bool,
                ctypes.c_bool,
                ctypes.c_bool
            ]
            self._ptr = self._lib.rust_game_create()
        else:
            self.mock_mode = True
            self._mock_tick = 0
            self._px, self._py = 100.0, 350.0
            self._pvy = 0.0
            self._grounded = False

    def step_tick(self, left: bool, right: bool, jump: bool):
        if self.mock_mode:
            self._mock_tick += 1
            if left: self._px -= 5.2
            elif right: self._px += 5.2
            if jump and self._grounded:
                self._pvy = -11.5
                self._grounded = False
            self._pvy += 0.55
            self._py += self._pvy
            if self._py >= 500.0:
                self._py = 500.0
                self._pvy = 0.0
                self._grounded = True
            
            p = type("Player", (), {"x": self._px, "y": self._py, "is_grounded": self._grounded, "hp": 100, "score": 0})()
            return type("World", (), {"tick_count": self._mock_tick, "player": p})()

        self._lib.rust_game_step_tick(self._ptr, left, right, jump)
        return self._ptr.contents

    def close(self):
        if self._lib and self._ptr:
            self._lib.rust_game_destroy(self._ptr)
            self._ptr = None

    def __del__(self):
        self.close()
'''


def scaffold_multi_engine(target_dir: str, engine_type: str = "pygame", game_title: str = "ArcadeGame"):
    print("=" * 65)
    print(" [LJack Game Protocol v1.6.0] Multi-Engine Game Scaffolder")
    print("=" * 65)
    print(f"[*] Target Directory: {target_dir}")
    print(f"[*] Target Engine   : {engine_type.upper()}")
    print(f"[*] Game Title      : {game_title}")

    if engine_type == "pygame":
        os.makedirs(os.path.join(target_dir, "src", "core"), exist_ok=True)
        os.makedirs(os.path.join(target_dir, "tests"), exist_ok=True)
        os.makedirs(os.path.join(target_dir, "locales"), exist_ok=True)
        files = {
            os.path.join(target_dir, "src", "__init__.py"): "",
            os.path.join(target_dir, "src", "core", "__init__.py"): "",
            os.path.join(target_dir, "src", "core", "state.py"): TEMPLATE_PYGAME_STATE,
            os.path.join(target_dir, "src", "core", "simulation.py"): TEMPLATE_PYGAME_SIM,
            os.path.join(target_dir, "src", "core", "audio_harness.py"): TEMPLATE_PYGAME_AUDIO,
            os.path.join(target_dir, "src", "core", "save_manager.py"): '''# -*- coding: utf-8 -*-
import os, json, tempfile
def atomic_save(path: str, data: dict):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    tmp = tempfile.NamedTemporaryFile("w", dir=os.path.dirname(os.path.abspath(path)), delete=False, encoding="utf-8")
    try:
        json.dump(data, tmp, indent=2, ensure_ascii=False)
        tmp.flush(); os.fsync(tmp.fileno()); tmp.close()
        os.replace(tmp.name, path)
    except Exception as e:
        if os.path.exists(tmp.name): os.remove(tmp.name)
        raise e
''',
            os.path.join(target_dir, "tests", "test_sim_headless.py"): TEMPLATE_PYGAME_TEST,
            os.path.join(target_dir, "locales", "en.json"): '{\\n  "MSG_TITLE": "' + game_title + '",\\n  "MSG_START": "Press Space to Start"\\n}',
            os.path.join(target_dir, "locales", "ko.json"): '{\\n  "MSG_TITLE": "' + game_title + '",\\n  "MSG_START": "시작하려면 스페이스바를 누르세요"\\n}',
            os.path.join(target_dir, "run_game.py"): '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, sys, pygame
from src.core.audio_harness import AudioHarness
PRODUCTION_BUILD = False  # Set True for commercial Steam/Stove packaging
audio = AudioHarness()
print("Running Game. (PRODUCTION_BUILD:", PRODUCTION_BUILD, ")")
''',
            os.path.join(target_dir, "README.md"): f"# {game_title}\n\n2D indie game built on Python/Pygame with fixed-tick simulation, atomic persistence, and multi-language support.",
        }

    elif engine_type == "tauri":
        os.makedirs(os.path.join(target_dir, "src", "core"), exist_ok=True)
        os.makedirs(os.path.join(target_dir, "tests"), exist_ok=True)
        os.makedirs(os.path.join(target_dir, "locales"), exist_ok=True)
        files = {
            os.path.join(target_dir, "src", "core", "state.js"): TEMPLATE_TAURI_STATE_JS,
            os.path.join(target_dir, "src", "core", "simulation.js"): TEMPLATE_TAURI_SIM_JS,
            os.path.join(target_dir, "src", "core", "audio.js"): TEMPLATE_TAURI_AUDIO_JS,
            os.path.join(target_dir, "index.html"): TEMPLATE_TAURI_INDEX_HTML.replace("__GAME_TITLE__", game_title),
            os.path.join(target_dir, "tests", "test_sim_headless.js"): TEMPLATE_TAURI_HEADLESS_TEST_JS,
            os.path.join(target_dir, "locales", "en.json"): '{\n  "MSG_TITLE": "' + game_title + '"\n}',
            os.path.join(target_dir, "locales", "ko.json"): '{\n  "MSG_TITLE": "' + game_title + '"\n}',
            os.path.join(target_dir, "package.json"): '{\n  "name": "' + game_title.lower() + '",\n  "version": "0.1.0",\n  "type": "module"\n}',
            os.path.join(target_dir, "README.md"): f"# {game_title}\n\nDesktop & HTML5 Canvas game built with Tauri and fixed-timestep accumulator simulation.",
        }

    elif engine_type == "godot":
        os.makedirs(os.path.join(target_dir, "scripts", "core"), exist_ok=True)
        os.makedirs(os.path.join(target_dir, "scenes"), exist_ok=True)
        os.makedirs(os.path.join(target_dir, "tests"), exist_ok=True)
        os.makedirs(os.path.join(target_dir, "locales"), exist_ok=True)
        files = {
            os.path.join(target_dir, "project.godot"): TEMPLATE_GODOT_PROJECT.format(game_title=game_title),
            os.path.join(target_dir, "scripts", "core", "state.gd"): TEMPLATE_GODOT_STATE_GD,
            os.path.join(target_dir, "scripts", "core", "simulation.gd"): TEMPLATE_GODOT_SIM_GD,
            os.path.join(target_dir, "scripts", "core", "audio_harness.gd"): TEMPLATE_GODOT_AUDIO_GD,
            os.path.join(target_dir, "tests", "test_sim_headless.gd"): TEMPLATE_GODOT_HEADLESS_TEST,
            os.path.join(target_dir, "locales", "en.json"): '{\n  "MSG_TITLE": "' + game_title + '"\n}',
            os.path.join(target_dir, "locales", "ko.json"): '{\n  "MSG_TITLE": "' + game_title + '"\n}',
            os.path.join(target_dir, "README.md"): f"# {game_title}\n\nGodot 4.x game project with decoupled physics simulation and offline verification.",
        }

    elif engine_type == "rust_pygame":
        crate_name = game_title.lower().replace("-", "_") + "_core"
        os.makedirs(os.path.join(target_dir, "core_rust", "src"), exist_ok=True)
        os.makedirs(os.path.join(target_dir, "src", "core"), exist_ok=True)
        os.makedirs(os.path.join(target_dir, "tests"), exist_ok=True)
        os.makedirs(os.path.join(target_dir, "locales"), exist_ok=True)
        files = {
            os.path.join(target_dir, "core_rust", "Cargo.toml"): TEMPLATE_RUST_GAME_CARGO.format(crate_name=crate_name),
            os.path.join(target_dir, "core_rust", "src", "lib.rs"): TEMPLATE_RUST_GAME_LIB_RS,
            os.path.join(target_dir, "src", "__init__.py"): "",
            os.path.join(target_dir, "src", "core", "__init__.py"): "",
            os.path.join(target_dir, "src", "core", "rust_engine.py"): TEMPLATE_RUST_GAME_BRIDGE_PY,
            os.path.join(target_dir, "src", "core", "audio_harness.py"): TEMPLATE_PYGAME_AUDIO,
            os.path.join(target_dir, "src", "core", "save_manager.py"): '''# -*- coding: utf-8 -*-
import os, json, tempfile
def atomic_save(path: str, data: dict):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    tmp = tempfile.NamedTemporaryFile("w", dir=os.path.dirname(os.path.abspath(path)), delete=False, encoding="utf-8")
    try:
        json.dump(data, tmp, indent=2, ensure_ascii=False)
        tmp.flush(); os.fsync(tmp.fileno()); tmp.close()
        os.replace(tmp.name, path)
    except Exception as e:
        if os.path.exists(tmp.name): os.remove(tmp.name)
        raise e
''',
            os.path.join(target_dir, "tests", "test_sim_headless.py"): '''# -*- coding: utf-8 -*-
import os, sys, time, unittest
os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.core.rust_engine import RustGameBridge

class TestRustGameHeadless(unittest.TestCase):
    def test_01_rust_10000_ticks(self):
        bridge = RustGameBridge()
        start = time.perf_counter()
        for i in range(10000):
            bridge.step_tick(i % 2 == 0, False, i % 10 == 0)
        elapsed = time.perf_counter() - start
        print(f"\\n[PASS] 10,000 Ticks simulated in {elapsed*1000:.1f}ms (Mock: {bridge.mock_mode})")
        bridge.close()
        self.assertLess(elapsed, 0.5)

if __name__ == '__main__':
    unittest.main(verbosity=2)
''',
            os.path.join(target_dir, "locales", "en.json"): '{\\n  "MSG_TITLE": "' + game_title + '",\\n  "MSG_START": "Press Space to Start"\\n}',
            os.path.join(target_dir, "locales", "ko.json"): '{\\n  "MSG_TITLE": "' + game_title + '",\\n  "MSG_START": "시작하려면 스페이스바를 누르세요"\\n}',
            os.path.join(target_dir, "run_game.py"): '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, sys, pygame
from src.core.rust_engine import RustGameBridge
from src.core.audio_harness import AudioHarness

PRODUCTION_BUILD = False
audio = AudioHarness()
bridge = RustGameBridge()

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("''' + game_title + ''' (Rust Core + Pygame)")
clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            running = False

    keys = pygame.key.get_pressed()
    left = keys[pygame.K_LEFT] or keys[pygame.K_a]
    right = keys[pygame.K_RIGHT] or keys[pygame.K_d]
    jump = keys[pygame.K_SPACE] or keys[pygame.K_UP]

    # Rust Core simulation tick
    world = bridge.step_tick(left, right, jump)

    # Pygame Draw
    screen.fill((15, 23, 42))
    pygame.draw.rect(screen, (71, 85, 105), (0, 500, 800, 100))
    p = world.player
    color = (56, 189, 248) if p.is_grounded else (251, 191, 36)
    pygame.draw.rect(screen, color, (int(p.x), int(p.y), 32, 48))

    pygame.display.flip()
    clock.tick(60)

bridge.close()
pygame.quit()
''',
            os.path.join(target_dir, "README.md"): f"# {game_title} (Rust Core + Pygame)\n\nHybrid game architecture separating a deterministic Rust simulation engine (`core_rust/`) from the Pygame interface layer.\n\n## Build Rust Core\n```bash\ncd core_rust\ncargo build --release\n```\n\n## Run Headless Test\n```bash\npython tests/test_sim_headless.py\n```\n\n## Run Game\n```bash\npython run_game.py\n```",
        }

    elif engine_type == "love2d":
        os.makedirs(os.path.join(target_dir, "src", "core"), exist_ok=True)
        os.makedirs(os.path.join(target_dir, "data"), exist_ok=True)
        os.makedirs(os.path.join(target_dir, "maps"), exist_ok=True)
        os.makedirs(os.path.join(target_dir, "locales"), exist_ok=True)
        os.makedirs(os.path.join(target_dir, "tests"), exist_ok=True)

        conf_lua = f'''function love.conf(t)
    t.identity = "{game_title.lower().replace(" ", "_")}"
    t.window.title = "{game_title}"
    t.window.width = 960
    t.window.height = 540
    t.window.resizable = true
end
'''
        sim_lua = '''-- Pure Lua 60Hz deterministic simulation (no Love2D dependency)
local Sim = {}

function Sim.new_world(cfg, platforms)
    cfg = cfg or {}
    return {
        tick_count = 0,
        gravity = cfg.gravity or 980.0,
        speed = cfg.speed or 240.0,
        jump_strength = cfg.jump_strength or -460.0,
        coyote_max = cfg.coyote_max or 0.10,
        jump_buffer_max = cfg.jump_buffer_max or 0.10,
        bounds = { w = 960, h = 540 },
        player = {
            x = 120, y = 320, vx = 0, vy = 0, w = 28, h = 42,
            grounded = false, coyote_timer = 0, jump_buffer = 0
        },
        platforms = platforms or {
            { x = 0, y = 480, w = 960, h = 60 },
            { x = 220, y = 380, w = 160, h = 24 },
            { x = 480, y = 290, w = 160, h = 24 },
        },
    }
end

function Sim.step_tick(world, inputs, dt)
    world.tick_count = world.tick_count + 1
    local p = world.player
    local move = 0
    if inputs.left then move = move - 1 end
    if inputs.right then move = move + 1 end
    p.vx = move * world.speed
    p.x = p.x + p.vx * dt

    if p.grounded then
        p.coyote_timer = world.coyote_max
    else
        p.coyote_timer = math.max(0, p.coyote_timer - dt)
    end

    if inputs.jump_pressed then
        p.jump_buffer = world.jump_buffer_max
    else
        p.jump_buffer = math.max(0, p.jump_buffer - dt)
    end

    if p.jump_buffer > 0 and (p.grounded or p.coyote_timer > 0) then
        p.vy = world.jump_strength
        p.grounded = false
        p.coyote_timer = 0
        p.jump_buffer = 0
    end

    local prev_bottom = p.y + p.h
    p.vy = p.vy + world.gravity * dt
    p.y = p.y + p.vy * dt
    p.grounded = false

    for _, plat in ipairs(world.platforms) do
        if p.vy >= 0 then
            local curr_bottom = p.y + p.h
            if prev_bottom <= plat.y + 6 and curr_bottom >= plat.y then
                if p.x + p.w > plat.x and p.x < plat.x + plat.w then
                    p.y = plat.y - p.h
                    p.vy = 0
                    p.grounded = true
                    break
                end
            end
        end
    end

    p.x = math.max(0, math.min(p.x, world.bounds.w - p.w))
    return world
end

return Sim
'''
        json_lua = '''-- Minimal pure-Lua JSON codec for ui_layout.json and Tiled .tmj files
local Json = {}

local function skip_ws(s, i)
    while i <= #s do
        local c = s:sub(i, i)
        if c ~= " " and c ~= "\\t" and c ~= "\\r" and c ~= "\\n" then break end
        i = i + 1
    end
    return i
end

local parse_val

local function parse_str(s, i)
    i = i + 1
    local out = {}
    while i <= #s do
        local c = s:sub(i, i)
        if c == '"' then return table.concat(out), i + 1 end
        if c == "\\\\" then
            local n = s:sub(i + 1, i + 1)
            local map = { n = "\\n", r = "\\r", t = "\\t", ['"'] = '"', ["\\\\"] = "\\\\", ["/"] = "/" }
            out[#out + 1] = map[n] or n
            i = i + 2
        else
            out[#out + 1] = c
            i = i + 1
        end
    end
    error("Unterminated JSON string")
end

local function parse_num(s, i)
    local j = i
    while j <= #s and s:sub(j, j):match("[%d%.eE%+%-]") do j = j + 1 end
    return tonumber(s:sub(i, j - 1)), j
end

local function parse_arr(s, i)
    i = skip_ws(s, i + 1)
    local arr = {}
    if s:sub(i, i) == "]" then return arr, i + 1 end
    while i <= #s do
        local v
        v, i = parse_val(s, i)
        arr[#arr + 1] = v
        i = skip_ws(s, i)
        local c = s:sub(i, i)
        if c == "]" then return arr, i + 1 end
        if c == "," then i = skip_ws(s, i + 1) else error("Expected , or ]") end
    end
    error("Unterminated array")
end

local function parse_obj(s, i)
    i = skip_ws(s, i + 1)
    local obj = {}
    if s:sub(i, i) == "}" then return obj, i + 1 end
    while i <= #s do
        local k, v
        k, i = parse_str(s, i)
        i = skip_ws(s, i)
        if s:sub(i, i) ~= ":" then error("Expected :") end
        v, i = parse_val(s, skip_ws(s, i + 1))
        obj[k] = v
        i = skip_ws(s, i)
        local c = s:sub(i, i)
        if c == "}" then return obj, i + 1 end
        if c == "," then i = skip_ws(s, i + 1) else error("Expected , or }") end
    end
    error("Unterminated object")
end

parse_val = function(s, i)
    i = skip_ws(s, i)
    local c = s:sub(i, i)
    if c == '"' then return parse_str(s, i)
    elseif c == "{" then return parse_obj(s, i)
    elseif c == "[" then return parse_arr(s, i)
    elseif s:sub(i, i + 3) == "true" then return true, i + 4
    elseif s:sub(i, i + 4) == "false" then return false, i + 5
    elseif s:sub(i, i + 3) == "null" then return nil, i + 4
    else return parse_num(s, i)
    end
end

function Json.decode(s)
    local val, _ = parse_val(s, 1)
    return val
end

local function is_array(t)
    local n = 0
    for k, _ in pairs(t) do
        if type(k) ~= "number" then return false end
        n = n + 1
    end
    return n == #t
end

function Json.encode(v, indent)
    indent = indent or 0
    local pad = string.rep("  ", indent)
    local tv = type(v)
    if tv == "nil" then return "null"
    elseif tv == "boolean" or tv == "number" then return tostring(v)
    elseif tv == "string" then
        return '"' .. v:gsub("\\\\", "\\\\\\\\"):gsub('"', '\\\\"'):gsub("\\n", "\\\\n") .. '"'
    elseif tv == "table" then
        local parts = {}
        if is_array(v) then
            for _, item in ipairs(v) do parts[#parts + 1] = Json.encode(item, indent + 1) end
            return "[" .. table.concat(parts, ", ") .. "]"
        else
            local keys = {}
            for k in pairs(v) do keys[#keys + 1] = k end
            table.sort(keys)
            for _, k in ipairs(keys) do
                parts[#parts + 1] = string.rep("  ", indent + 1) .. Json.encode(tostring(k)) .. ": " .. Json.encode(v[k], indent + 1)
            end
            return "{\\n" .. table.concat(parts, ",\\n") .. "\\n" .. pad .. "}"
        end
    end
    return "null"
end

return Json
'''
        save_lua = '''-- Atomic-style save helper for Love2D
local Json = require("src.core.json")
local SaveManager = {}

function SaveManager.atomic_save(filename, data)
    local payload = Json.encode(data, 0)
    local tmp = filename .. ".tmp"
    local ok, err = love.filesystem.write(tmp, payload)
    if not ok then return false, err end
    local dir = love.filesystem.getSaveDirectory()
    local src = dir .. "/" .. tmp
    local dst = dir .. "/" .. filename
    os.remove(dst)
    local ren_ok = os.rename(src, dst)
    if not ren_ok then
        return love.filesystem.write(filename, payload)
    end
    return true
end

return SaveManager
'''
        audio_lua = '''-- 3-Bus Audio Safety Harness for Love2D
local AudioHarness = {
    master = 1.0,
    bgm = 0.7,
    sfx = 0.85,
}

function AudioHarness.effective_sfx_volume()
    return AudioHarness.master * AudioHarness.sfx
end

function AudioHarness.effective_bgm_volume()
    return AudioHarness.master * AudioHarness.bgm
end

function AudioHarness.apply_master()
    if love and love.audio then
        love.audio.setVolume(AudioHarness.master)
    end
end

return AudioHarness
'''
        tiled_lua = '''-- Lightweight Tiled (.tmj) JSON platform/object loader
local Json = require("src.core.json")
local TiledLoader = {}

function TiledLoader.load_platforms(path)
    local raw = love.filesystem.read(path)
    if not raw then return nil end
    local map = Json.decode(raw)
    local platforms = {}
    for _, layer in ipairs(map.layers or {}) do
        if layer.type == "objectgroup" then
            for _, obj in ipairs(layer.objects or {}) do
                platforms[#platforms + 1] = {
                    x = obj.x or 0, y = obj.y or 0,
                    w = obj.width or 64, h = obj.height or 24,
                    name = obj.name or "platform"
                }
            end
        end
    end
    return platforms
end

return TiledLoader
'''
        tuner_lua = '''-- Lightweight In-Game F1/F2/F5 UI & Balance Tuner (sealed in PRODUCTION_BUILD)
local Json = require("src.core.json")
local Tuner = {
    active = false,
    selected = 1,
    dragging_hud = false,
    drag_ox = 0,
    drag_oy = 0,
    status_msg = "",
}

local PARAMS = {
    { group = "balance", key = "gravity", step = 40 },
    { group = "balance", key = "speed", step = 20 },
    { group = "balance", key = "jump_strength", step = 20 },
    { group = "hud", key = "x", step = 8 },
    { group = "hud", key = "y", step = 8 },
    { group = "hud", key = "w", step = 8 },
}

function Tuner.load_layout(path)
    local raw = love.filesystem.read(path)
    if not raw then
        return {
            balance = { gravity = 980, speed = 240, jump_strength = -460 },
            hud = { x = 16, y = 16, w = 240, h = 64, padding = 10 }
        }
    end
    return Json.decode(raw)
end

function Tuner.save_layout(path, layout)
    local f = io.open(path, "w")
    if not f then
        Tuner.status_msg = "Save failed (check working dir)"
        return false
    end
    f:write(Json.encode(layout, 0) .. "\\n")
    f:close()
    Tuner.status_msg = "Saved to " .. path
    return true
end

function Tuner.keypressed(key, layout, world, layout_path, reload_fn, production_build)
    if production_build then return false end
    if key == "f1" then
        Tuner.active = not Tuner.active
        return true
    elseif key == "f2" then
        Tuner.save_layout(layout_path, layout)
        return true
    elseif key == "f5" then
        reload_fn()
        Tuner.status_msg = "Hot-reloaded layout & map"
        return true
    end
    if not Tuner.active then return false end

    if key == "tab" then
        Tuner.selected = (Tuner.selected % #PARAMS) + 1
        return true
    elseif key == "up" or key == "down" or key == "=" or key == "-" then
        local p = PARAMS[Tuner.selected]
        local dir = (key == "up" or key == "=") and 1 or -1
        layout[p.group][p.key] = layout[p.group][p.key] + dir * p.step
        world.gravity = layout.balance.gravity
        world.speed = layout.balance.speed
        world.jump_strength = layout.balance.jump_strength
        return true
    end
    return false
end

function Tuner.mousepressed(mx, my, button, layout, production_build)
    if production_build or not Tuner.active or button ~= 1 then return end
    local h = layout.hud
    if mx >= h.x and mx <= h.x + h.w and my >= h.y and my <= h.y + h.h then
        Tuner.dragging_hud = true
        Tuner.drag_ox = mx - h.x
        Tuner.drag_oy = my - h.y
    end
end

function Tuner.mousemoved(mx, my, layout)
    if Tuner.dragging_hud then
        layout.hud.x = math.floor(mx - Tuner.drag_ox)
        layout.hud.y = math.floor(my - Tuner.drag_oy)
    end
end

function Tuner.mousereleased()
    Tuner.dragging_hud = false
end

function Tuner.draw(layout)
    if not Tuner.active then return end
    local h = layout.hud
    love.graphics.setColor(0.22, 0.85, 0.95, 0.9)
    love.graphics.rectangle("line", h.x - 2, h.y - 2, h.w + 4, h.h + 4, 4, 4)

    love.graphics.setColor(0.06, 0.08, 0.14, 0.88)
    love.graphics.rectangle("fill", 16, 110, 320, 185, 6, 6)
    love.graphics.setColor(1, 1, 1, 1)
    love.graphics.print("[F1] Live Tuner | Drag HUD | [Tab] Param | [+/-] Tune | [F2] Save | [F5] Reload", 26, 120)
    for idx, p in ipairs(PARAMS) do
        local prefix = (idx == Tuner.selected) and "> " or "  "
        love.graphics.print(string.format("%s%s.%s = %s", prefix, p.group, p.key, tostring(layout[p.group][p.key])), 26, 130 + idx * 18)
    end
    if Tuner.status_msg ~= "" then
        love.graphics.setColor(0.4, 1, 0.6, 1)
        love.graphics.print(Tuner.status_msg, 26, 272)
    end
end

return Tuner
'''
        ui_layout_json = '''{
  "balance": {
    "gravity": 980,
    "jump_strength": -460,
    "speed": 240
  },
  "hud": {
    "h": 64,
    "padding": 10,
    "w": 260,
    "x": 16,
    "y": 16
  }
}
'''
        level_tmj = '''{
  "compressionlevel": -1,
  "height": 18,
  "infinite": false,
  "layers": [
    {
      "id": 1,
      "name": "Platforms",
      "objects": [
        { "height": 60, "id": 1, "name": "ground", "width": 960, "x": 0, "y": 480 },
        { "height": 24, "id": 2, "name": "ledge_a", "width": 160, "x": 200, "y": 380 },
        { "height": 24, "id": 3, "name": "ledge_b", "width": 160, "x": 480, "y": 290 },
        { "height": 24, "id": 4, "name": "ledge_c", "width": 140, "x": 720, "y": 210 }
      ],
      "type": "objectgroup",
      "visible": true
    }
  ],
  "orientation": "orthogonal",
  "renderorder": "right-down",
  "tileheight": 32,
  "tilewidth": 32,
  "type": "map",
  "version": "1.10",
  "width": 30
}
'''
        main_lua = f'''local Sim = require("src.core.sim")
local Tuner = require("src.core.tuner")
local TiledLoader = require("src.core.tiled_loader")
local AudioHarness = require("src.core.audio_harness")
local SaveManager = require("src.core.save_manager")

local PRODUCTION_BUILD = false
local LAYOUT_PATH = "data/ui_layout.json"
local MAP_PATH = "maps/level_01.tmj"

local FIXED_DT = 1 / 60
local accumulator = 0
local layout
local world
local jump_pressed = false

local function reload_data()
    layout = Tuner.load_layout(LAYOUT_PATH)
    local plats = TiledLoader.load_platforms(MAP_PATH)
    if not world then
        world = Sim.new_world(layout.balance, plats)
    else
        world.gravity = layout.balance.gravity
        world.speed = layout.balance.speed
        world.jump_strength = layout.balance.jump_strength
        if plats then world.platforms = plats end
    end
end

function love.load()
    AudioHarness.apply_master()
    reload_data()
end

function love.keypressed(key)
    if Tuner.keypressed(key, layout, world, LAYOUT_PATH, reload_data, PRODUCTION_BUILD) then
        return
    end
    if key == "space" or key == "up" or key == "w" then
        jump_pressed = true
    elseif key == "f11" then
        love.window.setFullscreen(not love.window.getFullscreen())
    elseif key == "escape" then
        SaveManager.atomic_save("save_slot.json", {{ tick = world.tick_count }})
        love.event.quit()
    end
end

function love.mousepressed(x, y, button)
    Tuner.mousepressed(x, y, button, layout, PRODUCTION_BUILD)
end

function love.mousemoved(x, y)
    Tuner.mousemoved(x, y, layout)
end

function love.mousereleased()
    Tuner.mousereleased()
end

function love.update(dt)
    accumulator = accumulator + math.min(dt, 0.25)
    while accumulator >= FIXED_DT do
        local inputs = {{
            left = love.keyboard.isDown("left", "a"),
            right = love.keyboard.isDown("right", "d"),
            jump_pressed = jump_pressed,
        }}
        jump_pressed = false
        Sim.step_tick(world, inputs, FIXED_DT)
        accumulator = accumulator - FIXED_DT
    end
end

function love.draw()
    love.graphics.clear(0.06, 0.09, 0.16)
    love.graphics.setColor(0.28, 0.34, 0.45)
    for _, plat in ipairs(world.platforms) do
        love.graphics.rectangle("fill", plat.x, plat.y, plat.w, plat.h)
    end

    local p = world.player
    if p.grounded then
        love.graphics.setColor(0.22, 0.74, 0.97)
    else
        love.graphics.setColor(0.98, 0.75, 0.14)
    end
    love.graphics.rectangle("fill", p.x, p.y, p.w, p.h, 4, 4)

    -- Externalized HUD driven by data/ui_layout.json
    local h = layout.hud
    love.graphics.setColor(0.08, 0.11, 0.20, 0.85)
    love.graphics.rectangle("fill", h.x, h.y, h.w, h.h, 6, 6)
    love.graphics.setColor(0.95, 0.97, 1.0)
    love.graphics.print("{game_title} | Tick: " .. tostring(world.tick_count), h.x + h.padding, h.y + h.padding)
    love.graphics.print("F1: Tuner | F2: Save UI | F5: Reload Map | F11: Fullscreen", h.x + h.padding, h.y + h.padding + 22)

    Tuner.draw(layout)
end
'''
        headless_lua = '''-- Pure Lua 10,000-tick headless simulator test
package.path = "./?.lua;./?/init.lua;" .. package.path
local Sim = require("src.core.sim")

local world = Sim.new_world()
local t0 = os.clock()
for i = 1, 10000 do
    Sim.step_tick(world, {
        left = false,
        right = (i % 120) < 60,
        jump_pressed = (i % 90 == 1),
    }, 1 / 60)
end
local elapsed = (os.clock() - t0) * 1000
assert(world.tick_count == 10000, "Expected 10000 ticks")
assert(world.player.y == world.player.y and world.player.x == world.player.x, "NaN detected")
print(string.format("[PASS] Love2D pure-Lua 10,000 ticks completed in %.2f ms", elapsed))
'''
        files = {
            os.path.join(target_dir, "conf.lua"): conf_lua,
            os.path.join(target_dir, "main.lua"): main_lua,
            os.path.join(target_dir, "src", "core", "sim.lua"): sim_lua,
            os.path.join(target_dir, "src", "core", "json.lua"): json_lua,
            os.path.join(target_dir, "src", "core", "save_manager.lua"): save_lua,
            os.path.join(target_dir, "src", "core", "audio_harness.lua"): audio_lua,
            os.path.join(target_dir, "src", "core", "tiled_loader.lua"): tiled_lua,
            os.path.join(target_dir, "src", "core", "tuner.lua"): tuner_lua,
            os.path.join(target_dir, "data", "ui_layout.json"): ui_layout_json,
            os.path.join(target_dir, "maps", "level_01.tmj"): level_tmj,
            os.path.join(target_dir, "locales", "en.json"): '{\n  "MSG_TITLE": "' + game_title + '",\n  "MSG_START": "Press Space to Jump"\n}',
            os.path.join(target_dir, "locales", "ko.json"): '{\n  "MSG_TITLE": "' + game_title + '",\n  "MSG_START": "스페이스바로 점프하세요"\n}',
            os.path.join(target_dir, "tests", "test_sim_headless.lua"): headless_lua,
            os.path.join(target_dir, "README.md"): f"# {game_title} (LÖVE / Love2D)\n\n## Run Game\n```bash\nlove .\n```\n\n## Edit Map & UI\n- Open `maps/level_01.tmj` in **Tiled** and press `[F5]` in-game to hot-reload.\n- Press `[F1]` in-game to drag the HUD or tune gravity/speed/jump, and `[F2]` to save `data/ui_layout.json`.\n\n## Run Headless 10k-Tick Sim\n```bash\nlua tests/test_sim_headless.lua\n```",
        }

    else:
        print(f"[FAIL] Unsupported engine type: {engine_type}")
        return 1

    created = 0
    for path, content in files.items():
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        rel = os.path.relpath(path, target_dir)
        print(f" [+] Created: {rel}")
        created += 1

    print("-" * 65)
    print(f"[SUCCESS] Scaffolding completed. {created} files generated for {engine_type.upper()}.")
    print("=" * 65)
    return 0

def main():
    parser = argparse.ArgumentParser(description="LJack Multi-Engine Game Scaffolder")
    parser.add_argument("target_dir", nargs="?", default=".", help="Target directory")
    parser.add_argument("--type", choices=["pygame", "tauri", "godot", "rust_pygame", "love2d"], default="pygame", help="Engine type")
    parser.add_argument("--title", default="ArcadeGame", help="Game Title")
    args = parser.parse_args()

    return scaffold_multi_engine(args.target_dir, args.type, args.title)

if __name__ == "__main__":
    sys.exit(main())
