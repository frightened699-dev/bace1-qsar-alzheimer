# QSAR Pipeline

## 전체 흐름
1. 데이터 수집 (ChEMBL)
2. 전처리 (Data Agent)
3. 특징 추출 (Cheminformatics Agent)
4. 모델 학습 (ML Agent)
5. 화학 해석 (Chemistry Analyst)
6. 보고서 작성 (Report Writer)
7. 검토 (QA Reviewer)

## 각 단계 입출력
- 1→2: 원본 CSV
- 2→3: bace1_cleaned.csv
- 3→4: bace1_features.csv
- 4→5: 예측 결과, feature_importance
- 5→6: 화학 해석 메모
- 6→7: 최종 보고서, 세특 문장
