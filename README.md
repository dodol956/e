# 주식 분석 대시보드

국내/해외 종목을 따로 보고, 기술적 지표 + ML 예측을 합친 점수로 상승 유력 종목과 20거래일 예상 수익률 범위를 보여줍니다.

## 배포 (1분)
1. GitHub에 새 저장소를 만들고 이 폴더를 `main` 브랜치로 push
2. **Settings → Pages → Source = `GitHub Actions`** 로 한 번만 설정
3. **Actions** 탭에서 `update-and-deploy`가 끝나면(약 2~3분) `https://<아이디>.github.io/<저장소>/` 접속

push할 때마다, 그리고 평일 한국장·미국장 마감 후 자동으로 최신 시세를 받아 다시 분석하고 배포합니다.
첫 push 직후 Pages 설정을 늦게 했다면 Actions에서 **Run workflow** 를 한 번 눌러 주세요.

## 로컬 실행
```
pip install -r requirements.txt
python scripts/analyze.py
python -m http.server -d docs 8000
```

## 점수 방식
- 기술 점수(50%): 20/60/120일선, MACD, RSI, 60일 모멘텀
- ML 점수(50%): 시장별로 종목을 합쳐 학습한 분위수 GradientBoosting이 20거래일 후 수익률의 20/50/80% 분위수를 예측 → 중앙값이 예상 수익률, 20~80% 구간이 예상 범위
- 종합 65점 이상 `매수 유력`, 50~65 `관망`, 50 미만 `주의`
- 종목 추가/삭제: `scripts/universe.py`

> 투자 참고용 통계 모델이며 수익을 보장하지 않습니다. 예상 범위를 벗어날 수 있고, 투자 판단과 책임은 본인에게 있습니다.
