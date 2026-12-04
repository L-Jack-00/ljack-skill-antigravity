---
name: ljack-game
description: >-
  엘잭 게임 프로토콜 (LJack Game Protocol): 멀티 엔진 런타임 하네스 & 마일스톤 기반 상용 인디 게임 개발 프로토콜 (v1.14.0).
  사용자가 '엘잭 게임', '게임 개발', '인디 게임', '게임 하네스', '상용화', '스팀 출시', 'Pygame', 'Tauri', 'HTML5 캔버스', '고도 엔진', 'Godot', '러브2D', 'Love2D', 'LÖVE', 'LDtk', 'Tiled', 'Rust', 'Rust+Python' 등을 요청하거나,
  마일스톤(Vertical Slice) 단위의 깊이 있는 콘텐츠 구현, 계약 선행 멀티 에이전트 병렬 오케스트레이션(SSOT 공유 계약·파일 소유권 격리·공유 GPU/세이브 자원 순차화), 결정론적 고정 틱 루프, 헤드리스 1만 틱 시뮬레이터, 사용자 플레이 검수 관문(Playable Review Gate),
  유저 테스트 피드백 트리아지(의도/수정 분류·체크리스트 합의·구현/시각검증 반복 루프),
  엔진-에디터 분업 규율(Godot `.tscn`+`@export` 노드 노출, Love2D `data/ui_layout.json` F1/F2/F5 경량 튜너 & `LDtk`/`Tiled` 양방향 레벨 JSON),
  인게임 실시간 손맛 튜너(F1/F2 오버레이), 미세조정(Fine-Tuning) 슬라이더 샘플 즉시 출력, 비차단 플로팅 창/Esc LIFO 스택 & 하이브리드 비트맵 폰트 규율, 원자적 세이브(Atomic Save), 다국어(i18n) 현지화 및 자동 치환, 상용 릴리즈 닥터,
  그래픽 툴 나침반(UI 벡터, SDXL/Nano Banana 일러스트, `perfectPixel`+`sprite-gen` 도트/심리스 타일/팔레트 스왑, 셰이더 이펙트), 오디오 런타임 하네스(WebAudio 제스처 가드, 3-Bus 볼륨, 무음 디바이스 폴백),
  스팀/스토브/itch.io 상용 출시 파이프라인을 원할 때 활성화합니다.
---

# 엘잭 게임 스킬 (LJack Game Protocol)
## 마일스톤 기반 상용 인디 게임 개발 & 멀티 엔진 런타임 하네스 프로토콜 (v1.14.0)

> **💡 시스템 지침 (System Directive)**:  
> 본 프로토콜은 AI 에이전트가 게임을 **얕은 스캐폴드나 스텁(Stub)으로 대충 끝내지 않고**,  
> **Phase 0(기획·볼륨 계약) ➔ Phase 1(수직 슬라이스 반복 구현·실제 플레이/시각 검증) ➔ Phase 2(상용화 마감·릴리즈 닥터)** 순서로 깊이 있게 완주하도록 규정하는 최상위 게임 개발 프로토콜입니다.  
>
> **🤝 계약 선행 멀티 에이전트 병렬 오케스트레이션 (Contract-First Multi-Agent Parallelism)**:  
> 보스·몬스터·아이템·스킬 등 **3개 이상의 독립 콘텐츠 도메인을 동시에 고도화**할 때는 단일 세션 내에서 다음 5단계로 충돌 없이 병렬 완주합니다:  
> **① 선조사 + 순차 인터뷰(`/plan` + `/grill-me`):** 코드베이스에서 확인 가능한 구조·누락 에셋을 먼저 파악한 뒤 결정 트리를 한 번에 하나씩(`ask_question`) 확정하고, 파일 소유권 매트릭스가 포함된 계획서 승인을 받습니다.  
> **② SSOT 공유 계약 선고정:** 병렬 투입 직전 메인 에이전트가 진행 곡선·공통 스탯/피격/시그널 계약 및 레거시 ID 별칭(Alias)을 먼저 확정합니다.  
> **③ 파일 소유권 격리 병렬 구현:** 도메인별 전문 서브에이전트는 **배정된 독점 소유 파일만 수정**하고 공유 진입점(`main`/월드 생성기/에셋 레지스트리/테스트)은 건드리지 않으며, **GPU/OpenGL 프리렌더·엔진 리임포트·공유 세이브(`user://saves`) 테스트 프로세스는 동시 실행을 금지**합니다(정적 문법 검사·순수 JSON 생성 + 통합 API 리포트 제출까지 담당).  
> **④ 메인 순차 빌드 & 통합:** 메인 에이전트가 3D→2D/오디오 에셋 빌드를 순차 실행하고 공유 파일을 일괄 접합하며 순환 참조 및 헤드리스 `--script` 모드 Autoload 의존성을 차단합니다.  
> **⑤ 순차 검증 & 시각 폴리싱 루프:** 엔진 리임포트 후 헤드리스·물리봇·실렌더링 E2E 테스트를 순차 실행하고, 캡처된 스냅샷을 직접 열람해 HUD 겹침·텍스트 잘림·스크롤 높이를 보정한 뒤 0 실패까지 재검증합니다.
>
> **🔍 유저 테스트 피드백 트리아지 & 반복 수정 루프 (Playtest Triage & Fix Loop)**:  
> 유저 테스트·플레이 검수·시각 리뷰 피드백을 받으면 바로 코드 수정에 뛰어들지 말고 반드시 3단계를 거칩니다:  
> **① 의도/수정 분류:** 발견 사항을 **의도된 기획(현행 유지)** 과 **의도치 않은 불편·버그·UI/가시성 결함(수정 필요)** 으로 구분합니다.  
> **② 구체적 해결책 합의:** 구현 방식이나 우선순위 선택이 필요한 항목은 순차 질의(`/grill-me`·`ask_question`)로 방향과 보류 대상을 확정하고, **단계별 수정 체크리스트 아티팩트**(사용자 인라인 코멘트 반영)를 작성해 계획을 잠급니다.  
> **③ 구현·테스트·오류수정 반복:** Phase별로 구현한 뒤 **헤드리스/물리/DOM 테스트 + 실제 Viewport PNG/브라우저 스크린샷 검수 ➔ 잔여 결함 수정** 루프를 결함 0건까지 반복하고 체크리스트를 완료 처리합니다.
>
> **⚡ 미세조정 Fast-Path (Interactive Slider Sample First)**:  
> 사용자가 신규 시스템 구현이 아니라 **손맛·물리 수치(중력/점프/속도/코요테 타임), 타격감(히트스톱/스크린 셰이크), VFX/셰이더 강도, UI 배치·크기·각도, 오디오 밸런스, 난이도 곡선 등의 미세조정(Fine-Tuning)**을 요청했다고 판단될 때에는 Phase 0~2의 모든 적용·빌드·전수 검증 과정을 거치지 마십시오. 즉시 해당 파라미터를 `<input type="range">` 슬라이더로 실시간 조작·체감할 수 있는 **단일 인터랙티브 HTML/Canvas 슬라이더 샘플**(`generative_ui` 지원 시 인라인 위젯/아티팩트, 미지원 시 단독 HTML 샘플; 수치 리드아웃·프리셋 초기화·JSON 복사 포함)을 먼저 출력하고, 사용자가 확정한 수치만 본 코드에 반영한 뒤 필요한 검증을 수행합니다. (`references/game_feel_tuning.md` §6 참조)
>
> **스킬 조합 규율**: 게임 개발 시 **`ljack-skill`은 중복 로드하지 마십시오** (핵심 하네스·UX·누끼 규율은 본 스킬에 이미 통합되어 있습니다). TypeScript/ESM·HTML5 계층 격리가 필요할 때만 `/ljack-gamecode`를 보조 아키텍처 가드로 함께 사용합니다.

> **⚠️ 버전 독립성 불변 원칙 (Version Independence Principle)**:  
> **본 프로토콜의 버전(v1.14.0)과 대상 게임의 자체 버전은 완전히 별개입니다.**  
> 대상 게임은 사용자가 명시한 버전 또는 표준 SemVer 기본값(`v0.1.0` / `v1.0.0`)부터 온전히 독립적인 생명주기를 갖습니다.

---

## 1. 작업 집중 원칙: Phase 1(코어·콘텐츠) vs Phase 2(상용 마감) 분리

초기 프로토타이핑과 콘텐츠 구현 단계부터 다국어 추출, 배포 패키징, 릴리즈 클리너를 동시에 강제하면 에이전트가 **게임의 재미·볼륨·연출 대신 보일러플레이트 작성에 토큰을 소진하고 조기 종료**합니다. 반드시 아래 단계 경계를 지킵니다.

```text
[Phase 0: 스펙 & 콘텐츠 볼륨 계약]
  - ROADMAP.md (또는 specs/milestones.json)에 마일스톤(M1~M4)과 최소 볼륨 목표 고정
       ↓
[Phase 1: 마일스톤별 수직 슬라이스(Vertical Slice) 연속 구현]  ◀── 출시 QA(i18n/봉인/패키징) 보류
  - M1(코어 조작·전투·타격감) ➔ M2(적/스테이지/패턴 볼륨) ➔ M3(성장·경제·오디오/VFX)
  - 매 마일스톤마다: 구현 ➔ 1만 틱/헤드리스 검증 ➔ 실제 실행/브라우저 시각·인터랙션 검증
  - ⛔ Anti-Stub: TODO, 빈 핸들러, 체크보드/비프음 방치 상태에서 완료 보고 절대 금지
       ↓
[Phase 2: 상용화 마감 & 플레이어블 검수 관문]
  - 사용자 플레이 검수(Playable Review Gate, F1/F2 튜닝)
  - i18n(--rewrite --strict) ➔ 원자적 세이브/플러시 ➔ F1 봉인 ➔ game_release_doctor.py (80점+ & 스텁 0건)
```

---

## 2. 안티-스텁 & 깊이 완주 규율 (Anti-Stub & Deep Execution Rules)

에이전트가 작업을 짧게 끊고 대충 마무리하는 현상을 막기 위해 다음 5대 규율을 강제합니다.

1. **규모가 클수록 마일스톤으로 쪼개어 각 단계를 완결한다**:
   - 한 번에 전체 게임을 얕게 훑지 않고 `M1 -> M2 -> M3 -> M4` 마일스톤을 순서대로 깊게 구현합니다.
   - 사용자가 특정 마일스톤 또는 전체 구현을 지시한 경우, **승인 관문(기획 상충·외부 자격 증명·최종 검수)**에 걸리지 않는 한 중간에 멈추거나 사용자에게 떠넘기지 않고 할당된 범위의 **Definition of Done(DoD)**을 끝까지 달성합니다.
2. **스캐폴드는 시작점이지 완성품이 아니다**:
   - `scripts/game_scaffolder.py`가 만든 기본 발판 4개/샘플 데모를 그대로 두고 "기본 게임 구현 완료"로 보고할 수 없습니다.
   - 착수 시 합의한 콘텐츠 볼륨(적 종류 수, 스킬/카드/아이템 수, 스테이지/웨이브 수, UI 화면 수)이 실제로 데이터·로직·렌더링에 반영되어야 합니다.
3. **폴백(Fallback) 방치 금지**:
   - 마젠타 체크보드, 단조로운 사인파 비프음, `ctx.fillRect` 단색 사각형만 남긴 상태는 "비상 폴백"이지 구현 완료가 아닙니다.
   - 외부 AI 에셋 파일이 아직 없는 환경이라면 **내장 `scripts/vector_asset_builder.py`, SVG 일러스트, 다층 프로시저럴 캔버스 드로잉, WebAudio 신스/엔벨로프 효과음**을 실제로 구현해 플레이어 눈에 상용 수준에 가까운 시각/청각 피드백이 보이게 만듭니다.
4. **숫자 틱 + 실제 화면/플레이 검증 필수**:
   - `tick_sim_runner.py` 통과만으로 끝내지 않습니다.
   - 웹/HTML5/Tauri 게임은 헤드리스 브라우저 DOM E2E(타이틀→시작→핵심 루프→상점/메뉴→게임오버/재시작, 0 console errors)와 **실제 스크린샷/레이아웃 확인**을 거쳐 UI 겹침·잘림·미작동 버튼을 직접 고친 뒤 보고합니다.
5. **스텁/더미 코드 잔존 금지**:
   - `TODO`, `FIXME`, `NotImplementedError`, 빈 이벤트 콜백, 하드코딩된 고정 승리 리턴이 남아 있으면 마일스톤 완료로 간주하지 않습니다.

---

## 3. 멀티 엔진 게임 런타임 하네스 10대 핵심 기둥

```text
[입력 디바이스: 키보드/마우스/게임패드] ──> [입력 버퍼 큐 & Stuck 방지 가드]
                                                         │
┌────────────────────────────────────────────────────────▼──────────────────────────────┐
│   게임 런타임 하네스 코어 (Pygame / Tauri+HTML5 / Godot 4.x / LÖVE(Love2D) / Rust+Python)│
│                                                                                       │
│  1. 결정론적 고정 틱과 렌더링 분리 (Fixed 60Hz: Pygame Dummy / Accumulator / Rust FFI) │
│  2. 헤드리스 1만 틱 시뮬레이터 (Headless 10k-Tick Sim Rig: 승패/불변식/안정성 검증)  │
│  3. 입력 버퍼링 & 안전망 (Input Buffering, Coyote Time, 전역 키 릴리즈 가드)          │
│  4. 충돌 감사 & Reachability Solver (AABB/서브스텝/플랫포머 도달성 및 턴제 데드락)   │
│  5. 게임 필 & 실시간 튜너 (F1 인게임 오버레이 실시간 조절 & F2 디스크 핫저장)        │
│  6. ⭐ 플레이어블 검수 관문 (Playable Review Gate: 배포 전 사용자 직접 플레이 피드백) │
│  7. 세이브 데이터 원자적 안전망 (Atomic Save Rig: 저장 중 강제종료 시 파손 방지)     │
│  8. 다국어 & 상용 릴리즈 봉인 (Production Seal, i18n, Steam/Tauri/Godot 배포 준비)    │
│  9. 🎨 그래픽 실전 툴 나침반 (UI=벡터/SVG, 일러스트=SDXL, 도트=SD1.5, 효과=셰이더)   │
│ 10. 🎵 무결점 오디오 런타임 하네스 (Audio Safety: 더미 폴백, WebAudio 가드, 3-Bus)   │
└────────────────────────────────────────────────────────┬──────────────────────────────┘
                                                         │
         [Phase 1 마일스톤 검증 PASS ➔ Phase 2 플레이 검수 ➔ 상용 닥터 감사 ➔ 릴리즈 봉인]
```

- **기둥 1: 고정 틱과 렌더링 분리**: Pygame Dummy 가드, Tauri Accumulator 루프, Godot `_physics_process`, **LÖVE(Love2D) 60Hz Accumulator + 순수 Lua 코어(`src/core/sim.lua`)**, Rust 코어 + Python FFI 이원화 분리 (TypeScript/HTML5에서 엄격한 파일 계층 격리가 필요할 경우 `/ljack-gamecode` 규약과 병행).
- **기둥 1-B: 엔진-에디터 분업 & 외부 2D 레벨 에디터(`LDtk` / `Tiled`) 양방향 규율**:
  - **엔진 선정**: 코드 중심 빠른 2D 코어 반복은 **LÖVE(Love2D)**, 복잡한 반응형 UI/인스펙터 시각 조립·3D·멀티플랫폼 빌드는 **Godot 4.x**를 우선 검토합니다.
  - **Godot 에디터 친화성 규율**: 정적 UI(`Control` 계열)·캐릭터·맵 노드는 `_draw()`/`Node.new()` 코드 생성 대신 **`.tscn` 씬 트리 노드**로 구성하고(동적 스폰만 `instantiate()`), 조절 수치는 **`@export`**로 노출하며, UI 스킨·스탯은 **`Theme`/`Resource (.tres)`**로 분리합니다(`references/godot_engine_guide.md` §8).
  - **Love2D 경량 튜너 & 범용 에디터 재발명 금지**: Love2D 안에 거대한 범용 씬/타일 에디터를 새로 구현하지 않습니다. 대신 **`data/ui_layout.json`** 기반 인게임 경량 튜너(`[F1]`/`[F2]` 드래그·슬라이더, `[F5]` 핫 리로드)와 외부 레벨 에디터(`LDtk`/`Tiled`) 연동을 사용합니다.
  - **외부 레벨 에디터(`LDtk` / `Tiled`) 양방향 연동**: 사용자가 에디터에서 그린 `.ldtk`/`.tmj` JSON을 게임이 파싱할 뿐 아니라, AI가 초기 스테이지 초안을 생성할 때도 코드 내 `map = {{1,1,1}...}` 하드코딩을 금지하고 **`.ldtk`(`IntGrid`+`Entities`) 또는 `.tmj` 파일로 생성**해 사용자가 에디터에서 즉시 열어 수정할 수 있게 합니다(`references/love2d_and_level_editors_guide.md`).
- **기둥 2: 헤드리스 1만 틱 & 실제 시각(GUI/DOM) E2E 검증**:
  - 렌더링 없이 1만 틱 이상을 오프라인으로 고속 실행해 무한 루프, NaN 오염, 메모리 누수, 승패 불변식을 검증.
  - 웹/Tauri뿐만 아니라 **Godot·Pygame 등 모든 GUI 엔진에서도 실제 창(OpenGL/Viewport PNG 캡처) 기반 시각 E2E 검증**(모달·플로팅 HUD 간격·텍스트 잘림·불필요한 스크롤바·다중 창 크기/미니 모드 전환·실시간 언어/키바인딩 전환)을 직접 눈으로 확인.
- **기둥 3: 입력 버퍼링, 비간섭 단축키 & 안전망**:
  - 프레임 드랍 시 입력 씹힘 방지, 게임 종료·모달 진입 시 물리 입력 해제, **모달·키바인딩 리스닝·텍스트 입력 중 전역 단축키 마스킹 가드**.
  - **이동 중 단축키 입력 시 멈춤 방지**: 게임플레이 조작을 실제로 봉쇄하지 않는 **비차단 오버레이/플로팅 창**을 단축키로 토글하거나 `Esc`로 닫을 때 모달 전용 입력 강제 해제(`latch_held_actions`)를 실행하지 않아, 이동 키를 누른 채 UI 창을 여닫아도 캐릭터 이동이 끊기지 않도록 유지합니다 (물리 입력 강제 해제는 실제 모달·일시정지 메뉴처럼 조작을 차단할 때만 수행).
- **기둥 4: 충돌 감사, Reachability Solver, 틈새 낙하 & 경제 불변식**:
  - 플랫포머/액션: 투사체 관통 방지 서브스텝 및 도달 불가능 발판(`tick_sim_runner.py`) 사전 감지.
  - **발 스탠스 기준 콜라이더 & 틈새 낙하 역검증**: 치비 캐릭터 등 머리 폭이 넓은 경우라도 바닥 충돌체는 실제 신발/스탠스 폭 기준 `CapsuleShape2D` 등을 사용하여 좁은 발판 틈새를 공중에서 다리처럼 건너지 않도록 차단하고, 물리 봇에서 틈새 낙하를 함께 검증.
  - 턴제/카드(TCG)/로그라이크: 드로우·자원 고갈, 턴 무한 루프, **상점 최소 재고(`stock >= 1`)·허브 전이 불변식** 등 소프트락/경제 붕괴 0건 시뮬레이션 검증.
- **기둥 5: 게임 필(Game Feel), 플로팅 UX, 실시간 튜너 & 전환 위생**:
  - 코요테 타임, 점프 선입력 버퍼, 히트스톱/카메라 셰이크/파티클, **인게임 실시간 손맛 튜너([F1] 오버레이, [F2] 핫저장)** 및 `prefers-reduced-motion` 애니메이션 배려 지원.
  - **비차단 드래그 플로팅 창 & `Esc` LIFO 스택**: 상시 보조 창을 비모달 플로팅 형태로 제공할 때는 화면 디밍이나 키보드 포커스 납치 없이 타이틀바 드래그·뷰포트 경계 클램핑·클릭 시 최상단 Z-승격을 지원합니다. `Esc` 키는 열린 드롭다운/입력 포커스 해제 ➔ **가장 앞(최상단 Z)에 있는 비차단 창 1개씩 닫기** ➔ 닫을 창이 없을 때만 시스템 메인 메뉴 열기 순서(LIFO)로 일관되게 동작합니다.
  - **탭 전환 레이아웃 불변(Zero Layout Shift) & 무지연 알림 교체**: 동일 창 내 탭이나 필터를 전환할 때 헤더 제목·탭 버튼 폭(`custom_minimum_size` + `clip_text`)·보조 영역 높이·스크롤바(`SCROLL_MODE_SHOW_ALWAYS`)가 변해 창 크기나 마우스 클릭 위치가 흔들리지 않도록 고정합니다. 또한 상태 안내 토스트는 긴 대기열 적체나 느린 페이드인으로 한 박자 늦게 반응하지 않도록 최신 알림 우선으로 즉시 표시합니다.
  - **상용 UI/HUD 레이아웃 원칙**: 화면 상하단을 통째로 가리는 프로토타입형 단일 바 대신 시야를 살리는 **플로팅 HUD·메뉴 드로어·시각 키 설정**과 일관된 정보 계층으로 구성.
  - **서브 뷰 및 맵 전환 위생(Transition Hygiene)**: 팩 개봉 결과 배너, 호버 프리뷰 툴팁, NPC 감정 타이머는 뷰 이탈·재진입 시 반드시 초기화하며, **맵·스테이지 전환 시 미수령 드랍·투사체·플로팅 텍스트의 좌표계 및 스테이지 그룹 정리**로 `(0, 0)` 원점 잔상 등 시각 오염을 차단.
- **기둥 6: 플레이어블 검수 관문 & 유저 피드백 트리아지 루프 (Playable Review Gate & Triage Loop)**:
  - Phase 2 진입 시 사용자에게 로컬 실행 명령과 밸런스 파라미터 요약표를 제출하고 직접 플레이/시각 검수를 수렴합니다.
  - 유저 관점 피드백이 수집되면 **`[의도된 사양 vs 수정 필요 사항 분류]` ➔ `[순차 질의(/grill-me) 기반 해결책 합의 및 단계별 체크리스트 아티팩트 확정]` ➔ `[Phase별 구현 → 헤드리스·물리·시각 PNG E2E 검증 → 잔여 오류 수정 반복]`** 루프로 완결합니다.
- **기둥 7: 세이브 데이터 원자성 & 경제 커밋 즉시 저장**:
  - 임시 파일 쓰기 및 `os.replace` 원자적 교체로 충돌/정전 시 세이브 파일 깨짐(Corruption) 방어.
  - **세이브스커밍/유실 방어**: 카드팩 개봉·단품 구매·거래·덱 저장·이벤트 선택 등 모든 랜덤/경제 커밋 직후 디바운스를 기다리지 않고 **즉시 동기 저장(`saveRunNow()`)**하고, `beforeunload`/`pagehide`에도 플러시 가드를 연결.
- **기둥 8: 다국어(런타임 UI 전파), 아이콘 분리 & 상용 릴리즈 봉인 (Phase 2 적용)**:
  - `locales/` 다국어 사전 탑재, 동적 조합 위젯/메뉴의 **`refresh_labels()` 전파 및 E2E 실시간 언어 왕복 검증**, 상용 빌드 시 `F1` 손맛 튜너 자동 봉인(`PRODUCTION_BUILD=True`), **독자 중심 문서화(README/주석 내 변경점 찌꺼기 배제)**, 스팀/웹/데스크톱 배포 패키징 지원 (스팀 AppID 및 SDK 연동은 개발자 자격 정보 제공 시 활성화).
  - **앱 아이콘 vs 인게임 심볼 분리**: 데스크톱/창 아이콘(`app_icon.png`, `src-tauri/icons/*`, 풀블리드 `1024x1024` 무여백 원본)과 인게임 카드 뒷면/문장 SVG를 분리 관리.
- **기둥 9: 🎨 그래픽 실전 툴 나침반 (Game Art Toolchain Compass)**:
  - UI/프레임/뱃지는 **Figma / SVG 벡터**로 가볍고 깨짐 없게 구축 (내장 `scripts/vector_asset_builder.py` 즉시 활용 가능).
  - 캐릭터/배경 원화 및 NPC 표정 바리에이션(`Base->Excited/Tired/Deal`)은 **Gemini 멀티레퍼런스 이미지 모델 / Batch API** 또는 **SDXL 1.0 + ComfyUI**로 가운데 일러스트에만 분리 투입.
  - **누끼·비용·IP·히트박스 정합 규율**: `#FFFFFF` vs `#123466` 이원 배경으로 흰색 의복/스티커 경계 보존, `#479be6` 보색 시트 검수, IP 금칙 모티프·임의 레벨 별표 차단, 무료 등급 이미지 차단(`limit: 0`) 확인, 대량 생성 시 Batch API(50% 절감)·SDXL 하이브리드 적용, **타일·발판·발바닥 스프라이트 외곽선과 물리 히트박스 ±1px 정렬**.
  - 2D 도트/픽셀아트는 **AI 생성(Nano Banana / SD 1.5+Pixel LoRA) ➔ `perfectPixel` 논리 격자 스냅(고해상 배경은 `div=2/3/4` 확대 비교로 하모닉 오검출 방지, `NEAREST` 정수 업스케일) ➔ `sprite-gen` (`background-tile` 심리스 타일, `FASTOCTREE` 양자화 후 `recolor` 결정론적 팔레트 스왑, `pixel_unfake` 아틀라스 추출)** 또는 **Aseprite**로 정제하고, 회전/발광 이펙트는 **게임 엔진 2D 셰이더**로 동적 구현합니다.
  - **하이브리드 비트맵 폰트 & 선형 업스케일링 규율**: 픽셀 아트 게임(`Nearest` 기본 텍스처 필터 + 뷰포트 스케일링)에서도 대형 창/전체화면 UI 문자가 깨지지 않도록 기본 글꼴(`base_font`)과 다국어 비트맵/레트로 폴백 글꼴(`fallbacks` 체인)을 분리 조합하고, 기준 임베디드 래스터 크기를 고정한 뒤 텍스트 컨트롤 노드에만 `LINEAR` 필터링 스케일링을 적용(`references/godot_engine_guide.md` §7 참조).
  - *외부 이미지 생성 툴이 없는 로컬 코딩 환경에서는 체크보드 더미로 방치하지 말고 완성도 있는 SVG/프로시저럴 아트와 에셋 ID 분리 구조로 우선 구현한 뒤 추후 최종 아트로 교체합니다.*
- **기둥 10: 🎵 무결점 오디오 & 사운드 런타임 하네스 (Audio Safety & Sound Rig)**:
  - 사운드카드 미연결/헤드리스 환경 크래시 방지(Pygame 더미 오디오 폴백).
  - 웹 브라우저(Tauri/HTML5) 오토플레이 차단 해제(User Gesture Unlock Guard).
  - 독립 3계층 볼륨 버스(Master / BGM / SFX), 페이드 트랜지션, 동시 발음수(Voice Polyphony) 제어.

---

## 4. 자율 게임 에이전트 10대 실행 강령

1. **버전 독립성 준수**: 게임 프로토콜 버전(v1.14.0)과 대상 게임 고유 버전(`v0.1.0`)을 분리한다.
2. **단계 집중과 볼륨 계약 선행**: 착수 시 `ROADMAP.md`에 마일스톤과 최소 콘텐츠 볼륨을 정의하고, Phase 1에서는 게임플레이·콘텐츠·연출 깊이에 집중한다.
3. **스텁·빈 껍데기·폴백 방치 금지**: `TODO`, 빈 핸들러, 체크보드/비프음만 남긴 채 마일스톤을 완료 처리하지 않는다.
4. **기술 결함은 무중단 자가 치유한다**: 충돌 버그, 맵 차단, 무한 루프, 콘솔 에러는 사용자에게 묻지 않고 시뮬레이터와 DOM E2E로 스스로 해결한다.
5. **실제 플레이/시각 검증 수행**: 틱 시뮬레이션뿐 아니라 실제 화면 렌더링·조작 흐름(브라우저/실행 창)에서 UI 깨짐과 인터랙션 결함을 직접 확인한다.
6. **손맛과 재미는 사용자에게 검수받는다 (Playable Review Gate)**: 코어와 콘텐츠가 갖춰진 후 로컬 실행 스크립트와 밸런스 요약표를 제출하고 직접 플레이 검수를 요청한다.
7. **Phase 2 상용 안전망 적용**: 출시 준비 단계에서 원자적 교체(`os.replace` / `saveRunNow()`), `PRODUCTION_BUILD` 디버그 봉인, `localization_linter.py --rewrite --strict` 다국어 치환을 적용한다.
8. **사용자 표면 UX 카피 & 독자 중심 문서화 준수**: 인게임 UI/사전/웹 패키저 출력물에서 내부 개발 용어(`ljack`, `하네스` 등) 노출을 차단하고, 코드 주석과 README에서 시점 의존 메모를 배제한다.
9. **보일러플레이트 스캐폴더는 출발점만 제공**: `scripts/game_scaffolder.py`로 초기 뼈대를 잡되, 즉시 대상 게임 고유의 메카닉과 풍부한 콘텐츠 데이터로 대체·확장한다.
10. **상용 릴리즈 닥터 전수 검사**: 최종 릴리즈 전 `scripts/game_release_doctor.py` 80점 이상 및 스텁 0건을 검증한다.

---

## 5. 상용 게임 자율 실행 3-Phase 표준 파이프라인

```text
[Phase 0: 기획 볼륨 고정 & 엔진 스캐폴딩]
  - ROADMAP.md 작성 (M1~M4 마일스톤, 적/아이템/스테이지 최소 수량, DoD 명시)
  - 엔진 스택 결정 ➔ scripts/game_scaffolder.py 호출 (또는 ljack-gamecode 코어 구축)
       ↓
[Phase 1: 수직 슬라이스 반복 구현 (M1 ➔ M2 ➔ M3)]
  - Fixed 60Hz 루프, 코요테 타임/버퍼링/타격감, 적 AI·레벨·경제·VFX·SVG/프로시저럴 아트·오디오 구현
  - 마일스톤마다: scripts/tick_sim_runner.py (1만 틱) + 실제 실행/DOM E2E & 화면 확인 ➔ 자가 치유
  - ⛔ 스텁 0건 & 마일스톤 볼륨 목표 달성 전까지 다음 마일스톤/종료로 넘어가지 않음
       ↓
[Phase 2: 플레이어블 검수 & 상용 릴리즈 봉인 (M4)]
  - scripts/play_preview_launcher.py로 조작법 및 밸런스 요약 제출 ➔ 사용자 직접 플레이/유저 테스트 검수 [F1/F2]
  - 유저 피드백 트리아지: 의도/수정 분류 ➔ 순차 질의·체크리스트 확정 ➔ (구현 ➔ 1만 틱/물리/시각 스크린샷 검증 ➔ 수정) 반복
  - localization_linter.py --rewrite --strict ➔ PRODUCTION_BUILD 봉인
  - scripts/game_release_doctor.py (80점+ & 스텁 0건) ➔ 배포 패키징 완결

[다중 도메인 병렬 확장 (보스·몬스터·아이템·스킬 등 복합 고도화 시)]
  ① 코드 선조사 + 순차 인터뷰(/plan + /grill-me) ➔ 파일 소유권 매트릭스 포함 마스터 플랜 승인
  ② SSOT 공유 계약 선고정 (progression_curve/스탯·시그널·레거시 별칭 규약)
  ③ 도메인별 전문 서브에이전트 병렬 실행 (독점 소유 파일만 수정, 공유 진입점·GPU/엔진/세이브 동시 실행 금지)
  ④ 메인 에이전트 순차 에셋 빌드 ➔ 공유 파일 통합 & 순환 참조/헤드리스 Autoload 의존 차단
  ⑤ 엔진 리임포트 ➔ 헤드리스·물리봇·OpenGL/DOM E2E 순차 실행 ➔ 스냅샷 직접 열람·UI 보정·재검증
```

---

## 6. 내장 자동화 도구 및 참조 레퍼런스

### 🛠️ 내장 스크립트 도구 (`scripts/`)
- `scripts/vector_asset_builder.py`: 초경량 SVG 카드 프레임 및 뱃지 빌더 (comic 카툰풍 / metallic 메탈릭풍 지원).
- `scripts/game_scaffolder.py`: Pygame, Tauri, Godot, Rust+Python Hybrid, LÖVE(Love2D) 골격 즉시 생성.
- `scripts/game_release_doctor.py`: 상용 출시 준비도(0~100), **소스 내 `TODO`/`FIXME`/미구현 스텁 탐지 & 에셋 매니페스트 실체 파일 점검**, 저장·오디오 안전망, 풀블리드 아이콘·모션 배려·UX 카피 정적 진단 닥터.
- `scripts/localization_linter.py`: 다국어(i18n) 번역 무결성 감사, `--strict` CI 게이트, `--rewrite` 기반 원본 소스 코드 인플레이스 자동 치환(`t("KEY")`) 및 런타임 헬퍼 스캐폴딩 도구.
- `scripts/tick_sim_runner.py`: Reachability Solver 및 헤드리스 1만 틱 고속 시뮬레이터.
- `scripts/play_preview_launcher.py`: 엔진 자동 감지 기반 플레이 검수 브리핑 도구.
- `scripts/web_packager.py`: WebAssembly(HTML5) 브라우저 웹 프리뷰 패키저.

### 📚 심화 참조 레퍼런스 (`references/`)
- [Rust 코어 + Python 인터페이스 이원화 가이드](references/rust_hybrid_game_guide.md): Rust 60Hz 결정론적 시뮬레이션 & Pygame ctypes C-ABI 연동.
- [오디오 & 사운드 런타임 하네스 가이드](references/audio_runtime_harness_guide.md): 무음 디바이스 크래시 방지, WebAudio 제스처 가드, 3-Bus 볼륨 공식.
- [게임 그래픽 종류별 실전 툴 나침반 & 구축 가이드](references/game_graphics_toolchain_guide.md): 상황별 툴 선정(UI=Figma/SVG, 원화=SDXL, 도트=SD1.5, 효과=셰이더) 및 실전 구축법.
- [스팀(Steam) 상용 출시 및 스팀웍스 연동 가이드](references/steam_publishing_guide.md): 원자적 세이브, Steamworks SDK, 스팀덱 최적화.
- [Tauri + HTML5/Canvas 게임 하네스 가이드](references/tauri_html5_guide.md): Accumulator 고정 틱, Node 헤드리스 테스트, Tauri 배포.
- [LÖVE (Love2D) & 외부 레벨 에디터(`LDtk`/`Tiled`) 가이드](references/love2d_and_level_editors_guide.md): 순수 Lua 60Hz 코어, `F1/F2/F5` 경량 UI 튜너, `.ldtk`/`.tmj` 양방향 레벨 워크플로우.
- [고도 엔진 (Godot 4.x) 게임 하네스 가이드](references/godot_engine_guide.md): _physics_process 분리, `--headless` 1만 틱, CanvasLayer F1 튜너, `.tscn`+`@export` 에디터 분업.
- [게임 필(Game Feel) & 손맛 튜닝 가이드](references/game_feel_tuning.md): 코요테 타임, 점프 버퍼링, 히트스톱 공식.
- [충돌 판정 및 물리 터널링 방지 가이드](references/collision_and_physics.md): AABB 충돌 및 서브스텝 구현 명세.

---

## 7. 프로토콜 버전 진화 이력

- **v1.0.0 ~ v1.5.0**: 게임 런타임 하네스 10대 기둥, 헤드리스 1만 틱 러너, F1/F2 튜너, 원자적 세이브, 그래픽 툴 나침반, 오디오 하네스, `--rewrite` i18n 치환기.
- **v1.6.0 ~ v1.7.0**: 상대 경로 이식성, 멀티레퍼런스 AI 누끼/비용 가이드, 즉시 동기 저장, 서브 뷰 전환 위생, 풀블리드 아이콘·DOM E2E 검증.
- **v1.8.0 (Milestone Vertical-Slice & Anti-Stub Edition)**:
  - **Phase 1(코어·콘텐츠) / Phase 2(상용화 마감) 분리**: 개발 초반부터 출시 QA 규칙으로 토큰이 새는 문제를 차단하고 게임플레이·콘텐츠 볼륨에 집중.
  - **안티-스텁 & 깊이 완주 규율 신설**: 스캐폴드 방치, 체크보드/비프음 방치, `TODO`/빈 핸들러 상태에서의 조기 완료 보고 금지 및 `ljack-skill` 중복 호출 배제.
  - **`game_release_doctor.py` 확장**: 소스 내 미구현 스텁(`TODO`/`FIXME`/`NotImplementedError`) 탐지 및 `asset_manifest.json` 실파일 연결률 어드바이저리 추가.
- **v1.9.0**:
  - **발 스탠스 기준 캡슐 콜라이더 & 틈새 낙하 역검증**: 치비 캐릭터 머리 폭 기준 평면 박스로 인한 공중 다리 현상을 막기 위해 `CapsuleShape2D` + 틈새 낙하(Gap Drop) 역검증과 스프라이트 외곽-히트박스 ±1px 정렬 원칙을 `SKILL.md`와 `collision_and_physics.md`에 명문화.
  - **Godot 4.x 실제 시각(OpenGL Viewport PNG) E2E & 정적 타입 체크리스트**: `--headless` 외에 실제 렌더링 스크린샷 검수 절차, `:=` 타입 추론/캐시 함정, 동적 `refresh_labels()` 다국어 전파 패턴을 `godot_engine_guide.md`에 통합.
  - **플로팅 HUD & 전환/입력 위생 강화**: 프로토타입 단일 바 지양, 모달·키설정 리스닝 중 전역 단축키 마스킹, 맵 전환 시 미수령 드랍·플로팅 텍스트 좌표계 정리 규율 반영.
- **v1.10.0 (Interactive Fine-Tuning Slider Sample Edition)**:
  - **미세조정 Fast-Path 신설**: 수치·손맛·밸런스·연출·UI 배율 미세조정 요청 시 Phase 0~2 전체 적용 파이프라인을 거치지 않고, `<input type="range">` 슬라이더로 즉시 시험·수치 복사 가능한 인터랙티브 샘플을 우선 출력하도록 규정(`game_feel_tuning.md` §6).
- **v1.11.0 (Floating Window UX, Crisp Hybrid Font & Input Continuity Edition)**:
  - **비차단 드래그 플로팅 창, `Esc` LIFO 스택 & 이동 중 단축키 멈춤 방지**: 화면 디밍/조작 차단 없는 비모달 플로팅 창(드래그·클릭 Z-승격·뷰포트 클램핑), `Esc` 최상단 창 1개씩 닫기 ➔ 빈 상태에서 시스템 메뉴 열기, 비차단 창 토글/`Esc` 닫기 시 이동 키 홀드 비간섭(`latch` 생략) 규율 반영.
  - **탭 전환 레이아웃 불변(`Zero Layout Shift`) & 하이브리드 비트맵 폰트**: 탭 전환 시 제목·탭 버튼 폭(`custom_minimum_size` + `clip_text`)·보조 영역·스크롤바(`SCROLL_MODE_SHOW_ALWAYS`) 고정으로 UI 흔들림을 차단하고, 다국어 폰트 폴백 체인(`base_font` + `fallbacks`) 및 기준 래스터 고정(`fixed_size`) + 노드별 `TEXTURE_FILTER_LINEAR` 스케일링 레시피를 `godot_engine_guide.md` §7에 통합.
  - **무지연 토스트 알림 교체 원칙**: 연속 상태 알림 발생 시 대기열 적체와 페이드인 지연을 제거해 한 박자 느린 반응감을 방지하는 패턴을 `game_feel_tuning.md` §7에 명문화.
- **v1.12.0 (Playtest Triage & Iterative Fix Loop Edition)**:
  - **유저 테스트 피드백 트리아지 & 반복 수정 루프 규범화**: 플레이테스트/시각 점검 피드백 수신 시 `의도된 기획(유지) vs 수정 필요(결함)` 분류 ➔ 순차 질의(`/grill-me`)로 구체적 해결책과 보류 항목 합의 및 체크리스트 아티팩트 고정 ➔ `구현 → 헤드리스·물리·시각 E2E 검수 → 잔여 결함 수정` 반복 완주 프로토콜을 기둥 6·Phase 2에 통합.
- **v1.13.0 (Contract-First Multi-Agent Parallel Orchestration Edition)**:
  - **계약 선행 멀티 에이전트 병렬 오케스트레이션 신설**: 다중 콘텐츠 도메인(보스·몬스터·아이템·스킬 등) 동시 고도화 시 `선조사·순차 인터뷰(/plan + /grill-me) ➔ SSOT 공유 계약 선고정 ➔ 파일 소유권 격리 전문 서브에이전트 병렬 구현(공유 진입점·GPU 프리렌더·세이브 테스트 동시 실행 금지) ➔ 메인 순차 에셋 빌드·통합·순환참조 해소 ➔ 순차 리임포트/E2E/스냅샷 직접 시각 검수 & UI 폴리싱` 5단계 표준 파이프라인을 명문화.
- **v1.14.0 (Current - Multi-Engine Tooling, Editor Coop & Pixel Pipeline Edition)**:
  - **LÖVE (Love2D) 엔진 & `LDtk`/`Tiled` 양방향 레벨 워크플로우 공식 통합**: 100% 순수 Lua 60Hz 코어 스캐폴딩(`game_scaffolder.py --type love2d`, `play_preview_launcher.py`, `game_release_doctor.py`), 범용 에디터 재발명 금지 규율, `data/ui_layout.json` 기반 `F1`/`F2`/`F5` 경량 UI·밸런스 튜너, 하드코딩 배열 대신 `.ldtk`/`IntGrid` 및 `.tmj` 파일 생성·핫 리로드 패턴을 `references/love2d_and_level_editors_guide.md`로 신설.
  - **Godot 4.x 에디터-코드 분업 규율 강화**: 정적 UI·배치 코드 생성(`_draw`/`Node.new`) 방지 및 `.tscn` 노드·`@export` 인스펙터·`Theme/Resource (.tres)` 분리 원칙을 `godot_engine_guide.md` §8에 명문화.
  - **AI 픽셀아트 정제 파이프라인(`perfectPixel` + `sprite-gen`) 통합**: 자동 격자 검출 하모닉 오검출 방지(`div=2/3/4` 확대 비교), `NEAREST` 정수 업스케일, `background-tile` 심리스 타일링(`2×` 검수), `FASTOCTREE` 양자화 후 `recolor` 결정론적 팔레트 스왑 워크플로우를 `game_graphics_toolchain_guide.md`에 반영.
