import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Productivity Analyzer", page_icon="😂")

st.title("😂 Totally Accurate Productivity Analyzer")
st.write("**Warning:** This app is 100% scientific*")
st.caption("*Science not guaranteed")

# User inputs
name = st.text_input("What is your name?", "Legend")
coffee = st.slider("☕ How many cups of coffee today?", 0, 10, 3)
sleep = st.slider("😴 Hours of sleep last night?", 0, 12, 6)

st.divider()

# Generate fake data
days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
productivity = np.random.randint(20, 100, size=5)

df = pd.DataFrame({
    "Day": days,
    "Productivity (%)": productivity
})

st.subheader("📊 Your Weekly Productivity")
st.dataframe(df)

avg_productivity = df["Productivity (%)"].mean()

# Fake calculations
final_score = avg_productivity + coffee * 2 - (8 - sleep) * 3
final_score = np.clip(final_score, 0, 100)

st.divider()
st.subheader("🧠 Final Scientific Result")

st.metric(
    label="Overall Productivity Score",
    value=f"{final_score:.1f}%",
)

# Funny logic
if final_score > 80:
    st.success(f"🔥 {name}, you are a productivity MACHINE!")
elif final_score > 50:
    st.info(f"🙂 {name}, not bad… but coffee could help.")
else:
    st.error(f"💀 {name}, please wake up and drink coffee immediately.")

# Funny chart
st.subheader("📈 Productivity Trend (Totally Real)")
st.line_chart(df.set_index("Day"))

st.divider()
st.write("### 🤡 Random Excuse Generator")

excuses = np.array([
    "Mercury is in retrograde",
    "My coffee betrayed me",
    "Excel crashed again",
    "Too much thinking, not enough doing",
    "Internet was emotionally unstable"
])

if st.button("Generate Excuse"):
    st.warning(f"🚨 Excuse: **{np.random.choice(excuses)}**")
