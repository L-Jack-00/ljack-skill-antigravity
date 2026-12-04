# 🎨 게임 그래픽 종류별 실전 툴 나침반 & 구축 가이드
## (When to use What Tool - Game Art Pipeline)

인디 게임 개발 시 그래픽 에셋의 종류(UI, 일러스트, 도트, 이펙트)에 따라 **가장 가볍고 효율적인 툴을 선택하고 구축하는 실전 나침반**입니다.  
엄격한 해상도나 포맷 규칙에 얽매이지 않고, **어느 때에 어떤 도구를 써야 하는지** 직관적으로 파악할 수 있도록 정리되어 있습니다.

---

## 🧭 1. 그래픽 종류별 실전 툴 선정 나침반

```text
Q. 지금 만들려는 그래픽이 무엇인가요?
│
├── [A] 카드 틀, 테두리, 뱃지, 버튼, 게이지 바, 아이콘 (UI 에셋)
│     └── 👉 툴: Figma (무료 웹) + SVG 벡터 코드 + Game-icons.net
│           - 핵심: AI로 통짜 그림 그리지 말고, 가벼운 벡터(SVG)나 엔진 자체 9-패치로 뚝딱 만들기!
│           - 장점: 2~10 KB 초경량, 모바일~4K 절대 깨지지 않음, 밖으로 튀어나오는 돌출 뱃지 배치 자유자재.
│
├── [B] 카드 속 캐릭터, NPC 초상화(표정 변형), 몬스터, 로고, 컷씬 (고화질 일러스트)
│     └── 👉 툴: Gemini 멀티레퍼런스 이미지 모델 / Batch API + SDXL 1.0 + ComfyUI (코랩/로컬 GPU)
│           - 핵심: 프레임·텍스트는 UI 코드에 두고 원화에만 투입! NPC 표정(Base->Excited/Tired)은 Base 이미지를 참조로 고정해 일관성 유지.
│           - 대량 제작(500장+): SDXL/LoRA 로컬 배치 생성과 Gemini Batch API(50% 할인)를 혼합하는 하이브리드 전략으로 비용 절감.
│
├── [C] 2D 액션 캐릭터, 타일셋, 걷기/공격 프레임 (레트로 도트 감성)
│     └── 👉 툴: SD 1.5 + PixelArt LoRA + ControlNet ➡️ Aseprite / LibreSprite
│           - 핵심: AI로 1차 시트 뼈대를 잡고, Aseprite에서 도트 픽셀을 미세 다듬기.
│           - 장점: 32x32, 64x64 네이티브 도트 격자 일관성 유지.
│
└── [D] 마법진 회전, 포탈, 보석 반짝임, 피격 번쩍임 (살아 움직이는 효과)
      └── 👉 툴: 게임 엔진 2D 셰이더 (Shader 코드 3~5줄)
            - 핵심: 무거운 그림 대신 코드로 실시간 회전/발광(Glow) 연출!
            - 장점: 텍스처 용량 0 KB, 살아 숨 쉬는 게임다운 생동감.
```

---

## 🛠️ 2. 상황별 최적 툴 구축 및 연동 방법

### 1) UI 프레임 & 뱃지 제작 (Figma & SVG)
- **Figma (웹 기반, 설치 불필요)**:
  - 브라우저에서 바로 열고, AI가 작성한 SVG 코드를 `Ctrl+V`로 붙여넣으면 즉시 벡터 오브젝트로 편집 가능.
  - 마우스 드래그로 크기 조절, 색상 변경, 하스스톤식 돌출 뱃지 배치 테스트에 최적.
  - 완성 후 **[Export ➡️ SVG]**로 내보내어 Godot 4에 바로 드래그 앤 드롭.
- **Game-icons.net (무료 게임 아이콘 보물창고)**:
  - 칼, 방패, 포션, 하트, 해골 등 4,000개 이상의 게임 심볼을 SVG로 무료 제공.
  - 다운받아 카드 뱃지 중앙에 얹기만 하면 10초 만에 상용 UI 완성.
- **스타일 분기 팁**:
  - **리얼리스틱 판타지 (하스스톤 스타일)**: 금속 그라데이션, 베벨 하이라이트, 보석 림.
  - **캐주얼/만화풍 (슬레이 더 스파이어 스타일)**: 두꺼운 검은 먹선(8~14px), 단순하고 경쾌한 카툰 색상 블록.

### 2) 고화질 일러스트 & 멀티레퍼런스 NPC 바리에이션 (Gemini / Batch API / SDXL + ComfyUI)
- **일관성 유지형 NPC 표정/포즈 변형 (Multi-Reference Workflow)**:
  - 동일 캐릭터의 상태별 바리에이션(`Base` ➔ `Excited` / `Tired` / `Deal`)을 생성할 때는 반드시 `Base` 완성본을 레퍼런스 이미지로 함께 전달해 얼굴형·복장·3:4 상반신 구도를 고정합니다.
  - 재생성 비용 손실을 막기 위해 API 응답 원본은 `assets/_raw_cache/`에 보존하고, 리사이즈·누끼 후처리만 별도 실행합니다.
- **누끼용 이원 배경 전략 (`#FFFFFF` vs `#123466`)**:
  - 기본 캐릭터는 순백색(`#FFFFFF`) 스튜디오 배경으로 생성하되, **흰색 의복·흰색 눈·스티커 외곽선·앱 로고**처럼 흰색이 전경과 섞일 수 있는 에셋은 반드시 짙은 코발트 블루(`#123466`) 등 고대비 단색 배경에서 생성해 알파 분리 경계를 깨끗이 보존합니다.
  - 후처리 완료본은 `#479be6` 보색 시트에 합성하여 5px 이하 좁은 틈의 미제거 배경 포켓이나 흰색 프린지가 남았는지 육안/픽셀 검사를 수행합니다.
- **프롬프트 금지 모티프 검수 & API 과금·쿼터 안전망**:
  - 초상화나 소품에 저작권 오인 요소(예: 특정 만화의 별 구슬, 초상화 내부 임의 레벨 별표/텍스트 배지)가 들어가지 않도록 네거티브 제약(`no floating level stars, no anime logo emblems`)을 명시합니다.
  - Gemini 이미지 생성 계열 모델은 무료 등급(Free Tier)에서 `limit: 0`으로 차단될 수 있으므로 사전 유료 등급(Pay-as-you-go) 확인이 필요하며, 500장 이상의 카드 일러스트 양산 시에는 **Gemini Batch API(단가 50% 절감)** 또는 **핵심 NPC/로고만 API 생성 + 일반 카드 원화는 로컬/코랩 SDXL + 스타일 LoRA 일괄 생성** 하이브리드 방식을 권장합니다.
- **데스크톱 앱 아이콘과 인게임 벡터 심볼 분리 & 풀블리드**:
  - 데스크톱/창 제목 표시줄 아이콘(`app_icon.png`, `src-tauri/icons/*`)과 인게임 카드 뒷면/문장 SVG(`app_icon.svg`)를 분리 관리합니다.
  - 데스크톱 풀블리드 아이콘은 반드시 **`1024x1024` 무여백 꽉 찬 구도**로 생성한 뒤 아이콘 번들러(`cargo tauri icon` 등)에 투입합니다.
- **코랩(Colab) 무료 T4 GPU 세팅 (SDXL + ComfyUI 대량 일러스트용)**:
  - 본체는 코랩 로컬 SSD(`/content/ComfyUI`)에서 3초 부팅.
  - 모델: `sd_xl_base_1.0.safetensors` (6.94GB) + `sdxl_vae.safetensors` (335MB).
  - VRAM 최적화 플래그: `--dont-upcast-attention --use-pytorch-cross-attention --listen`.
  - 터널: `cloudflared`로 안정적인 외부 접속 URL 확보.
- **주의할 점**: 프레임이나 글씨까지 AI에게 맡기지 말고, **카드 일러스트 창에 들어갈 캐릭터/배경 원화만** 렌더링하여 분리 투입할 것.

### 3) 2D 도트 스프라이트 & 픽셀아트 정제 파이프라인 (`perfectPixel` + `sprite-gen` / SD 1.5)
- **① AI 생성 픽셀아트 격자 정제 (`perfectPixel`)**:
  - Gemini(Nano Banana)나 SD 등으로 생성한 1차 픽셀아트는 JPEG 압축 노이즈, 안티앨리어싱 테두리, 불균일한 도트 폭을 포함할 수 있으므로 `perfectPixel` (`get_perfect_pixel`)로 논리 도트 격자에 스냅·양자화합니다.
  - **하모닉 오검출 방지 가드**: 16:9 고해상도 배경처럼 디테일이 촘촘한 이미지에서는 자동 격자 검출(`grid_size=None`)이 실제 도트 크기(예: 2px)보다 굵은 배수(예: 8~9px)를 잡을 수 있습니다. 반드시 원본 대비 `div=2`, `div=3`, `div=4` 후보를 함께 뽑아 **확대 크롭 시각 검수**로 네온/눈/외곽선 디테일이 보존되는 최적 격자를 확정합니다.
  - 최종 확대/배경화면 출력 시에는 반드시 정수 배율 **`NEAREST`(`Image.NEAREST`)** 보간만 사용합니다.
- **② 스프라이트 아틀라스, 심리스 배경, 팔레트 스왑 (`sprite-gen`)**:
  - **캐릭터/애니메이션 시트**: `sprite-gen` 파이프라인(`prepare → gen/gen-set → extract → compose-atlas`)으로 컴포넌트 행 단위 생성, 크로마키 언믹싱 알파 분리(`sprite-sheet-alpha.png` + `manifest.json.frame_layout`), `pixel_unfake`(Backbone Lattice) 고정 격자 스냅, 큐레이션 웹뷰 검수를 일괄 처리합니다.
  - **심리스 반복 배경 타일 (`background-tile`)**: `perfectPixel`로 정제한 배경에 `sprite-gen background-tile --axis x`를 적용하고, 리포트(`edge_to_interior_color_ratio`) 확인과 함께 좌우 `2×` 연결 이미지를 직접 눈으로 확인해 패럴랙스 끊김을 차단합니다.
  - **결정론적 컬러웨이 베이킹 (`recolor-palette` + `recolor`)**: `Image.Quantize.FASTOCTREE`(48~64색)로 포인트 네온/하이라이트를 유지한 채 색상을 정리한 뒤 `recolor-palette`로 팔레트를 추출하고, `recolor --match exact`로 `passthrough_pixels == 0` 검증이 보장된 색상 변형 시트/배경을 생성합니다.
- **③ 수작업 미세 보정 경로 (선택)**:
  - 로컬 SD 기반 워크플로우에서는 **SD 1.5 + PixelArtRedmond LoRA + ControlNet OpenPose**로 모션을 잡고 `Aseprite` 또는 `LibreSprite`에서 프레임별 도트를 미세 정리합니다. (SDXL은 픽셀 격자를 뭉개기 쉬우므로 지양)

### 4) 마법진 및 이펙트 (Godot 2D Shader)
- 무거운 그림을 돌리지 말고, 아래와 같은 셰이더 코드로 텍스처를 실시간 회전시킵니다:

```gdscript
// Godot 4 CanvasItem 회전 셰이더 예시
shader_type canvas_item;
uniform float speed = 1.0;

void fragment() {
    vec2 center = vec2(0.5, 0.5);
    vec2 uv = UV - center;
    float angle = TIME * speed;
    mat2 rot = mat2(vec2(cos(angle), -sin(angle)), vec2(sin(angle), cos(angle)));
    uv = rot * uv + center;
    COLOR = texture(TEXTURE, uv);
}
```

---

## 🏆 3. 상용 TCG 카드 레이어링 골든 룰 (Golden Rule)

카드는 절대 한 장의 평면 이미지로 만들지 않고, 3단계로 분업합니다:

```text
[Layer 1 - 바닥]  캐릭터 일러스트 (SDXL AI 원화 PNG)
      ▼
[Layer 2 - 중간]  카드 외곽 프레임 (가운데가 뚫린 SVG 벡터 창틀)
      ▼
[Layer 3 - 최상단] 밖으로 튀어나온 공격력/체력 뱃지 (SVG 벡터) + 동적 숫자 라벨
```

이 규칙만 지키면 어떤 인디 게임이라도 용량 부담 없이 가볍고, 4K 모니터에서도 선명하며, 게임 엔진에서 자유자재로 애니메이션을 넣을 수 있습니다!
