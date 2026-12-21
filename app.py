import json, os
from http.server import BaseHTTPRequestHandler, HTTPServer
DATA='/data/board.json'; TOKEN=os.environ.get('ADMIN_TOKEN','')
DEFAULT={"updated":"2026-12-22","sections":[
 {"title":"진행 중","rows":[
  ["HomeOfMusic 크리스마스 송 콘테스트","2026-12-24 13:59","뮤즈","승인 대기 · 곡·뮤직비디오 심사 중"],
  ["도보고 드라마 어워즈 2027 · 그림자 시장","2026-12-30","뮤즈","기획 중"],
  ["SCENE 숏드라마 · 파도 우체부 본편 5화","2026-12-31","피클·뮤즈","제작 준비"],
  ["스토리리그 S0 · 파도 우체부 예고편","2027-01-30","피클·뮤즈","제작 준비"],
  ["NEXMUSE AI 뮤직비디오 · Snow Party","2027-01-31","뮤즈","검토 대기 · v3 확인 중"]]},
 {"title":"채용 · 강사 지원","rows":[
  ["관악50플러스센터 AI혁신학교 강사","1차 발표 2026-12-23","피클","결과 대기"],
  ["종로노인종합복지관 정보화교육 강사","2026-12-29","피클","서명·제출 대기"],
  ["공공기관 채용 소식 매일 확인","매일 08:47경","뮤즈","운영 중"]]},
 {"title":"결과 대기 · 종료","rows":[
  ["제주어 AI 음악 경진대회 (2곡)","2026-12-31","피클","결과 대기"],
  ["경상북도 AI 캐롤송 공모전","2026-12-21","뮤즈","미수상 · 곡은 HomeOfMusic으로"]]}]}
def load():
    try: return json.load(open(DATA))
    except Exception: return DEFAULT
class H(BaseHTTPRequestHandler):
    def send_json(self,obj,code=200):
        b=json.dumps(obj,ensure_ascii=False).encode()
        self.send_response(code); self.send_header('Content-Type','application/json; charset=utf-8')
        self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path=='/api/board': self.send_json(load())
        elif self.path=='/healthz': self.send_json({"ok":True})
        else: self.send_json({"error":"not found"},404)
    def do_PUT(self):
        if self.path!='/api/board': return self.send_json({"error":"not found"},404)
        if not TOKEN or self.headers.get('X-Admin-Token')!=TOKEN: return self.send_json({"error":"unauthorized"},401)
        n=int(self.headers.get('Content-Length',0)); data=json.loads(self.rfile.read(n))
        os.makedirs('/data',exist_ok=True); json.dump(data,open(DATA,'w'),ensure_ascii=False,indent=2)
        self.send_json({"ok":True})
    def log_message(self,*a): pass
HTTPServer(('0.0.0.0',8000),H).serve_forever()
