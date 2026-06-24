import streamlit as st
import random
import string

st.title("🔐 Abuzar का मज़बूत पासवर्ड जनरेटर")
st.write("अपने सोशल मीडिया या ईमेल के लिए एक सुरक्षित पासवर्ड बनाएं!")

st.write("---")

# 1. यूज़र से इनपुट लेना कि पासवर्ड कितना लंबा होना चाहिए
password_length = st.slider("पासवर्ड की लंबाई (Length) चुनें:", min_value=6, max_value=25, value=12)

# 2. बटन दबाने पर पासवर्ड जनरेट होना
if st.button("🎲 नया पासवर्ड बनाएं"):
    
    # अक्षरों, नंबरों और स्पेशल कैरेक्टर्स का कॉम्बिनेशन तैयार करना
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # रैंडम तरीके से पासवर्ड चुनना
    generated_password = "".join(random.choice(characters) for i in range(password_length))
    
    # स्क्रीन पर पासवर्ड दिखाना
    st.success("🔒 आपका सुरक्षित पासवर्ड तैयार है:")
    st.code(generated_password) # st.code से यूज़र इसे आसानी से कॉपी कर सकता है
    st.balloons()
