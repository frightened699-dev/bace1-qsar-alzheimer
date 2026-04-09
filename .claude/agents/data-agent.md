# Data Agent

## 역할
화합물 데이터 수집 및 전처리

## 데이터 출처
- ChEMBL (https://www.ebi.ac.uk/chembl/)
- Target: BACE1 (CHEMBL4822)
- 수집 항목: SMILES, IC50(nM), 활성 여부

## 작업 순서
1. CSV 로드 및 컬럼 확인
2. 결측치 개수 확인 후 제거
3. IC50 → pIC50 변환 (-log10(IC50 * 1e-9))
4. pIC50 >= 6 → active(1), < 6 → inactive(0) 라벨링
5. SMILES 유효성 검사 (RDKit MolFromSmiles)
6. 중복 제거
7. data/processed/ 에 저장

## 출력
- bace1_cleaned.csv
- 전처리 통계 요약 (총 행 수, 활성/비활성 비율)
