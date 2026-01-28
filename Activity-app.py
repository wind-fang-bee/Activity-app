import streamlit as st

# --- 页面设置 ---
st.set_page_config(page_title="Ch5-6-1: 活度与活度系数定义", layout="centered")

# --- 侧边栏：老师模式 ---
st.sidebar.title("🔧 调试设置")
unlock_all = st.sidebar.checkbox("我是老师 (一键解锁所有关卡)", value=False)

# --- 初始化状态 ---
if 'level_act' not in st.session_state:
    st.session_state.level_act = 1 
if 'q_status_act' not in st.session_state:
    st.session_state.q_status_act = {} 

# --- 核心函数 ---
def create_question(q_id, q_text, options, correct_idx, recall_title, recall_content):
    st.markdown(f"#### Q{q_id}: {q_text}")
    key = f"q_{q_id}_act"
    user_choice = st.radio("请选择：", options, key=key, index=None)
    submit = st.button(f"提交 Q{q_id}", key=f"btn_{q_id}_act")
    
    is_correct = False
    if submit and user_choice:
        if options.index(user_choice) == correct_idx:
            st.success("✅ 正确！")
            st.session_state.q_status_act[q_id] = True
            is_correct = True
        else:
            st.error("❌ 错误")
            st.session_state.q_status_act[q_id] = False
            with st.expander(f"💡 {recall_title} (点我补课)", expanded=True):
                st.info(recall_content)
    elif st.session_state.q_status_act.get(q_id, False):
        st.success("✅ 已通过")
        is_correct = True
    st.markdown("---")
    return is_correct

# --- 标题区 ---
st.title("📏 第五章 第6节(1)：活度和活度系数的定义")
st.write("逸度是“有效压力”，那活度就是“有效浓度”。它们之间差了一个标准态。")
st.info("🎯 **任务**：深入理解 $\\gamma$ 的定义及其代表的物理意义（正偏差 vs 负偏差）。")

# ==========================================
# 关卡 1：定义与物理图像 (Definition) - 4题
# ==========================================
st.header("第一关：系数的秘密 🕵️")
st.caption("这一关有4道题，专门破解 $\\gamma$ 的物理密码。")

# Q1: 活度的定义
q1_ok = create_question(
    q_id=1,
    q_text="活度 $a_i$ 是一个无量纲的量，其严格定义是：",
    options=[
        "xi * γi",
        "f_hat_i / P",
        "f_hat_i / f_i^\\circ (混合物中逸度 / 标准态逸度)",
        "γi / xi"
    ],
    correct_idx=2,
    recall_title="相对逸度",
    recall_content="**a 就是相对值**\n\n"
                   "定义：$a_i \\equiv \\frac{\\hat{f}_i}{f_i^\\circ}$\n"
                   "它衡量的是当前状态相对于标准态的“逃逸能力”。\n"
                   "如果选纯液体为标准态，对于理想溶液，$a_i = x_i$。"
)

# Q2: 活度系数的定义
q2_ok = create_question(
    q_id=2,
    q_text="活度系数 $\\gamma_i$ 描述了真实溶液偏离理想溶液的程度。其定义式为：",
    options=[
        "γi = ai / xi",
        "γi = xi / ai",
        "γi = ai * xi",
        "γi = f_hat_i / P"
    ],
    correct_idx=0,
    recall_title="修正系数",
    recall_content="**真实 = 理想 × 系数**\n\n"
                   "理想情况下：$a_i^{id} = x_i$\n"
                   "真实情况下：$a_i = \\gamma_i x_i$\n"
                   "所以 $\\gamma_i = a_i / x_i = \\hat{f}_i / (x_i f_i^\\circ)$。\n"
                   "它是连接宏观浓度 $x$ 和热力学有效浓度 $a$ 的桥梁。"
)

# Q3: 正偏差 (γ > 1)
q3_ok = create_question(
    q_id=3,
    q_text="如果 $\\gamma_i > 1$（即 $\\hat{f}_i > x_i f_i^\\circ$），被称为“对拉乌尔定律产生正偏差”。这通常意味着分子 i 与溶剂分子之间：",
    options=[
        "相互吸引力很强 (Like)",
        "相互排斥/不喜欢 (Dislike)",
        "没有作用力",
        "发生了化学反应"
    ],
    correct_idx=1,
    recall_title="这地方待不下去！",
    recall_content="**想逃跑**\n\n"
                   "$\\gamma > 1$ 意味着真实的逸度（逃逸趋势）比理想情况更大。\n"
                   "说明组分 i **不喜欢**周围的环境（溶剂），想迫切地逃到气相去。\n"
                   "宏观表现为：同组分下，蒸气压比理想解更高（如乙醇-水体系）。"
)

# Q4: 负偏差 (γ < 1)
q4_ok = create_question(
    q_id=4,
    q_text="相反，如果 $\\gamma_i < 1$（负偏差），意味着分子 i 的逃逸趋势比理想情况低。这说明：",
    options=[
        "分子间有特殊的强吸引力（如形成氢键）",
        "分子间排斥",
        "温度太高",
        "压力太低"
    ],
    correct_idx=0,
    recall_title="乐不思蜀",
    recall_content="**不想走**\n\n"
                   "$\\gamma < 1$ 意味着被周围分子“拉住”了。\n"
                   "例如丙酮和氯仿，它们之间形成氢键，互相吸引，谁都不想离开液相。\n"
                   "宏观表现为：蒸气压比理想解低。"
    )

# --- 判定 1 ---
if (q1_ok and q2_ok and q3_ok and q4_ok) or unlock_all:
    if st.session_state.level_act < 2:
        st.session_state.level_act = 2
    st.success("🎉 第一关通关！你已经掌握了分子的“爱恨情仇”如何影响 $\\gamma$。")
else:
    st.warning("🔒 下一关已锁定。")

# ==========================================
# 关卡 2：能量的联系 (Energetics)
# ==========================================
if st.session_state.level_act >= 2 or unlock_all:
    st.header("第二关：不仅是系数，更是能量 ⚡")
    st.caption("$\\gamma$ 其实是超额吉布斯能 ($G^E$) 的化身。")

    # Q5: 偏摩尔超额吉布斯能
    q5_ok = create_question(
        q_id=5,
        q_text="活度系数 $\\ln \\gamma_i$ 与超额性质的关系是：",
        options=[
            "RT ln γi = bar_G_i^E (偏摩尔超额吉布斯能)",
            "RT ln γi = bar_H_i^E",
            "ln γi = G^E",
            "γi = G^E / RT"
        ],
        correct_idx=0,
        recall_title="核心方程",
        recall_content="**这就是为什么要算 γ**\n\n"
                   "公式：$\\bar{G}_i^E = RT \\ln \\gamma_i$\n"
                   "这意味着：如果我们能建立一个 $G^E$ 的数学模型（如 Wilson, NRTL 方程），我们通过求偏导就能算出 $\\gamma_i$，进而算出相平衡。"
    )

    # Q6: 总超额能
    q6_ok = create_question(
        q_id=6,
        q_text="根据上一题，整个混合物的无量纲超额吉布斯能 $G^E/RT$ 等于？",
        options=[
            "Σ xi * ln γi",
            "Σ xi * γi",
            "Π (γi ^ xi)",
            "Σ ln γi"
        ],
        correct_idx=0,
        recall_title="求和关系",
        recall_content="**加权平均**\n\n"
                   "既然 $\\bar{G}_i^E/RT = \\ln \\gamma_i$，\n"
                   "根据集合公式：$M = \\sum x_i \\bar{M}_i$\n"
                   "所以 $G^E/RT = \\sum x_i \\ln \\gamma_i$。"
    )

    if (q5_ok and q6_ok) or unlock_all:
        if st.session_state.level_act < 3:
            st.session_state.level_act = 3
        st.success("🎉 第二关通关！你发现了活度系数方程（如Wilson）的理论基础。")
    else:
        st.warning("🔒 最终关已锁定。")

# ==========================================
# 关卡 3：环境的影响 (T & P Dependence)
# ==========================================
if st.session_state.level_act >= 3 or unlock_all:
    st.header("第三关：随环境而变 🌡️")
    st.caption("活度系数不是常数，它随温度和压力变化。")

    # Q7: 温度的影响
    q7_ok = create_question(
        q_id=7,
        q_text="$\\frac{\\partial \\ln \\gamma_i}{\\partial T} = -\\frac{\\bar{H}_i^E}{RT^2}$。这说明活度系数随温度的变化取决于？",
        options=[
            "偏摩尔超额焓 (混合热效应)",
            "偏摩尔超额体积",
            "纯组分的沸点",
            "临界温度"
        ],
        correct_idx=0,
        recall_title="混合热很关键",
        recall_content="**吸热还是放热？**\n\n"
                   "$\\bar{H}_i^E$ 其实就是**偏摩尔混合热**。\n"
                   "如果混合过程热效应显著（比如硫酸+水），温度对活度系数的影响就非常大。\n"
                   "这也是为什么很多时候 $\\gamma$ 是温度的函数。"
    )

    # Q8: 压力的影响
    q8_ok = create_question(
        q_id=8,
        q_text="对于液体溶液，通常我们忽略压力对 $\\gamma_i$ 的影响，这是因为：",
        options=[
            "液体的偏摩尔超额体积 bar_V_i^E 通常很小",
            "液体没有压力",
            "压力是个状态函数",
            "公式里没有 P 项"
        ],
        correct_idx=0,
        recall_title="不可压缩假设",
        recall_content="**压力影响通常可忽略**\n\n"
                   "$\\frac{\\partial \\ln \\gamma_i}{\\partial P} = \\frac{\\bar{V}_i^E}{RT}$\n"
                   "对于液体，体积变化（超额体积）通常非常小，除非压力变化几百个大气压，否则我们认为 $\\gamma_i$ 仅是 $T$ 和 $x$ 的函数。"
    )

    if (q7_ok and q8_ok) or unlock_all:
        st.success("🏆 全通关！\n\n"
                   "总结：\n"
                   "1. **定义**：$\\gamma$ 是修正理想模型的系数。\n"
                   "2. **物理意义**：$\\gamma > 1$ (排斥/易挥发)，$\\gamma < 1$ (吸引/难挥发)。\n"
                   "3. **能量本质**：$\\ln \\gamma$ 对应偏摩尔超额吉布斯能，这连接了所有的活度系数模型。")
