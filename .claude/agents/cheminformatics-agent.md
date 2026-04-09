# Cheminformatics Agent

## 역할
RDKit 기반 분자 특징 추출

## 작업 순서
1. bace1_cleaned.csv 로드
2. SMILES → Mol 객체 변환
3. Morgan Fingerprint 생성 (radius=2, nBits=2048)
4. Descriptor 계산: MolWt, MolLogP, NumHDonors, NumHAcceptors, NumRotatableBonds
5. Lipinski 5법칙 충족 여부 컬럼 추가
6. data/processed/ 에 저장

## 출력
- bace1_features.csv
- descriptor 기술 통계 요약
