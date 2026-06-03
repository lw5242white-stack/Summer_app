import streamlit as st
import random
from datetime import datetime

#------1. Page Config ------
st.set_page_config(page_title="summer Lounge", page_icon="☀️", layout="centered")

#----2. Header -----
st.title("☀️Our summer break Dashbored")
st.write("Since school is out and i can see you anymore, i made this so we can stay connected all summer!")
st.write("----")

st.header("The Summmer Compliment Generator")
st.write("Click the button below to get a complient")

adjective = ["amzing", "stunning", "funny", "the best", "super fun talk to", "caring"]
nouns = ["summer style", "laugh", "vibe", "smile", "energy", "sense of humor"]

if st.button("Summer Compliment"):
    pick_adjective = random.choice(adjective)
    pick_noun = random.choice(nouns)
    st.balloons()
    st.success(f" I love your {pick_adjective} {pick_noun}!")

st.write("----")

st.header("A note for you")
with st.chat_message("user", avatar="❤️"):
    st.write(""""
    Layla, I want to write something so you can remember how much you mean to me
    so here are three 'coupons' you can use whenever:
    """)
    st.write("Coupon one: One late-night facetime call, whenever you want.")
    st.write("Coupon two: I have to set my phone lockscreen as any photo for a week")
    st.write("coupon three: I have to tell you what I thought of you the frist time i saw you")