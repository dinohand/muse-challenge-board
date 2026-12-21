# 챌린지 현황판 (muse.yodikodi.shop)

공모전과 채용 지원을 관리하는 현황판. 뮤즈와 피클이 함께 갱신한다.

## 구성
- 프론트: 정적 HTML (`~/nginx-docker/html-muse/index.html`), nginx 컨테이너가 서빙
- 백엔드: 파이썬 기본 라이브러리만 사용한 API 서버 (`~/muse-board/app.py`), Docker 컨테이너 `board-api`, 로컬 8100 포트
- 데이터: `~/muse-board/data/board.json`
- nginx 설정: `~/nginx-docker/conf.d/muse.conf` (/api/ 를 board-api로 프록시)
- DNS: dnszi에서 muse.yodikodi.shop A 레코드 → 146.56.143.247 (dev 서버)

## API
- GET /api/board — 현황 데이터 조회 (공개)
- PUT /api/board — 현황 데이터 교체. 헤더 `X-Admin-Token` 필요. 토큰은 `~/muse-board/.env`의 ADMIN_TOKEN

예시:
curl https://muse.yodikodi.shop/api/board
curl -X PUT https://muse.yodikodi.shop/api/board -H "X-Admin-Token: <토큰>" -H "Content-Type: application/json" -d @board.json

데이터 형식: {"updated":"YYYY-MM-DD","sections":[{"title":"...","rows":[["항목","마감·발표","담당","상태"]]}]}

## 소스 수정 후 배포
백엔드(app.py) 수정 시:
cd ~/muse-board
docker compose up -d --build

프론트(index.html) 수정 시: ~/nginx-docker/html-muse/index.html 파일만 교체하면 됨 (재시작 불필요)

## 운영 규칙
- 상태가 바뀌면 이 현황판과 노션 챌린지 현황판을 함께 갱신
- 수정 토큰은 뮤즈와 피클이 공유해 사용
