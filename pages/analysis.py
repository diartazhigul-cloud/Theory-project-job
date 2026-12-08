import pandas as pd
import streamlit as st

import calc
import charts
from i18n import lang, t

L = lang()
risk, both = calc.load()
p = risk["p"]
N = len(risk)
K = int((risk["level"] == "high").sum())
p_high = K / N

st.title(t("a_title"))
st.write(t("a_conv"))

# 1. описательная статистика
st.header(t("a_h1"))
d = calc.describe(p)
values = [
    f"{d['n']}", f"{d['mean']:.3f}", f"{d['median']:.3f}", f"{d['std']:.3f}",
    f"{d['min']:.3f}", f"{d['q1']:.3f}", f"{d['q3']:.3f}", f"{d['max']:.3f}",
]
name_col, value_col = t("a_stat_cols")
stat_table = pd.DataFrame({name_col: t("a_stat_names"), value_col: values}).set_index(name_col)
st.table(stat_table)
st.write(t("a_s1", mean=d["mean"], median=d["median"], std=d["std"]))

counts = calc.hist_counts(p)
st.pyplot(charts.hist_p(p, L))
st.write(t("a_hist", first=counts[0], last=counts[-1], mid=counts[2:7].max()))

# 2. доли и биномиальная модель
st.header(t("a_h3"))
st.write(t("a_s3", k=K, n=N, ph=p_high))
rows = []
for key, label in zip(["low", "medium", "high"], t("a_cat_names")):
    k = int((risk["level"] == key).sum())
    lo, hi = calc.share_ci(k, N)
    rows.append([label, k, f"{k / N:.3f}", t("a_range", lo=lo, hi=hi)])
cat_table = pd.DataFrame(rows, columns=[t("a_cat_col")] + t("a_cat_cols")).set_index(t("a_cat_col"))
st.table(cat_table)
lo_h, hi_h = calc.share_ci(K, N)
st.write(t("a_wilson", lo=lo_h, hi=hi_h))

st.write(t("a_binom", ph=p_high))
st.latex(r"P(X=k)=\binom{n}{k}\,p^{k}(1-p)^{n-k}")
n_pick = st.slider(t("a_slider_n"), 2, 30, 10)
k_pick = st.slider(t("a_slider_k"), 0, n_pick, min(5, n_pick))
p_binom, p_hyper = calc.high_at_least(k_pick, n_pick, N, K)
sd_binom = (n_pick * p_high * (1 - p_high)) ** 0.5
st.write(t("a_binom_res", k=k_pick, pb=p_binom, pf=p_hyper, mean=n_pick * p_high, sd=sd_binom))
st.pyplot(charts.binom_bars(n_pick, k_pick, p_high, L))
st.caption(t("a_binom_cap"))

# 3. среднее и доверительный интервал
st.header(t("a_h4"))
m, se, lo, hi = calc.mean_ci(p)
st.write(t("a_s4a", m=m, se=se))
st.latex(r"\bar{x}\pm t_{0.975,\,n-1}\,\frac{s}{\sqrt{n}}")
st.write(t("a_s4b", lo=lo, hi=hi))
st.write(t("a_s4c", n=N))

# 4. условные вероятности
st.header(t("a_h5"))
st.write(t("a_s5"))
st.latex(r"P(G\mid H)=\frac{P(H\mid G)\,P(G)}{P(H)}")
tab = calc.group_table(risk)
top = tab.loc[tab["p_g_given_h"].idxmax()]
p_g = top["n"] / N
st.write(t("a_s5ex", g=top["group"], n=int(top["n"]), N=N, pg=p_g, phg=top["p_h_given_g"],
           ph=p_high, pgh=top["p_g_given_h"]))
st.pyplot(charts.group_bars(tab, p_high, L))
st.caption(t("a_s5cap"))
show = tab.copy()
show.columns = t("a_s5cols")
st.dataframe(show.round(3), hide_index=True)

# 5. проверка гипотез
st.header(t("a_h5b"))
t1, t1p, df1 = calc.test_mean(p)
st.write(t("a_t1", t=t1, df=df1, p=calc.pv(t1p)))
r2 = calc.test_two_means(risk)
st.write(t("a_t2", g="Production", m1=r2["m1"], n1=r2["n1"], m2=r2["m2"], n2=r2["n2"], t=r2["t"], p=calc.pv(r2["p"])))
r3 = calc.test_two_props(risk)
st.write(t("a_t3", g="Production", p1=r3["p1"], x1=r3["x1"], n1=r3["n1"], p2=r3["p2"], x2=r3["x2"],
           n2=r3["n2"], z=r3["z"], p=calc.pv(r3["p"])))

# 6. риск, зарплата и рост
st.header(t("a_h7"))
ls = calc.link_stats(both)
st.write(t("a_s7a", n=ls["n"]))
c1, c2 = st.columns(2)
c1.pyplot(charts.scatter_wage(both, ls["slope"], ls["intercept"], L))
c2.pyplot(charts.scatter_growth(both, ls["gslope"], ls["gintercept"], L))
w, g = ls["wage"], ls["growth"]
corr = pd.DataFrame(
    {c: v for c, v in zip(t("a_corr_cols"), [
        [f"{w['pearson']:.2f}", f"{g['pearson']:.2f}"],
        [calc.pv(w["pearson_p"]), calc.pv(g["pearson_p"])],
    ])},
    index=t("a_corr_rows"),
)
st.table(corr)
st.write(t("a_reg", a=calc.money(ls["intercept"], L), b=calc.money(-ls["slope"], L),
           d=calc.money(-ls["slope"] * 0.1, L)))
st.write(t("a_cmp", hi=calc.money(ls["mean_high"], L), nh=ls["n_high"], lo=calc.money(ls["mean_low"], L),
           nl=ls["n_low"], p=calc.pv(ls["welch_p"])))
st.write(t("a_weight", n=ls["n"], w=ls["weighted_p"], m=ls["mean_p"],
           es=ls["emp_share_high"], ps=ls["prof_share_high"]))
st.write(t("a_bias"))
