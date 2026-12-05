# 작업 기억 (2026-11-29 ~ 12-01 세션 요약)

이 저장소는 김과장(토목 현장 과장, 봉강~무안간 도로건설공사)의 AI 작업 저장소다.
새 세션은 이 파일부터 읽고 이어서 일한다. 답은 항상 **쉬운 한국어**로, 결과부터 짧게 보고한다.

## 일하는 원칙 (대표 지시)
- 삭제·덮어쓰기 금지(같은 이름이면 묻거나 `_v2`). 전역 설치·설정 변경은 먼저 묻는다.
- **크레딧이 드는 작업은 실행 전에 예상 비용을 알리고 승인받는다.** 실패해도 같은 생성을 반복하지 않는다.
- 외부 공개 자료에는 실제 현장명·회사명·차량 번호·실명·얼굴을 넣지 않는다. **실제 현장 사진은 쇼츠에 쓰지 않는다**(12/1 결정).
- 법령은 법제처(www.law.go.kr), 건설기준은 KCSC(www.kcsc.re.kr) 원문으로 확인하고 출처·시행일·조회일을 적는다.
- 상세 규정: `김과장주식회사/업무지침서.md`(v0.3), PC 폴더용 `김과장주식회사/CLAUDE.md`.
- 변경은 `claude/playwright-mcp-setup-ww57r9` 브랜치에 커밋·푸시한다.

## 환경 메모
- 허용 도메인: kcsc.re.kr, www.kcsc.re.kr, skills.sh, www.canva.com, api.elevenlabs.io, elevenlabsusercontent.com, www.moleg.go.kr, www.law.go.kr
- 막힌 곳: media.canva.com(Canva 원본 다운로드), www.dhlottery.co.kr(로또 통계), reddit, sleek.design, inference.sh
- **승인 카드(update_environment)는 매번 거절로 처리됨** → 도메인은 사용자가 직접 추가(환경 ⚙ → Network access → Allowed domains)하도록 안내.
- `npx skills find`는 프록시를 못 타서 0건 → `curl https://skills.sh/api/search?q=...`로 직접 조회.
- law.go.kr은 연속 조회 시 빈 화면 → 20초 간격으로 조회.
- PC 폴더 연결(Remote Control): PC `DESKTOP-04CSNV2`, 폴더 `E:\05_봉강~무안간 도로건설공사\00.김과장 주식회사` — 목록에는 보이나 클라우드 세션에 안 열림(앱 업데이트 필요 추정). PC 작업은 PC의 Claude Code 세션으로.
- HyperFrames CLI: `node .claude/skills/hyperframes/scripts/plugin-cli.mjs <command>` (0.9.107 고정). 한글 글꼴은 Pretendard(woff2, 프로젝트 assets/fonts).

## 산출물 위치
| 분야 | 파일 |
|---|---|
| MCP 설정 | `.mcp.json` (playwright, firecrawl, canva, notion) |
| 스킬 11개 | `.claude/skills/` (find-skills, xlsx, pdf, doc-coauthoring, vercel-react-best-practices, agent-browser, design-mobile-apps, ai-video-generation, hyperframes, hyperframes-cli, reddit-automation) |
| 현장 일지 | `현장일지/현장작업일지_봉강무안.xlsx` (+ Notion DB "현장 작업일지") |
| 노상 치환 | `현장도면/노상치환_단면도.{png,svg,dxf}`, `make_dxf.py` — 원지반 -0.80 m 절토 → 암성토 0.60 + 토사 0.20 (감리 협의). 폭 6.0 m·법면은 가정값, STA·협의일 빈칸 |
| 업무지침 | `김과장주식회사/업무지침서.md`, `김과장주식회사/CLAUDE.md` (조직도는 가안 — 실제 조직도 받으면 교체) |
| 가로수 간섭 | `쇼츠/이미지/가로수_간섭검토_실사_v1.png` (빨간 원 위치 보완 필요) |

## 김대리 쇼츠 시리즈 (`쇼츠/토목시리즈/`)
- 콘티 1~12편 **확정** (7~12편은 Claude 초안 기반). 9편 역T형 옹벽, 11편 발파+브레이커 기계굴착, 12편 아스콘 포장·동상방지층·아스콘 기층.
- 법령 정정 반영: 화약류 사용**허가**(총포화약법 18조), 하천수 일시 사용 **신고**(하천법 50조의2), 하도급 통보 30일·감리 통보 인정(건산법 29조6항, 시행령 32조).
- **그림체: 한국 웹툰풍** (`캐릭터설정.md`). 이전 블록/Canva 그림은 보관만.
- 웹툰 그림: `이미지_웹툰/` — 기준 그림 + 1편 장면 3장 완료.
- **1편 완성:** `영상_01편/1편_완성_웹툰_무음.mp4` (36초, 소리 없음, mp4는 git 제외)
- **2편:** `영상_02편/` 틀·카드 장면 완료(47초). 그림 A~D 4장 대기 → `assets/sceneA~D.png`에 넣고 렌더.

## ElevenLabs (이미지)
- 무료 플랜: 월 10,000 크레딧(다음 충전 2026-12-30 07:29 KST), **하루 이미지 약 3장 한도**. **12/5 확인: 9,829 사용, 171 남음 → 12/30 충전 전까지 이미지 생성 불가**(장당 약 420 필요). 12/1 이후 이 세션 밖에서 약 5,150이 쓰인 것으로 보임.
- 웹툰 흐름(flow): `LYVbDpd8FV4MUxEYDEu8`, 기준 그림 노드 `NU3Ipg6QZO7g8QfyoyT0`
- 2편 대기 노드(9:16, gpt-image-2, 장당 약 420): A `Gd1kZabip72HxsFPuUDs`, B `F47Uab8Qex9YrSZri7uS`, C `PiJl5zDTRkoN2hLosomC`, D `JEOPi0WKwZJ94DfNzV4p` → `creative_run_flow_nodes`로 실행만 하면 됨.
- Canva: 이미지 크레딧 소진.

## 남은 일
1. 2편 그림 4장 생성(하루 3장씩) → 2편 렌더 — **크레딧 부족으로 12/30 이후 또는 플랜 업그레이드 후**
2. 쇼츠 소리(배경음·효과음·목소리) 여부 결정
3. 12편 컷 3 그림을 웹툰풍으로 다시 만들기
4. 노상 치환 도면 빈칸(STA·협의일·실제 폭), 업무지침서 실제 조직도
5. 로또 통계: dhlottery 도메인 허용되면 1회~최신 집계
