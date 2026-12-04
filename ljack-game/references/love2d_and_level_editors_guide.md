# LÖVE (Love2D) 하네스 & 외부 2D 레벨 에디터 (`LDtk` / `Tiled`) 운영 가이드

Love2D(Lua)는 씬 파일(`.tscn`)이나 인스펙터 GUI가 없는 **100% 순수 코드 기반 2D 엔진**으로, AI 에이전트가 전체 구조(루프, 물리, 상태, 렌더링, 셰이더)를 오차 없이 파악하고 초고속으로 반복 구현하기에 가장 유리합니다.  
반면 시각적 UI/맵 편집 편의성은 외부 전용 툴과 경량 인게임 튜너로 분업하는 것이 핵심입니다.

---

## 1. 엔진 선택 기준 (Love2D vs Godot 4.x)

| 작업 성격 / 요구사항 | 권장 엔진 | 운영 전략 |
|---|---|---|
| 코어 게임플레이·액션·로그라이크·슈팅·퍼즐 중심, AI가 코드로 빠르게 완주해야 할 때 | **LÖVE (Love2D)** | 순수 Lua 코어 + `F1`/`F2` 인게임 경량 튜너 + `F5` 핫 리로드 + `LDtk`/`Tiled` |
| 다수의 반응형 메뉴·인벤토리·상점 UI, 3D 요소, 에디터 인스펙터/애니메이션 타임라인 직접 편집 필요 시 | **Godot 4.x** | `.tscn` 노드 구성 + `@export` 인스펙터 노출 + `.tres` Theme/Resource 분리 |

---

## 2. 범용 에디터 재발명 금지 & 경량 튜닝 원칙

- **안티-패턴 (금지)**: Love2D 안에 Godot/Unity 같은 범용 씬 트리·타일 브러시·범용 UI 빌더 에디터를 새로 구현하지 않습니다. 에디터 유지보수에 개발 공수가 매몰됩니다.
- **정석 분업**:
  1. **게임 플레이 수치 & UI 미세조정 (`data/ui_layout.json`)**:
     - 속도·중력·쿨타임 같은 밸런스 값과 HUD/버튼 좌표·크기·여백·폰트 크기를 코드에 하드코딩하지 않고 `data/ui_layout.json` 등 외부 데이터로 분리합니다.
     - `[F1]` 토글 인게임 튜너(슬라이더 및 UI 박스 드래그/리사이즈)와 `[F2]` JSON 저장, `[F5]` 게임 재시작 없는 핫 리로드를 제공합니다.
     - 상용 빌드(`PRODUCTION_BUILD = true`)에서는 `[F1]`/`[F2]`/`[F5]` 디버그 오버레이를 봉인합니다.
  2. **맵·스폰·트리거 배치 (`LDtk` / `Tiled`)**:
     - 맵 에디팅 UI를 직접 짜지 말고 무료 오픈소스 2D 레벨 에디터를 사용합니다.

---

## 3. Love2D 고정 틱 & 순수 Lua 코어 분리 (Pillar 1 & 2)

```lua
-- src/core/sim.lua (Love API 비의존 순수 Lua — 헤드리스 1만 틱 테스트 대상)
local Sim = {}

function Sim.new_world(config)
    return {
        tick = 0,
        gravity = (config and config.gravity) or 980,
        speed = (config and config.speed) or 220,
        jump_strength = (config and config.jump_strength) or -420,
        player = { x = 64, y = 240, vx = 0, vy = 0, w = 24, h = 36, grounded = false },
        platforms = {},
    }
end

function Sim.step_tick(world, inputs, dt)
    world.tick = world.tick + 1
    -- 고정 60Hz(dt = 1/60) 결정론적 물리 연산
end

return Sim
```

```lua
-- main.lua: 60Hz Fixed Accumulator
local FIXED_DT = 1 / 60
local accumulator = 0

function love.update(dt)
    accumulator = accumulator + math.min(dt, 0.25)
    while accumulator >= FIXED_DT do
        Sim.step_tick(world, read_inputs(), FIXED_DT)
        accumulator = accumulator - FIXED_DT
    end
end
```

---

## 4. `LDtk` / `Tiled` 양방향 레벨 워크플로우

`LDtk`(`.ldtk`)와 `Tiled`(`.tmj`/`.tmx`)는 일반 텍스트(JSON/XML) 포맷이므로 **사람 ➔ AI** 방향과 **AI ➔ 사람** 방향 모두 매끄럽게 동작합니다.

### 4.1 툴 선정 기준
- **`LDtk` (Level Designer Toolkit)**:
  - **추천 장르**: 플랫포머, 메트로배니아, 탑다운 액션/던전 (사각형 격자 전용).
  - **강점**: `IntGrid`(0=빈칸, 1=벽, 2=가시 등)만 칠해도 오토레이어가 모서리·그림자 타일을 자동 채움, 방 단위 월드 뷰, 타입 지정 `Entities`(스폰/속성).
- **`Tiled` (Tiled Map Editor)**:
  - **추천 장르**: **아이소메트릭(쿼터뷰)**, **육각형(헥사곤)**, 범용 2D 타일맵.
  - **강점**: 거의 모든 엔진(Love2D `STI`, Godot, Phaser 등)의 공식/커뮤니티 로더 완비, 정밀한 다중 레이어 조작.

### 4.2 양방향 협업 규율 (필수)
1. **사람 ➔ AI (`Map -> Code`)**: 사용자가 `LDtk`/`Tiled`에서 마우스로 맵과 엔티티를 수정·저장하면, 게임 로더가 해당 JSON을 파싱하여 타일·충돌체·스폰을 생성하고 `[F5]`로 핫 리로드합니다.
2. **AI ➔ 사람 (`Code -> Editor`)**: AI가 초기 스테이지나 던전 초안을 생성할 때도 **`local map = {{1,1,1}, ...}`처럼 코드 안에 배열을 하드코딩하지 않습니다.**
   - 반드시 유효한 **`.ldtk`(특히 `IntGrid` + `Entities`) 또는 `.tmj` JSON 파일**을 직접 생성하여, 사용자가 에디터에서 열어 마우스로 즉시 다듬을 수 있게 합니다.
