# 머신러닝 기반 BACE1 억제제 활성 예측: QSAR 모델 구축과 화학적 해석

---

## 서론

알츠하이머병(Alzheimer's disease, AD)은 전 세계적으로 5천만 명 이상의 환자를 보유한 퇴행성 신경 질환이다. AD의 핵심 병리 기전 중 하나는 베타-세크레타제 1(BACE1, Beta-site Amyloid precursor protein Cleaving Enzyme 1)의 과활성으로 인한 아밀로이드-베타(Aβ) 펩타이드의 과생성이다. BACE1 억제는 Aβ 생성을 차단하는 유망한 치료 전략으로 주목받고 있으나, 기존 신약 개발은 합성-실험-분석의 반복 사이클로 인해 막대한 비용과 시간이 소요된다.

컴퓨터 보조 신약 개발(CADD, Computer-Aided Drug Design)은 이 문제를 해결하기 위한 접근 방법으로, 화합물의 구조 정보로부터 수치적 특성을 추출하고 머신러닝 알고리즘을 적용하여 활성을 사전 예측한다. 본 연구는 공개 데이터베이스 ChEMBL의 BACE1 활성 데이터를 기반으로 정량적 구조-활성 관계(QSAR, Quantitative Structure-Activity Relationship) 모델을 구축하고, 예측 결과를 화학2 교과 개념과 연결하여 화학적으로 해석하는 것을 목적으로 한다.

---

## 이론적 배경

### QSAR와 분자 기술자
QSAR는 화합물의 구조적 특성(기술자, descriptor)과 생물학적 활성 사이의 정량적 관계를 수식 또는 모델로 표현하는 방법론이다. 분자 기술자에는 분자량(MolWt), 지질 분배 계수(MolLogP), 수소 결합 공여체(NumHDonors), 수소 결합 수용체(NumHAcceptors) 등의 물리화학적 지표와, 원자 연결성을 비트 벡터로 인코딩한 Morgan Fingerprint(원형 지문, 2048차원) 등이 있다.

### Lipinski의 5법칙
Pfizer의 화학자 Christopher Lipinski가 제안한 경험칙으로, 경구 투여 약물의 생체 이용률을 예측하는 기준이다: (1) 분자량 ≤ 500 Da, (2) LogP ≤ 5, (3) 수소 결합 공여체 ≤ 5, (4) 수소 결합 수용체 ≤ 10. 이 기준을 모두 충족하는 화합물은 위장관 흡수와 세포막 투과에 유리하다.

### 수소 결합과 분자 간 상호작용 (화학2 연계)
수소 결합은 전기음성도가 큰 원자(N, O, F)에 결합된 수소가 인접 분자의 전기음성 원자와 형성하는 분자 간 인력이다. 약물-효소 결합에서 수소 결합은 선택성과 결합 친화도를 결정하는 핵심 인력이다. BACE1은 aspartyl protease 계열로, 활성 부위의 Asp32·Asp228 잔기가 억제제와 특이적 수소 결합을 형성한다.

### 랜덤 포레스트 알고리즘
랜덤 포레스트는 다수의 결정 트리를 앙상블하여 과적합을 줄이고 예측 안정성을 높이는 알고리즘이다. 각 트리는 무작위 부트스트랩 샘플과 무작위 특성 부분집합으로 학습되며, 최종 예측은 다수결 투표로 결정된다. Feature Importance 분석을 통해 예측에 기여한 기술자의 상대적 중요도를 정량화할 수 있다.

---

## 연구 방법

### 데이터 수집 및 전처리
- 데이터 출처: ChEMBL 데이터베이스 (BACE1, assay type: binding/functional)
- 활성 기준: IC₅₀ ≤ 1,000 nM → 활성(1), IC₅₀ > 1,000 nM → 비활성(0)
- 결측치 제거, SMILES 유효성 검증 후 최종 데이터셋 구성
- 전처리 도구: Pandas, RDKit

### 특성 추출 (Feature Engineering)
- RDKit를 사용하여 각 화합물의 SMILES로부터 물리화학적 기술자 계산
  - MolWt, MolLogP, NumHDonors, NumHAcceptors, TPSA, NumRotatableBonds 등
- Morgan Fingerprint(반경 2, 2048비트) 생성 → 화합물 구조의 국소 위상 정보 인코딩
- 저장 파일: `data/processed/bace1_features.csv`

### 모델 학습 및 평가
- 데이터 분할: 학습 80% / 테스트 20% (random_state=42)
- 알고리즘: Random Forest Classifier (n_estimators=100, random_state=42)
- 평가 지표: Accuracy, F1 Score (weighted), ROC-AUC, Confusion Matrix
- 저장 파일: `outputs/model/rf_model.pkl`

---

## 결과 및 분석

### 모델 성능

| 평가 지표 | 수치 |
|-----------|------|
| Accuracy | 0.8863 |
| F1 Score (weighted) | 0.8857 |
| ROC-AUC | 0.9344 |

모델은 Accuracy 0.8863으로 약 88.6%의 화합물을 정확하게 분류하였다. ROC-AUC 0.9344는 임의 분류기(0.5)에 비해 현저히 높은 판별력을 나타내며, 활성/비활성 화합물 구분에 모델이 효과적임을 확인하였다. Confusion Matrix(`outputs/figures/confusion_matrix.png`)에서 False Negative(실제 활성을 비활성으로 예측)가 일부 관찰되었는데, 이는 신약 탐색 단계에서의 손실 최소화 필요성을 시사한다.

### 기술자 분포 분석

[그림 1] descriptor_boxplot.png — active vs inactive 기술자 분포 비교

- **MolLogP**: active 화합물의 중앙값이 inactive보다 높아, 활성 화합물이 상대적으로 지질 친화적임을 나타낸다. 이는 BACE1의 소수성 결합 포켓 특성을 반영한다.
- **MolWt**: active 그룹에서 넓은 분포를 보이며 중앙값이 약간 높다. BACE1 활성 부위의 넓은 소수성 포켓을 채우기 위해 일정 이상의 분자 크기가 필요함을 시사한다.
- **NumHDonors**: active 화합물에서 낮은 경향을 보이며, 이는 과도한 HBD가 세포막 투과성을 저해한다는 화학적 원리와 일치한다.
- **NumHAcceptors**: active 화합물에서 상대적으로 많아, BACE1 Asp 잔기와의 수소 결합 형성에 충분한 HBA 보유가 중요함을 보여 준다.

[그림 2] descriptor_heatmap.png — 기술자 간 상관관계

- MolWt와 NumHAcceptors 사이에 양의 상관관계가 관찰된다. 분자가 클수록 수소 결합 수용체를 더 많이 보유하는 경향이 있다.

### Feature Importance 분석

[그림 3] feature_importance.png — 상위 Feature Importance

- Morgan Fingerprint의 특정 비트가 상위 중요도를 차지하며, 이는 특정 부분 구조(아민기, 플루오린 치환 방향족 등)가 BACE1 결합에 결정적임을 시사한다.
- 물리화학적 기술자 중에서는 MolLogP와 MolWt가 상대적으로 높은 중요도를 보였다.

### ROC 곡선

[그림 4] roc_curve.png — ROC-AUC 0.9344

- 곡선이 좌상단에 근접하여 높은 민감도(sensitivity)와 특이도(specificity)를 동시에 달성함을 보여 준다.

---

## 고찰

### 모델의 의의
ROC-AUC 0.9344는 문헌에서 보고되는 BACE1 QSAR 모델의 일반적 범위(0.85~0.95)와 일치한다. 이는 2D 기술자와 Morgan Fingerprint의 조합이 BACE1 활성 예측에 충분한 정보를 제공함을 의미한다.

### 화학적 해석의 중요성
모델이 높은 성능을 보이더라도 화학적 해석 없이는 실제 약물 설계에 적용하기 어렵다. MolLogP·HBD·HBA 분포 분석을 통해 활성 화합물이 지질 친화도와 수소 결합 능력의 균형을 유지함을 확인하였고, 이는 신약 설계 시 Lipinski 5법칙을 준수하면서 표적 단백질과의 상호작용을 최대화하는 방향으로 구조를 최적화해야 함을 시사한다.

### 모델의 한계
- **2D 기술자의 한계**: 입체 장애, 배좌 유연성, 비국소적 전자 효과를 반영하지 못한다.
- **데이터 편향**: ChEMBL 데이터는 특정 화합물 계열에 치우쳐 있어 구조적 다양성이 제한된다.
- **클래스 불균형**: 활성/비활성 화합물의 비율이 균일하지 않아 F1 Score와 ROC-AUC를 Accuracy와 함께 검토해야 한다.
- **외부 검증 부재**: 테스트 세트 내부 검증만 수행하였으며, 독립적인 외부 데이터셋으로의 검증이 필요하다.

---

## 결론

본 연구는 ChEMBL의 BACE1 활성 데이터와 RDKit 기반 분자 기술자를 이용하여 랜덤 포레스트 QSAR 모델을 구축하였다. 모델은 Accuracy 0.8863, F1 Score 0.8857, ROC-AUC 0.9344로 높은 분류 성능을 보였다. 기술자 분포 분석과 Feature Importance 분석을 통해 MolLogP, 수소 결합 수용체 수, 특정 부분 구조가 BACE1 억제 활성에 중요한 역할을 함을 확인하였다. 화학2 교과 개념인 수소 결합, 분자 간 인력, 지질 친화도와의 연계 해석은 QSAR 결과에 화학적 의미를 부여하였다. 향후 3D 구조 기반 기술자 또는 그래프 신경망(GNN) 모델을 도입하면 예측 정확도와 화학적 해석력을 더욱 향상시킬 수 있을 것으로 기대된다.

---

## 참고 자료

1. Gaulton, A. et al. (2012). ChEMBL: a large-scale bioactivity database for drug discovery. *Nucleic Acids Research*, 40(D1), D1100–D1107.
2. Landrum, G. (2006). RDKit: Open-source cheminformatics. *RDKit Documentation*. https://www.rdkit.org
3. Lipinski, C. A. et al. (2001). Experimental and computational approaches to estimate solubility and permeability in drug discovery and development settings. *Advanced Drug Delivery Reviews*, 46(1–3), 3–26.
4. Breiman, L. (2001). Random Forests. *Machine Learning*, 45, 5–32.
5. Vassar, R. (2004). BACE1: the beta-secretase enzyme in Alzheimer's disease. *Journal of Molecular Neuroscience*, 23(1–2), 105–114.
