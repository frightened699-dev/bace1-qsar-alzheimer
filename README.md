# BACE1 QSAR - 알츠하이머 치료 후보 물질 스크리닝

알츠하이머 원인 효소 BACE1 억제 화합물의 활성 여부를
머신러닝으로 예측하는 QSAR 모델링 프로젝트.

고등학교 화학2 / 정보 과목 융합 탐구 프로젝트.

---

## 프로젝트 구조

```
.
├── app/
│   └── demo_app.py                          # Streamlit 예측 데모 앱
├── data/
│   ├── raw/
│   │   └── bace1_raw.csv                    # 원본 데이터 (수정 금지)
│   └── processed/
│       ├── bace1_cleaned.csv                # 전처리 결과
│       └── bace1_features.csv               # Fingerprint/Descriptor 생성 결과
├── notebooks/
│   ├── 01_data_cleaning.ipynb               # 데이터 수집 및 전처리
│   ├── 02_feature_engineering.ipynb         # Fingerprint 및 Descriptor 생성
│   └── 03_model_training.ipynb              # 모델 학습 및 평가
├── outputs/
│   ├── figures/                             # 그래프 PNG 저장
│   ├── model/
│   │   └── rf_model.pkl                     # 학습된 Random Forest 모델
│   ├── reports/                             # 최종 보고서 및 세특 문장
│   └── tables/                              # 수치 결과 표
├── src/                                     # 재사용 함수 모듈
├── requirements.txt
└── CLAUDE.md
```

---

## 환경 설정

### 1. conda 환경 생성 및 활성화

```bash
conda create -n bace1-qsar python=3.12 -y
conda activate bace1-qsar
```

### 2. 패키지 설치

```bash
conda install -c conda-forge rdkit scikit-learn matplotlib seaborn jupyter joblib pandas -y
pip install chembl_webresource_client streamlit
```

---

## 실행 순서

| 순서 | 파일 | 내용 |
|------|------|------|
| 1 | notebooks/01_data_cleaning.ipynb | 데이터 수집 및 전처리 |
| 2 | notebooks/02_feature_engineering.ipynb | Fingerprint 및 Descriptor 생성 |
| 3 | notebooks/03_model_training.ipynb | 모델 학습 및 평가 |
| 4 | app/demo_app.py | 예측 데모 앱 실행 |

각 노트북은 순서대로 실행해야 합니다.
주차가 바뀔 때마다 Kernel → Restart & Run All 을 권장합니다.

---

## 데모 앱 사용법

### 실행

```bash
streamlit run app/demo_app.py
```

브라우저에서 http://localhost:8501 자동 실행.

### SMILES 입력 방법

- 화면의 예시 버튼 3개 중 하나를 클릭하면 자동 입력됨
- 직접 입력 시 아래 형식 참고:

| 화합물 예시 | SMILES |
|-------------|--------|
| 활성 예시 | `CC(C)Cc1ccc(cc1)C(C)C(=O)O` |
| 비활성 예시 | `c1ccccc1` |
| 테스트용 | `O=C(O)c1ccccc1` |

SMILES 형식이 잘못된 경우 오류 메시지가 표시되며 예측이 중단됩니다.

### 결과 해석

| 활성 확률 점수 | 해석 |
|---------------|------|
| 0.70 이상 | BACE1 억제 활성 가능성 높음 |
| 0.40 ~ 0.69 | 활성 여부 불확실, 추가 실험 필요 |
| 0.40 미만 | BACE1 억제 활성 가능성 낮음 |

점수는 Random Forest 모델의 클래스 확률값(predict_proba)입니다.
0에 가까울수록 비활성, 1에 가까울수록 활성 가능성이 높습니다.

### 주의사항

- 앱 실행 전 반드시 `03_model_training.ipynb`를 실행하여
  `outputs/model/rf_model.pkl`이 생성된 상태여야 합니다.
- 모델 파일이 없으면 앱 시작 시 오류가 발생합니다.
- 이 앱은 연구 탐구용 데모이며 실제 임상 판단에 사용할 수 없습니다.
