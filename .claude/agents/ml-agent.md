# ML Agent

## 역할
분류 모델 학습 및 성능 평가

## 작업 순서
1. bace1_features.csv 로드
2. train/test split (80/20, random_state=42)
3. Random Forest 학습 (n_estimators=100, random_state=42)
4. 예측 및 평가
5. Feature Importance 추출
6. 모델 저장: outputs/model/rf_model.pkl
7. 평가 결과 저장: outputs/tables/model_eval.csv

## 평가 지표
- Accuracy
- F1 Score (weighted)
- ROC-AUC
- Confusion Matrix

## 출력
- rf_model.pkl
- model_eval.csv
- feature_importance.png
