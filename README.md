# 문자열 검색 알고리즘 3종의 성능 비교 (Naive · KMP · Rabin-Karp)

2026-2 고급알고리즘 개인프로젝트 · 2026193138 LIU TINGYANG

보고서: [report/2026193138_LIU_TINGYANG_report.pdf](report/2026193138_LIU_TINGYANG_report.pdf)

## 실행 방법
Python 3.10 이상. 추가 패키지는 필요 없다. 저장소 최상위 폴더에서 실행한다.

```bash
python3 -m unittest discover -s tests -v   # 정확성 테스트
python3 benchmark.py                       # 모든 실험 (약 30초~1분)
```

## 구조
- `src/algorithms.py`: Naive, KMP, Rabin-Karp, 참고용 Naive(slice)
- `src/counting.py`: 문자 비교 횟수와 해시 충돌 측정
- `tests/`: 예제 및 무작위 테스트
- `benchmark.py`: 고정 seed 로 입력을 생성하고 측정
- `results/`: 보고서에 사용한 결과. 다시 실행하면 덮어쓰며 시간 값은 환경마다 다르다.

## AI 사용
AI를 사용해 알고리즘을 학습하고 코드와 보고서 초안을 작성했다. 자세한 내역은 보고서 8장에 있다.
