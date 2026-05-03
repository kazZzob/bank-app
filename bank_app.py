import streamlit as st
import pandas as pd
from datetime import datetime

# Sahifa sozlamalari
st.set_page_config(page_title="Bank Management System", layout="wide")

# Ma'lumotlarni vaqtinchalik saqlash uchun (Session State)
if 'accounts' not in st.session_state:
    st.session_state.accounts = {}
if 'transactions' not in st.session_state:
    st.session_state.transactions = []

# Sarlavha
st.title("🏦 Bank Hisob Raqami Boshqaruv Tizimi")
st.markdown("---")

# Yon panel (Sidebar) - Menyu
menu = ["Hisob Ochish", "Pul O'tkazmalari", "Hisob Holati", "Tranzaksiyalar Tarixi"]
choice = st.sidebar.selectbox("Amalni tanlang", menu)

# 1. HISOB OCHISH
if choice == "Hisob Ochish":
    st.header("👤 Yangi Mijoz Ro'yxatdan O'tkazish")
    with st.form("open_account"):
        name = st.text_input("Mijozning to'liq ismi")
        acc_number = st.text_input("Hisob raqami (ID)")
        initial_balance = st.number_input("Boshlang'ich balans", min_value=0.0, step=1000.0)
        submit = st.form_submit_button("Hisobni yaratish")
        
        if submit:
            if acc_number in st.session_state.accounts:
                st.error("Bu hisob raqami allaqachon mavjud!")
            elif name and acc_number:
                st.session_state.accounts[acc_number] = {"name": name, "balance": initial_balance}
                st.success(f"{name} uchun hisob muvaffaqiyatli ochildi!")
            else:
                st.warning("Iltimos, barcha maydonlarni to'ldiring.")

# 2. PUL O'TKAZMALARI
elif choice == "Pul O'tkazmalari":
    st.header("💸 Pul Kiritish va Yechish")
    acc_number = st.selectbox("Hisob raqamini tanlang", list(st.session_state.accounts.keys()))
    
    if acc_number:
        current_acc = st.session_state.accounts[acc_number]
        st.info(f"Mijoz: {current_acc['name']} | Joriy balans: {current_acc['balance']:,} so'm")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Kirish (Deposit)")
            dep_amount = st.number_input("Summa", min_value=0.0, key="dep")
            if st.button("Pul kiritish"):
                st.session_state.accounts[acc_number]['balance'] += dep_amount
                st.session_state.transactions.append({
                    "Vaqt": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "Hisob": acc_number,
                    "Tur": "Deposit",
                    "Summa": dep_amount,
                    "Balans": st.session_state.accounts[acc_number]['balance']
                })
                st.rerun()

        with col2:
            st.subheader("Chiqish (Withdraw)")
            with_amount = st.number_input("Summa", min_value=0.0, key="with")
            if st.button("Pul yechish"):
                if with_amount <= current_acc['balance']:
                    st.session_state.accounts[acc_number]['balance'] -= with_amount
                    st.session_state.transactions.append({
                        "Vaqt": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "Hisob": acc_number,
                        "Tur": "Withdrawal",
                        "Summa": -with_amount,
                        "Balans": st.session_state.accounts[acc_number]['balance']
                    })
                    st.rerun()
                else:
                    st.error("Mablag' yetarli emas!")

# 3. HISOB HOLATI
elif choice == "Hisob Holati":
    st.header("📊 Barcha Hisoblar Ro'yxati")
    if st.session_state.accounts:
        df_acc = pd.DataFrame.from_dict(st.session_state.accounts, orient='index')
        st.table(df_acc)
    else:
        st.write("Hozircha hisoblar mavjud emas.")

# 4. TRANZAKSIYALAR TARIXI
elif choice == "Tranzaksiyalar Tarixi":
    st.header("📜 Amallar Tarixi")
    if st.session_state.transactions:
        df_trans = pd.DataFrame(st.session_state.transactions)
        st.dataframe(df_trans.sort_values(by="Vaqt", ascending=False), use_container_width=True)
    else:
        st.write("Tranzaksiyalar mavjud emas.")
