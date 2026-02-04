import streamlit as st
import gspread
import json
from oauth2client.service_account import ServiceAccountCredentials

# --- Googleスプレッドシート設定 ---
scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]

# service_account.json はGCPで作った鍵ファイル
service_account_info = st.secrets["gcp_service_account"]
creds = ServiceAccountCredentials.from_json_keyfile_dict(service_account_info, scope)
client = gspread.authorize(creds)

# スプレッドシートを開く（タイトル名を指定）
sheet = client.open("大高同窓会アンケート").sheet1

# --- Streamlit UI ---
st.title("同窓会 出欠アンケート")

# ① 名前入力
name = st.text_input("お名前を入力してください")
if name:
    # ② 参加／不参加
    status = st.radio("参加されますか？", ["参加", "不参加"])

    if status == "不参加":
        if st.button("送信"):
            sheet.append_row([name, status, "", ""])
            st.success("これでアンケートは終了です。ご協力ありがとうございました。")

    else:
        # ③ 交通手段
        transport = st.selectbox( "当日の交通手段を選択してください", ["車（自分で運転）", "送迎（乗り合い含む）", "公共交通機関", "専用バス", "その他"] )

        other_text = ""
        if transport == "その他":
            other_text = st.text_input("その他の交通手段を入力してください")

        if st.button("送信"):
            sheet.append_row([name, status, transport, other_text])
            st.success("これでアンケートは終了です。ご協力ありがとうございました。")

