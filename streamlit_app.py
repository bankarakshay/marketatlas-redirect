"""Sends visitors of the old marketatlas.streamlit.app address to marketatlas.fyi."""

import json

import streamlit as st

TARGET = "https://marketatlas.fyi/"

st.set_page_config(page_title="Market Atlas has moved", layout="centered")
st.markdown(f"### Market Atlas has moved to [marketatlas.fyi]({TARGET})")
st.caption("Taking you there now.")

# Streamlit Cloud shows the app in a sandboxed frame that may not move the
# whole tab, but the frame shares the page's origin, so the redirect is added
# to the page itself: a meta refresh, which replaces this page in the history,
# then a plain link click if the tab is still here a moment later.
st.html(
    "<script>(() => {"
    f"const url = {json.dumps(TARGET)};"
    "let page = window;"
    "try { if (window.top.document) page = window.top; } catch (e) {}"
    "const doc = page.document;"
    "const meta = doc.createElement('meta');"
    "meta.httpEquiv = 'refresh';"
    "meta.content = '0;url=' + url;"
    "doc.head.appendChild(meta);"
    "setTimeout(() => {"
    "const link = doc.createElement('a');"
    "link.href = url;"
    "doc.body.appendChild(link);"
    "link.click();"
    "}, 1500);"
    "})();</script>",
    unsafe_allow_javascript=True,
)
