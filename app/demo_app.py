# 실행: streamlit run app/demo_app.py

import streamlit as st
import joblib
import numpy as np
import pandas as pd
from rdkit import Chem
from rdkit.Chem import Descriptors, rdMolDescriptors
from rdkit.Chem import AllChem

# 모델 로드
@st.cache_resource
def load_model():
    return joblib.load("outputs/model/rf_model.pkl")

def smiles_to_fingerprint(smiles):
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return None, None
    fp = AllChem.GetMorganFingerprintAsBitVect(mol, radius=2, nBits=2048)
    return mol, np.array(fp).reshape(1, -1)

def get_lipinski(mol):
    return {
        "MolWt": round(Descriptors.MolWt(mol), 2),
        "LogP": round(Descriptors.MolLogP(mol), 2),
        "HBD": rdMolDescriptors.CalcNumHBD(mol),
        "HBA": rdMolDescriptors.CalcNumHBA(mol),
        "RotBonds": rdMolDescriptors.CalcNumRotatableBonds(mol),
    }

def check_lipinski(props):
    return {
        "MolWt ≤ 500": props["MolWt"] <= 500,
        "LogP ≤ 5": props["LogP"] <= 5,
        "HBD ≤ 5": props["HBD"] <= 5,
        "HBA ≤ 10": props["HBA"] <= 10,
        "RotBonds ≤ 10": props["RotBonds"] <= 10,
    }

# 앱 레이아웃
st.title("BACE1 억제 활성 예측기")
st.caption("알츠하이머 치료 후보 물질 스크리닝 데모")

st.markdown("---")

# SMILES 입력창
smiles_input = st.text_input("SMILES 입력", placeholder="예: CC(C)Cc1ccc(cc1)C(C)C(=O)O")

# 예시 버튼
col1, col2, col3 = st.columns(3)
with col1:
    if st.button("활성 예시"):
        st.session_state["smiles_val"] = "CC(C)Cc1ccc(cc1)C(C)C(=O)O"
with col2:
    if st.button("비활성 예시"):
        st.session_state["smiles_val"] = "c1ccccc1"
with col3:
    if st.button("테스트용"):
        st.session_state["smiles_val"] = "O=C(O)c1ccccc1"

# 버튼 클릭 시 입력창 값 동기화
if "smiles_val" in st.session_state:
    smiles_input = st.session_state["smiles_val"]
    st.text_input("SMILES (선택됨)", value=smiles_input, key="display", disabled=True)

st.markdown("---")

# 예측 버튼
if st.button("예측하기", type="primary"):
    if not smiles_input.strip():
        st.error("SMILES를 입력해주세요.")
    else:
        mol, fp = smiles_to_fingerprint(smiles_input.strip())

        # 1. 분자 유효성 검사
        if mol is None:
            st.error("유효하지 않은 SMILES입니다. 올바른 SMILES 문자열을 입력해주세요.")
            st.stop()

        model = load_model()

        # 2. 예측
        pred = model.predict(fp)[0]
        prob = model.predict_proba(fp)[0][1]

        if pred == 1:
            st.success("예측 결과: 활성 가능성 있음")
        else:
            st.warning("예측 결과: 활성 가능성 낮음")

        # 3. 확률 점수
        st.metric(label="활성 확률 점수", value=f"{prob:.2f}")

        # 4. 확률 시각화
        st.progress(float(prob))

        # 5. Lipinski 5법칙
        props = get_lipinski(mol)
        checks = check_lipinski(props)

        lipinski_df = pd.DataFrame({
            "항목": list(props.keys()),
            "수치": list(props.values()),
            "기준 충족": ["O" if v else "X" for v in checks.values()],
        })
        st.subheader("Lipinski 5법칙 충족 여부")
        st.table(lipinski_df)

        # 6. 해석 문장
        st.subheader("해석")
        if prob >= 0.7:
            st.info("이 화합물은 BACE1 억제 활성을 보일 가능성이 높습니다.")
        elif prob >= 0.4:
            st.info("이 화합물은 활성 여부가 불확실합니다. 추가 실험이 필요합니다.")
        else:
            st.info("이 화합물은 BACE1 억제 활성을 보일 가능성이 낮습니다.")
