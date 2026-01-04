import streamlit as st

st.set_page_config(page_title="Are You Hackable?", page_icon="🚨")

st.title("🚨 Are You Hackable? – Personal Digital Risk Checker 🚨")
st.write("Answer a few simple questions and find out your digital life risk level!")

# Initialize score and advice
score = 0
advice = []

# Questions, points, tips
questions = [
    ("Do you reuse passwords across accounts?", 3, "Stop reusing passwords! Use a password manager."),
    ("Do you often connect to public Wi-Fi?", 2, "Avoid public Wi-Fi or use a VPN."),
    ("Do you have two-factor authentication enabled?", 3, "Enable 2FA on all important accounts."),
    ("Are your social media profiles public?", 2, "Consider adjusting your privacy settings."),
    ("Do apps have excessive permissions?", 1, "Check app permissions regularly."),
    ("Has your email appeared in a data breach?", 3, "Change passwords and monitor your accounts.")
]

# Ask questions
for q, points, tip in questions:
    answer = st.radio(q, ["Yes", "No"], index=1, key=q)
    if answer == "Yes":
        score += points
        advice.append(tip)

# Submit button
if st.button("Check My Risk Level"):
    # Risk assessment
    if score <= 3:
        risk = "LOW"
        color = "green"
    elif score <= 7:
        risk = "MEDIUM"
        color = "orange"
    else:
        risk = "HIGH"
        color = "red"

    st.markdown(f"### 🔒 Your digital life risk level: <span style='color:{color}'>{risk}</span>", unsafe_allow_html=True)

    if advice:
        st.markdown("### 💡 Tips to reduce your risk:")
        for tip in advice:
            st.markdown(f"- {tip}")