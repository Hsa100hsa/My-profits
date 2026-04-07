import streamlit as st
import pandas as pd
from datetime import datetime

# إعدادات الصفحة (واجهة حديثة)
st.set_page_config(page_title="نظام المهندس المحترف", layout="wide")
st.markdown("<style>body {text-align: right; direction: rtl;}</style>", unsafe_allow_html=True)

st.title("🛠️ نظام إدارة أرباح المهندس")

# القائمة الجانبية لإعدادات الصرف
st.sidebar.header("⚙️ الإعدادات")
rate = st.sidebar.number_input("سعر صرف الريال السعودي (مقابل اليمني)", value=410)

# تقسيم الصفحات
tab1, tab2, tab3, tab4 = st.tabs(["🔧 الصيانة", "📱 المبيعات", "💸 المصروفات", "📓 الديون"])

# --- 1. صفحة الصيانة ---
with tab1:
    st.subheader("تسجيل عملية صيانة")
    col1, col2 = st.columns(2)
    with col1:
        m_type = st.text_input("نوع العطل")
        m_part = st.number_input("سعر القطعة (سعودي)", min_value=0.0)
    with col2:
        m_fix = st.number_input("سعر التصليح الكامل (يمني)", min_value=0)
        m_status = st.selectbox("الحالة", ["كاش", "دين"])
    
    # الحسابات التلقائية
    cost_yemeni = m_part * rate
    m_profit = m_fix - cost_yemeni
    rent = m_profit * 0.15
    
    st.info(f"صافي الربح: {m_profit:,.0f} يمني | الإيجار (15%): {rent:,.0f} يمني")
    if st.button("حفظ عملية الصيانة"):
        st.success("تم الحفظ (سيتم الربط بقاعدة البيانات)")

# --- 2. صفحة المبيعات ---
with tab2:
    st.subheader("تسجيل مبيعات")
    s_name = st.text_input("اسم المنتج/الجوال")
    s_buy = st.number_input("سعر الشراء (سعودي)", key="s1")
    s_sell = st.number_input("سعر البيع (يمني)", key="s2")
    s_type = st.radio("نوع الدفع", ["كاش", "دين"], horizontal=True)
    
    s_profit = s_sell - (s_buy * rate)
    st.warning(f"الربح من البيع: {s_profit:,.0f} يمني (بدون خصم إيجار)")

# --- 3. صفحة المصروفات ---
with tab3:
    st.subheader("المصروفات")
    e_name = st.text_input("اسم المصروف (أكل، فواتير، إلخ)")
    e_price = st.number_input("المبلغ (يمني)")
    if st.button("إضافة مصروف"):
        st.error(f"تم تسجيل مصروف بقيمة {e_price}")

# --- 4. صفحة الديون ---
with tab4:
    st.subheader("سجل الديون")
    # هنا تظهر الجداول المحفوظة
    st.write("لا توجد ديون مسجلة حالياً.")
