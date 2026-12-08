import streamlit as st

import calc
from i18n import lang, t

risk, both = calc.load()
p = risk["p"]
N = len(risk)
K = int((risk["level"] == "high").sum())

m, se, lo, hi = calc.mean_ci(p)
t1, t1p, _ = calc.test_mean(p)
z3 = calc.test_two_props(risk)
tab = calc.group_table(risk)
ls = calc.link_stats(both)

st.title(t("c_title"))

st.subheader(t("c_h1"))
st.write(t("c1", m=m, lo=lo, hi=hi, k=K, n=N, share=K / N))
st.write(t("c2", p=calc.pv(t1p)))
best = tab.iloc[0]
zero = "; ".join(tab.loc[tab["p_h_given_g"] == 0, "group"])
st.write(t("c3", g=best["group"], share=best["p_h_given_g"], pz=calc.pv(z3["p"]), zero=zero))
st.write(t("c4", hi=calc.money(ls["mean_high"], lang()), lo=calc.money(ls["mean_low"], lang()), p=calc.pv(ls["welch_p"])))
st.write(t("c5", n=ls["n"], rw=ls["wage"]["pearson"], rg=ls["growth"]["pearson"]))

st.subheader(t("c_h2"))
st.markdown(t("c_lim"))

st.subheader(t("c_h3"))
st.markdown(t("c_src"))
st.caption(t("author"))
