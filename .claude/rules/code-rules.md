# 코드 작성 기준

## 스타일
- 함수 하나는 하나의 역할만 담당
- 변수명은 영어, 스네이크 케이스
- 한국어 주석 허용 (설명용)

## 데이터 처리
- 원본은 항상 별도 변수로 보존
- df_raw = 원본, df = 작업본
- 결측치 처리 전 항상 수 확인 후 진행

## 모델
- Random Forest 기본값: n_estimators=100, random_state=42
- train/test split: 80/20, random_state=42 고정
- 평가 지표: Accuracy, F1 Score, ROC-AUC, Confusion Matrix

## 시각화
- 그래프 저장: outputs/figures/ 에 PNG로 저장
- 제목, 축 레이블, 범례 필수
- 한국어 폰트: matplotlib rcParams에 AppleGothic 또는 NanumGothic 설정

## 제출 형식
- 코드는 Jupyter Notebook (.ipynb)
- 재사용 함수는 src/ 에 .py로 분리
