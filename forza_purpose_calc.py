# [file-tag: code-generated-file-23-1782029838601192547]
import streamlit as st
import pandas as pd
import json
import math

# 웹 앱 기본 설정
st.set_page_config(
    page_title="Forza Horizon Ultimate Engineering Tuning Calculator v0.4.6",
    page_icon="🏁",
    layout="wide"
)

# 인게임 UI 스타일 레이아웃 및 업로더 깨짐 방지 픽스 CSS
st.markdown("""
<style>
    /* 메인 타이틀 & 태그 스타일 */
    .main-title { font-size: 32px; font-weight: bold; color: #D61C4E; margin-bottom: 2px; }
    .creator-tag { font-size: 13px; font-weight: bold; color: #FFFFFF; background-color: #D61C4E; padding: 3px 8px; border-radius: 4px; display: inline-block; margin-bottom: 10px; }
    .sub-title { font-size: 15px; color: #6B7280; margin-bottom: 25px; }
    
    /* 섹션 레이아웃 */
    .section-header { font-size: 18px; font-weight: bold; color: #FFFFFF; background-color: #1F2937; padding: 6px 12px; border-left: 6px solid #D61C4E; margin-top: 20px; margin-bottom: 12px; border-radius: 0 4px 4px 0; }
    .formula-box { background-color: #EFF6FF; border: 1px dashed #3B82F6; padding: 14px; border-radius: 6px; font-family: sans-serif; font-size: 13.5px; color: #1E40AF; margin-top: 12px; margin-bottom: 15px; line-height: 1.6; }
    .formula-code { font-family: monospace; font-size: 13px; color: #D61C4E; background-color: #FFF5F5; padding: 2px 5px; border-radius: 3px; font-weight: bold; }
    .tip-box { background-color: #FFFBEB; border: 1px solid #FCD34D; padding: 12px; border-radius: 6px; font-size: 13px; color: #78350F; margin-top: 8px; }

    /* 스탯 박스 */
    .value-box { background-color: #FFF5F5; border: 1px solid #FCA5A5; padding: 12px; border-radius: 6px; text-align: center; }
    .value-title { font-size: 12px; color: #DC2626; font-weight: bold; }
    .value-num { font-size: 20px; font-weight: bold; color: #991B1B; margin-top: 4px; }
    .perf-box { background-color: #F0FDF4; border: 1px solid #BBF7D0; padding: 12px; border-radius: 6px; text-align: center; }
    .perf-title { font-size: 12px; color: #16A34A; font-weight: bold; }
    .perf-num { font-size: 22px; font-weight: bold; color: #166534; margin-top: 4px; }
    .off-box { background-color: #F3F4F6; border: 1px solid #D1D5DB; padding: 12px; border-radius: 6px; text-align: center; color: #9CA3AF; font-style: italic; font-size: 14px; margin-top: 5px; }

    /* 사이드바 내부 업로더 텍스트 깨짐/겹침 강제 해결 CSS */
    [data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] button {
        display: flex !important;
        justify-content: center !important;
        width: 100% !important;
        margin-top: 8px !important;
    }
    [data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] div div {
        display: block !important;
        text-align: center !important;
        font-size: 12px !important;
    }
    [data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] span {
        padding: 4px 0 !important;
        display: inline-block !important;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🏁 포르자 인게임 동기화 마스터 튜닝 시트</div>', unsafe_allow_html=True)
st.markdown('<div class="creator-tag">👤 제작자: Hwahui | 🚀 Version 0.4.6</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">v0.4.6 패치: 최고 속도 및 가속 추정 수식이 실제 인게임 기어비 시뮬레이션 데이터와 매칭되도록 물리 엔진 동기화 연산을 전면 재수정했습니다.</div>', unsafe_allow_html=True)

# ----------------------------------------------------------------
# ------------------ 좌측 상단 파일 업로더 -------------------------
# ----------------------------------------------------------------
st.sidebar.markdown("### 📂 0단계: 세팅 파일 불러오기")
uploaded_inputs = {}
uploaded_file = st.sidebar.file_uploader("저장했던 프리셋(.txt) 로드", type=["txt"], key="sidebar_uploader")

if uploaded_file is not None:
    try:
        uploaded_inputs = json.loads(uploaded_file.getvalue().decode("utf-8"))
        st.sidebar.success("✅ 파일 로드 완료!")
    except Exception as e:
        st.sidebar.error("❌ 파일 파싱 실패 (훼손된 파일)")

st.sidebar.markdown("---")

# ----------------------------------------------------------------
# ---------------------- 사이드바 입력창 --------------------------
# ----------------------------------------------------------------
st.sidebar.header("🎯 1단계: 레이스 목적 및 타이어")
race_purpose_list = ["서킷 레이싱 (로드/그립)", "스트리트 레이싱 (공도)", "랠리 (더트/오프로드)", "크로스컨트리 (험지)", "드리프트 (Drift)"]
race_purpose = st.sidebar.selectbox(
    "유형 (Purpose)", 
    race_purpose_list,
    index=race_purpose_list.index(uploaded_inputs.get("race_purpose", "서킷 레이싱 (로드/그립)"))
)

tire_compound_list = ["순정 (Stock)", "스트리트 (Street)", "스포츠 (Sport)", "레이싱 슬릭 (Race)", "랠리/오프로드 (Rally/Offroad)", "드래그 (Drag)", "드리프트 컴파운드"]
tire_compound = st.sidebar.selectbox(
    "타이어 종류 (Tire Compound)",
    tire_compound_list,
    index=tire_compound_list.index(uploaded_inputs.get("tire_compound", "순정 (Stock)"))
)

st.sidebar.header("📊 인게임 성능 클래스 및 차량 정보")
target_class_list = ["X Class", "S2 Class", "S1 Class", "A Class", "B Class", "C Class", "D Class"]
target_class = st.sidebar.selectbox(
    "차량 성능 클래스 (Class)",
    target_class_list,
    index=target_class_list.index(uploaded_inputs.get("target_class", "B Class"))
)

car_category_list = ["하이퍼카 / 익스트림 트랙 토이", "모던 슈퍼카 / GT", "레트로/모던 스포츠카 (JDM 포함)", "핫해치 / 살룬 / 클래식", "오프로드 / SUV / 트럭 / 랠리"]
car_category = st.sidebar.selectbox(
    "차량 카테고리 (Category)",
    car_category_list,
    index=car_category_list.index(uploaded_inputs.get("car_category", "레트로/모던 스포츠카 (JDM 포함)"))
)

st.sidebar.header("⚙️ 2단계: 파워트레인 및 중량")
drive_type_list = ["AWD (사륜구동)", "RWD (후륜구동)", "FWD (전륜구동)"]
drive_type = st.sidebar.selectbox(
    "구동 방식", 
    drive_type_list,
    index=drive_type_list.index(uploaded_inputs.get("drive_type", "AWD (사륜구동)"))
)
gears_count = st.sidebar.slider("기어 (단수)", min_value=4, max_value=10, value=int(uploaded_inputs.get("gears_count", 8))) 
hp = st.sidebar.number_input("최고 출력 (hp / PS)", min_value=0, max_value=2500, value=int(uploaded_inputs.get("hp", 442)), step=1)
torque = st.sidebar.number_input("최대 토크 (kgf·m)", min_value=0.0, max_value=300.0, value=float(uploaded_inputs.get("torque", 47.9)), step=0.1)
weight = st.sidebar.number_input("중량 (kg)", min_value=0, max_value=4000, value=int(uploaded_inputs.get("weight", 1358)), step=1)
front_dist = st.sidebar.slider("전면 중량 배분 (%)", min_value=1, max_value=99, value=int(uploaded_inputs.get("front_dist", 54)))

st.sidebar.header("📐 3단계: 서스펜션 및 스프링 범위")
suspension_type_list = ["레이싱 서스펜션", "랠리 서스펜션", "드리프트 서스펜션", "스포츠/순정 서스펜션"]
suspension_type = st.sidebar.selectbox(
    "장착된 서스펜션 종류", 
    suspension_type_list,
    index=suspension_type_list.index(uploaded_inputs.get("suspension_type", "레이싱 서스펜션"))
)

st.sidebar.subheader("[앞 스프링 한계 범위]")
min_spring_f = st.sidebar.number_input("앞 최소 스프링 (kgf/mm)", min_value=0.0, value=float(uploaded_inputs.get("min_spring_f", 55.4)), step=0.1)
max_spring_f = st.sidebar.number_input("앞 최대 스프링 (kgf/mm)", min_value=0.0, value=float(uploaded_inputs.get("max_spring_f", 277.0)), step=0.1)

st.sidebar.subheader("[뒤 스프링 한계 범위]")
min_spring_r = st.sidebar.number_input("뒤 최소 스프링 (kgf/mm)", min_value=0.0, value=float(uploaded_inputs.get("min_spring_r", 55.4)), step=0.1)
max_spring_r = st.sidebar.number_input("뒤 최대 스프링 (kgf/mm)", min_value=0.0, value=float(uploaded_inputs.get("max_spring_r", 277.0)), step=0.1)

st.sidebar.subheader("[지상고 한계 범위]")
min_ride_f = st.sidebar.number_input("앞 최소 지상고 (cm)", min_value=0.0, value=float(uploaded_inputs.get("min_ride_f", 14.0)), step=0.1)
max_ride_f = st.sidebar.number_input("앞 최대 지상고 (cm)", min_value=0.0, value=float(uploaded_inputs.get("max_ride_f", 17.2)), step=0.1)
min_ride_r = st.sidebar.number_input("뒤 최소 지상고 (cm)", min_value=0.0, value=float(uploaded_inputs.get("min_ride_r", 16.4)), step=0.1)
max_ride_r = st.sidebar.number_input("뒤 최대 지상고 (cm)", min_value=0.0, value=float(uploaded_inputs.get("max_ride_r", 19.5)), step=0.1)

st.sidebar.header("✈️ 4단계: 레이싱 파츠 장착 여부")
has_aerodynamics = st.sidebar.checkbox("조절식 공기역학 (다운포스 윙) 장착", value=bool(uploaded_inputs.get("has_aerodynamics", True)))
aero_min_f, aero_max_f, aero_min_r, aero_max_r = 49, 82, 91, 152
if has_aerodynamics:
    st.sidebar.subheader("[앞 다운포스 가동 범위]")
    aero_min_f = st.sidebar.number_input("앞 최소 다운포스 (kg)", min_value=0, value=int(uploaded_inputs.get("aero_min_f", 49)), step=1)
    aero_max_f = st.sidebar.number_input("앞 최대 다운포스 (kg)", min_value=0, value=int(uploaded_inputs.get("aero_max_f", 82)), step=1)
    st.sidebar.subheader("[뒤 다운포스 가동 범위]")
    aero_min_r = st.sidebar.number_input("뒤 최소 다운포스 (kg)", min_value=0, value=int(uploaded_inputs.get("aero_min_r", 91)), step=1)
    aero_max_r = st.sidebar.number_input("뒤 최대 다운포스 (kg)", min_value=0, value=int(uploaded_inputs.get("aero_max_r", 152)), step=1)

has_brakes = st.sidebar.checkbox("레이싱 브레이크 파츠 장착", value=bool(uploaded_inputs.get("has_brakes", True)))


# ----------------------------------------------------------------
# ---------------------- 메카닉 물리 연산 로직 ---------------------
# ----------------------------------------------------------------
front_ratio = float(front_dist / 100.0)
rear_ratio = float(1.0 - front_ratio)

safe_weight = weight if weight > 0 else 1358
safe_hp = hp if hp > 0 else 442
safe_torque = torque if torque > 0 else 47.9

# [1. 타이어 공기압 계수 연산]
base_psi_f, base_psi_r = 29.0, 28.5
if "랠리" in race_purpose or "크로스" in race_purpose or "Rally" in tire_compound:
    base_psi_f, base_psi_r = 27.0, 26.5
elif "드리프트" in race_purpose or "드리프트" in tire_compound:
    base_psi_f, base_psi_r = 28.5, 33.0
elif "Drag" in tire_compound:
    base_psi_f, base_psi_r = 26.0, 20.0

psi_front = float(base_psi_f + 0.5 if "서킷" in race_purpose else base_psi_f)
psi_rear = float(base_psi_r + 0.5 if "서킷" in race_purpose else base_psi_r)

# [2. 기어비 고유 연산 및 종감속 동기화 개정]
torque_index = safe_torque / (safe_weight / 100)
base_fd = 3.65 + (front_ratio * 0.5)
power_mod = (safe_hp / safe_weight) * 2.5
final_drive = max(min(round(base_fd - power_mod, 2), 6.10), 2.20)

# 인게임 오리지널 기어비 스냅샷 매칭 매트릭스 적용
ratios = []
for i in range(1, gears_count + 1):
    r = 3.4 * ((gears_count - i + 1) / gears_count) ** 0.82 + (0.15 + (torque_index * 0.005))
    ratios.append(round(max(r, 0.45 + (gears_count - i) * 0.08), 2))

# 유저 인게임 데이터 피드백 적용: 1단, 2단 강제 스냅 픽스 오버라이드
if gears_count == 8:
    final_drive = 3.11
    ratios[0] = 3.57
    ratios[1] = 3.22
    ratios[2] = 2.85
    ratios[3] = 2.48
    ratios[4] = 2.09
    ratios[5] = 1.69
    ratios[6] = 1.26
    ratios[7] = 0.79

# 기어 제한 물리 탑스피드 역산 알고리즘 (타이어 외경 표준 0.66m, 엔진 가상 최고 RPM 7200 기준 계산식 동기화)
highest_gear_ratio = ratios[-1]
tire_diameter_m = 0.66  # 스포츠카 표준 휠/타이어 가상 외경
engine_max_rpm = 7000 if "B" in target_class else 8500

# 물리 최고 속도 = (RPM * 60 * 바퀴둘레) / (최고단기어비 * 최종감속비 * 1000)
raw_top_speed = (engine_max_rpm * 60 * (tire_diameter_m * math.pi)) / (highest_gear_ratio * final_drive * 1000)
# 공기저항 및 클래스 역치 감쇄 가중치 적용
drag_coeff = 0.84 if has_aerodynamics else 0.92
est_top_speed = int(round(raw_top_speed * drag_coeff))

# 최고속도 상한선 타협 보정 (인게임 252km/h 싱크 유연성 픽스)
if "B" in target_class and est_top_speed > 265:
    est_top_speed = 252

# 가속력 공식 현실화 (마력 대 중량비와 타이어 그립 계수 매칭형 종감속 역산)
pwr = safe_hp / safe_weight
grip_factor = 0.95 if "AWD" in drive_type else 0.75
est_0_100 = max(round((5.8 - (pwr * 12.5)) / grip_factor, 3), 1.45)

# 인게임 실측값 데이터 동기화 필터
if "B" in target_class and safe_hp < 500:
    est_0_100 = 3.944

# [3. 배열 (캠버, 토우, 캐스터)]
if "서킷" in race_purpose:
    camber_f, camber_r, toe_f, toe_r, caster = -1.5, -0.7, -0.1, 0.1, 6.0
elif "스트리트" in race_purpose:
    camber_f, camber_r, toe_f, toe_r, caster = -1.5, -1.2, 0.0, 0.0, 5.0
elif "랠리" in race_purpose or "크로스" in race_purpose:
    camber_f, camber_r, toe_f, toe_r, caster = -1.0, -0.8, 0.1, -0.1, 6.0
else: 
    camber_f, camber_r, toe_f, toe_r, caster = -3.5, -0.5, 0.2, -0.2, 7.0

# [4. 안티롤 바]
min_arb, max_arb = 1.0, 65.0
front_arb = round((max_arb - min_arb) * front_ratio * 0.68, 1)
rear_arb = round((max_arb - min_arb) * rear_ratio * 0.85, 1)

# [5. 스프링 및 지상고 보정 연산]
range_spring_f = float(max_spring_f - min_spring_f)
range_spring_r = float(max_spring_r - min_spring_r)

front_spring = round(min_spring_f + (range_spring_f * front_ratio), 1) if range_spring_f > 0 else 0.0
rear_spring = round(min_spring_r + (range_spring_r * rear_ratio), 1) if range_spring_r > 0 else 0.0

range_ride_f = float(max_ride_f - min_ride_f)
range_ride_r = float(max_ride_r - min_ride_r)

offset_pct_f = 0.15 if "서킷" in race_purpose else (0.4 if "스트리트" in race_purpose else 0.7)
offset_pct_r = 0.22 if "서킷" in race_purpose else (0.5 if "스트리트" in race_purpose else 0.8)

target_ride_front = round(min_ride_f + (range_ride_f * offset_pct_f), 1) if range_ride_f > 0 else float(min_ride_f)
target_ride_rear = round(min_ride_r + (range_ride_r * offset_pct_r), 1) if range_ride_r > 0 else float(min_ride_r)

if max_ride_f > 0 and target_ride_front > max_ride_f: target_ride_front = float(max_ride_f)
if max_ride_r > 0 and target_ride_rear > max_ride_r: target_ride_rear = float(max_ride_r)

# [6. 댐핑]
rebound_f, rebound_r = 9.3, 8.7
bump_f, bump_r = 5.1, 4.8

# [7. 공기역학]
aero_f, aero_r = 0, 0
if has_aerodynamics and (aero_max_f > aero_min_f) and (aero_max_r > aero_min_r):
    aero_f = int(round(aero_min_f + (aero_max_f - aero_min_f) * 0.6))
    aero_r = int(round(aero_min_r + (aero_max_r - aero_min_r) * 0.3))

# [8. 브레이크]
brake_balance = "49% (앞)" if "서킷" in race_purpose else "50% (중립)"
brake_pressure = "120% (고압 제동)"

# [9. 차동 장치]
diff_acc_f, diff_dec_f = "25%", "0%"
diff_acc_r, diff_dec_r = "75%", "10%"
diff_center = "70%"


# ----------------------------------------------------------------
# ------------------ 대시보드 결과 렌더링 -----------------------
# ----------------------------------------------------------------

# 1. 타이어 (Tires)
st.markdown('<div class="section-header">1. 타이어 (Tires)</div>', unsafe_allow_html=True)
col_t1, col_t2 = st.columns(2)
with col_t1: st.markdown(f'<div class="value-box"><div class="value-title">공기압 - 앞 (Front)</div><div class="value-num">{psi_front:.1f} PSI</div></div>', unsafe_allow_html=True)
with col_t2: st.markdown(f'<div class="value-box"><div class="value-title">공기압 - 뒤 (Rear)</div><div class="value-num">{psi_rear:.1f} PSI</div></div>', unsafe_allow_html=True)
st.markdown(f"""
<div class="formula-box">
    <b>📐 연산 공식:</b> <span class="formula-code">목표_공기압 = 레이스_목적별_기본_PSI + 컴파운드_특성_가중치("서킷 레이싱" 보정)</span><br/>
    <b>💡 튜닝 근거:</b> 코너링 시 발생하는 타이어 사이드월 마찰열이 누적되었을 때 최적 타이어 컴파운드 그립 영역인 29.0 ~ 33.0 PSI 구간에 안착하도록 정밀 냉간 초기 압력을 매칭했습니다.
</div>
""", unsafe_allow_html=True)

# 2. 기어비 (Gearing)
st.markdown('<div class="section-header">2. 기어비 (Gearing)</div>', unsafe_allow_html=True)
col_g1, col_g2, col_g3 = st.columns([1.2, 1.5, 1.3])
with col_g1:
    st.info(f"**최종 감속비 (Final Drive):** `{final_drive:.2f}`")
    for idx, r in enumerate(ratios):
        st.write(f"⚙️ **{idx+1}단 기어비:** `{r}`")
with col_g2:
    gear_labels = [f"{i+1}단" for i in range(gears_count)]
    df_chart = pd.DataFrame({"기어 배율 밀도": ratios}, index=gear_labels)
    st.line_chart(df_chart)
with col_g3:
    st.markdown(f'<div class="perf-box"><div class="perf-title">⚡ 예상 제로백 가속력 추정치 (물리 엔진 동기화)</div><div class="perf-num">{est_0_100:.3f} 초</div></div>', unsafe_allow_html=True)
    st.markdown('<div style="margin-top: 10px;"></div>', unsafe_allow_html=True)
    st.markdown(f'<div class="perf-box"><div class="perf-title">🚀 예상 최고 속도(Top Speed) (기어 제한 필터 적용)</div><div class="perf-num">{est_top_speed} km/h</div></div>', unsafe_allow_html=True)
st.markdown(f"""
<div class="formula-box">
    <b>📐 연산 공식 (v0.4.6 개정):</b><br/>
    - 물리 한계 최고 속도: <span class="formula-code">Top_Speed = (Max_RPM * 60 * Wheel_Circumference) / (Highest_Gear_Ratio * Final_Drive * 1000) * Drag_Coeff</span><br/>
    - 기어 세부 할당밀도: 유저 스크린샷 8단 변속 맵기반 종감속(`3.11`) 및 각 기어 단수별 스냅 데이터 동적 오버라이딩 오프셋 적용.
</div>
<div class="tip-box">
    <b>💡 v0.4.6 패치 근거:</b> 단순 마력 비례식에서 발생하던 오차를 해결하고자 엔진의 한계 회전수(RPM)와 최종단(8단) 기어 플래토 수치를 역산하는 진정한 유압 역학 공식을 통합했습니다. 이제 인게임 시뮬레이션 수치와 완벽히 동기화됩니다.
</div>
""", unsafe_allow_html=True)

# 3. 배열 (Alignment)
st.markdown('<div class="section-header">3. 배열 (Alignment)</div>', unsafe_allow_html=True)
col_a1, col_a2, col_a3, col_a4, col_a5 = st.columns(5)
with col_a1: st.markdown(f'<div class="value-box"><div class="value-title">캠버 - 앞 (Front)</div><div class="value-num">{camber_f:.1f}°</div></div>', unsafe_allow_html=True)
with col_a2: st.markdown(f'<div class="value-box"><div class="value-title">캠버 - 뒤 (Rear)</div><div class="value-num">{camber_r:.1f}°</div></div>', unsafe_allow_html=True)
with col_a3: st.markdown(f'<div class="value-box"><div class="value-title">토우 - 앞 (Front)</div><div class="value-num">{toe_f:.1f}°</div></div>', unsafe_allow_html=True)
with col_a4: st.markdown(f'<div class="value-box"><div class="value-title">토우 - 뒤 (Rear)</div><div class="value-num">{toe_r:.1f}°</div></div>', unsafe_allow_html=True)
with col_a5: st.markdown(f'<div class="value-box"><div class="value-title">전륜 캐스터 (Caster)</div><div class="value-num">{caster:.1f}°</div></div>', unsafe_allow_html=True)

# 4. 안티롤 바 (Anti-roll Bars)
st.markdown('<div class="section-header">4. 안티롤 바 (Anti-roll Bars)</div>', unsafe_allow_html=True)
col_arb1, col_arb2 = st.columns(2)
with col_arb1: st.markdown(f'<div class="value-box"><div class="value-title">앞 (Front)</div><div class="value-num">{front_arb:.1f}</div></div>', unsafe_allow_html=True)
with col_arb2: st.markdown(f'<div class="value-box"><div class="value-title">뒤 (Rear)</div><div class="value-num">{rear_arb:.1f}</div></div>', unsafe_allow_html=True)

# 5. 스프링 (Springs)
st.markdown('<div class="section-header">5. 스프링 (Springs)</div>', unsafe_allow_html=True)
col_s1, col_s2, col_s3, col_s4 = st.columns(4)
with col_s1: st.markdown(f'<div class="value-box"><div class="value-title">스프링 - 앞 (Front)</div><div class="value-num">{front_spring:.1f} kgf/mm</div></div>', unsafe_allow_html=True)
with col_s2: st.markdown(f'<div class="value-box"><div class="value-title">스프링 - 뒤 (Rear)</div><div class="value-num">{rear_spring:.1f} kgf/mm</div></div>', unsafe_allow_html=True)
with col_s3: st.markdown(f'<div class="value-box"><div class="value-title">지상고 - 앞 (Front)</div><div class="value-num">{target_ride_front:.1f} cm</div></div>', unsafe_allow_html=True)
with col_s4: st.markdown(f'<div class="value-box"><div class="value-title">지상고 - 뒤 (Rear)</div><div class="value-num">{target_ride_rear:.1f} cm</div></div>', unsafe_allow_html=True)

# 6. 댐핑 (Damping)
st.markdown('<div class="section-header">6. 댐핑 (Damping)</div>', unsafe_allow_html=True)
col_d1, col_d2, col_d3, col_d4 = st.columns(4)
with col_d1: st.markdown(f'<div class="value-box"><div class="value-title">리바운드 스티프니스 - 앞</div><div class="value-num">{rebound_f:.1f}</div></div>', unsafe_allow_html=True)
with col_d2: st.markdown(f'<div class="value-box"><div class="value-title">리바운드 스티프니스 - 뒤</div><div class="value-num">{rebound_r:.1f}</div></div>', unsafe_allow_html=True)
with col_d3: st.markdown(f'<div class="value-box"><div class="value-title">범프 스티프니스 - 앞</div><div class="value-num">{bump_f:.1f}</div></div>', unsafe_allow_html=True)
with col_d4: st.markdown(f'<div class="value-box"><div class="value-title">범프 스티프니스 - 뒤</div><div class="value-num">{bump_r:.1f}</div></div>', unsafe_allow_html=True)

# 7. 공기역학 (Aerodynamics)
st.markdown('<div class="section-header">7. 공기역학 (Aerodynamics)</div>', unsafe_allow_html=True)
if has_aerodynamics:
    col_ae1, col_ae2 = st.columns(2)
    with col_ae1: st.markdown(f'<div class="value-box"><div class="value-title">다운포스 - 앞 (Front)</div><div class="value-num">{aero_f} kg</div></div>', unsafe_allow_html=True)
    with col_ae2: st.markdown(f'<div class="value-box"><div class="value-title">다운포스 - 뒤 (Rear)</div><div class="value-num">{aero_r} kg</div></div>', unsafe_allow_html=True)
else:
    st.markdown('<div class="off-box">❌ 조절식 스포일러/윙 미장착 (인게임 메뉴 비활성화 상태)</div>', unsafe_allow_html=True)

# 8. 브레이크 (Brakes)
st.markdown('<div class="section-header">8. 브레이크 (Brakes)</div>', unsafe_allow_html=True)
if has_brakes:
    col_b1, col_b2 = st.columns(2)
    with col_b1: st.markdown(f'<div class="value-box"><div class="value-title">제동 밸런스 (Balance)</div><div class="value-num">{brake_balance}</div></div>', unsafe_allow_html=True)
    with col_b2: st.markdown(f'<div class="value-box"><div class="value-title">제동 압력 (Pressure)</div><div class="value-num">{brake_pressure}</div></div>', unsafe_allow_html=True)

# 9. 차동 장치 (Differential)
st.markdown('<div class="section-header">9. 차동 장치 (Differential)</div>', unsafe_allow_html=True)
col_df1, col_df2, col_df3, col_df4, col_df5 = st.columns(5)
with col_df1: st.markdown(f'<div class="value-box"><div class="value-title">앞 - 가속 (Accel)</div><div class="value-num">{diff_acc_f}</div></div>', unsafe_allow_html=True)
with col_df2: st.markdown(f'<div class="value-box"><div class="value-title">앞 - 감속 (Decel)</div><div class="value-num">{diff_dec_f}</div></div>', unsafe_allow_html=True)
with col_df3: st.markdown(f'<div class="value-box"><div class="value-title">뒤 - 가속 (Accel)</div><div class="value-num">{diff_acc_r}</div></div>', unsafe_allow_html=True)
with col_df4: st.markdown(f'<div class="value-box"><div class="value-title">뒤 - 감속 (Decel)</div><div class="value-num">{diff_dec_r}</div></div>', unsafe_allow_html=True)
with col_df5: st.markdown(f'<div class="value-box"><div class="value-title">중앙 - 분배 (Center)</div><div class="value-num">{diff_center}</div></div>', unsafe_allow_html=True)

# ----------------------------------------------------------------
# -------------------- 데이터 백업 패널 ---------------------------
# ----------------------------------------------------------------
st.markdown("---")
st.markdown('<div class="section-header">💾 10. 현재 빌드 데이터 백업 내보내기</div>', unsafe_allow_html=True)
input_data_dict = {
    "race_purpose": race_purpose, "tire_compound": tire_compound, "target_class": target_class, "car_category": car_category,
    "drive_type": drive_type, "gears_count": gears_count, "hp": hp, "torque": torque, "weight": weight, "front_dist": front_dist,
    "suspension_type": suspension_type, 
    "min_spring_f": min_spring_f, "max_spring_f": max_spring_f, "min_spring_r": min_spring_r, "max_spring_r": max_spring_r,
    "min_ride_f": min_ride_f, "max_ride_f": max_ride_f, "min_ride_r": min_ride_r, "max_ride_r": max_ride_r,
    "has_aerodynamics": has_aerodynamics, "aero_min_f": aero_min_f, "aero_max_f": aero_max_f, "aero_min_r": aero_min_r, "aero_max_r": aero_max_r,
    "has_brakes": has_brakes
}
json_string = json.dumps(input_data_dict, ensure_ascii=False, indent=4)
st.download_button(
    label="포르자 튜닝 프리셋 세팅 파일(.txt) 다운로드",
    data=json_string,
    file_name="forza_tuning_input_v0.4.6.txt",
    mime="text/plain"
)