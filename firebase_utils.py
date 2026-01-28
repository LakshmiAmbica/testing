import firebase_admin
from firebase_admin import credentials, db
import pandas as pd
import streamlit as st
import os

DATABASE_URL = "https://ai-based-recommendation-55bcb-default-rtdb.asia-southeast1.firebasedatabase.app/"

# 🚀 INITIALIZE FIREBASE IMMEDIATELY (NO CACHE, NO LAZY INIT)
if not firebase_admin._apps:
    key_path = os.path.join(os.getcwd(), "serviceAccountKey.json")

    if not os.path.exists(key_path):
        st.error("❌ serviceAccountKey.json NOT FOUND in project root")
    else:
        try:
            cred = credentials.Certificate(key_path)
            firebase_admin.initialize_app(cred, {
                "databaseURL": DATABASE_URL
            })
            st.success("✅ Firebase initialized")
        except Exception as e:
            st.error(f"❌ Firebase init failed: {e}")

def get_data_from_firebase():
    try:
        if not firebase_admin._apps:
            st.error("❌ Firebase not initialized")
            return pd.DataFrame()

        ref = db.reference("/products")
        data = ref.get()

        if not data:
            return pd.DataFrame()

        if isinstance(data, list):
            data = [x for x in data if x is not None]
            return pd.DataFrame(data)

        if isinstance(data, dict):
            return pd.DataFrame.from_dict(data, orient="index")

        return pd.DataFrame()

    except Exception as e:
        st.error(f"❌ Error fetching data from Firebase: {e}")
        return pd.DataFrame()
