"""Все расчёты проекта. Streamlit здесь не используется, чтобы функции можно было запускать и проверять отдельно."""
from functools import lru_cache
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

FILE = Path(__file__).parent / "data" / "AI_labor_market_150_for_THEORY.xlsx"
HIGH, LOW = 0.7, 0.3  # границы категорий, такие же как в файле


def level(p):
    if p > HIGH:
        return "high"
    if p < LOW:
        return "low"
    return "medium"


@lru_cache(maxsize=1)
def load():
    """Читает два листа из xlsx. Названия профессий и групп оставлены как в источнике."""
    risk = pd.read_excel(FILE, sheet_name="Risk_150")
    risk.columns = ["n", "soc", "occupation", "p", "risk", "group", "has_bls"]
    risk["level"] = risk["p"].map(level)

    both = pd.read_excel(FILE, sheet_name="Both_Datasets")
    both.columns = ["occupation", "p", "risk", "growth", "wage", "emp25", "emp35"]
    both["level"] = both["p"].map(level)
    return risk, both


def money(x, lang="en"):
    """83680 -> '83,680' по-английски и '83 680' по-русски (там запятая означала бы десятичную дробь)."""
    s = f"{x:,.0f}"
    return s.replace(",", "\u00a0") if lang == "ru" else s


def pv(x):
    """p-value в читаемом виде."""
    return "< 0.001" if x < 0.001 else f"= {x:.3f}"


# 1. описательная статистика

def describe(p):
    return {
        "n": len(p),
        "mean": p.mean(),
        "median": p.median(),
        "std": p.std(ddof=1),
        "min": p.min(),
        "q1": p.quantile(0.25),
        "q3": p.quantile(0.75),
        "max": p.max(),
    }


def hist_counts(p):
    return np.histogram(p, bins=np.linspace(0, 1, 11))[0]


# 2. доли и биномиальная модель

def share_ci(k, n, conf=0.95):
    """Доверительный интервал для доли: p ± z * sqrt(p(1-p)/n)."""
    ph = k / n
    z = stats.norm.ppf(0.5 + conf / 2)
    h = z * np.sqrt(ph * (1 - ph) / n)
    return max(0.0, ph - h), min(1.0, ph + h)


def high_at_least(k, n, N, K):
    """P(X >= k) для биномиальной и гипергеометрической моделей. N профессий всего, K высокорисковых."""
    binom = stats.binom.sf(k - 1, n, K / N)
    hyper = stats.hypergeom.sf(k - 1, N, K, n)
    return binom, hyper


# 3. среднее и доверительный интервал

def mean_ci(p):
    n = len(p)
    m = p.mean()
    se = p.std(ddof=1) / np.sqrt(n)
    t = stats.t.ppf(0.975, n - 1)
    return m, se, m - t * se, m + t * se


# 4. условные вероятности

def group_table(risk, min_n=5):
    n_high_total = (risk["level"] == "high").sum()
    g = risk.groupby("group").agg(
        n=("p", "size"),
        n_high=("level", lambda s: (s == "high").sum()),
        mean_p=("p", "mean"),
    )
    g["p_h_given_g"] = g["n_high"] / g["n"]
    g["p_g_given_h"] = g["n_high"] / n_high_total
    g = g[g["n"] >= min_n].sort_values("p_h_given_g", ascending=False)
    return g.reset_index()


# 5. проверка гипотез

def test_mean(p, mu0=0.5):
    """Одновыборочный t-критерий: H0: среднее равно mu0."""
    r = stats.ttest_1samp(p, mu0)
    return r.statistic, r.pvalue, len(p) - 1


def test_two_means(risk, group="Production"):
    """Критерий Уэлча: средняя p в группе и во всех остальных профессиях."""
    a = risk.loc[risk["group"] == group, "p"]
    b = risk.loc[risk["group"] != group, "p"]
    r = stats.ttest_ind(a, b, equal_var=False)
    return {"n1": len(a), "n2": len(b), "m1": a.mean(), "m2": b.mean(), "t": r.statistic, "p": r.pvalue}


def test_two_props(risk, group="Production"):
    """z-критерий для разности двух долей высокорисковых профессий (с объединённой долей)."""
    g = risk["group"] == group
    h = risk["level"] == "high"
    x1, n1 = int((h & g).sum()), int(g.sum())
    x2, n2 = int((h & ~g).sum()), int((~g).sum())
    p1, p2 = x1 / n1, x2 / n2
    pool = (x1 + x2) / (n1 + n2)
    z = (p1 - p2) / np.sqrt(pool * (1 - pool) * (1 / n1 + 1 / n2))
    return {"x1": x1, "n1": n1, "x2": x2, "n2": n2, "p1": p1, "p2": p2,
            "z": z, "p": 2 * stats.norm.sf(abs(z))}


# 6. риск, зарплата и рост

def link_stats(both):
    out = {"n": len(both)}
    for col in ["wage", "growth"]:
        r = stats.pearsonr(both["p"], both[col])
        out[col] = {"pearson": r.statistic, "pearson_p": r.pvalue}
    line = stats.linregress(both["p"], both["wage"])
    out["slope"], out["intercept"] = line.slope, line.intercept
    gline = stats.linregress(both["p"], both["growth"])
    out["gslope"], out["gintercept"] = gline.slope, gline.intercept

    hi = both.loc[both["level"] == "high", "wage"]
    lo = both.loc[both["level"] == "low", "wage"]
    out["n_high"], out["n_low"] = len(hi), len(lo)
    out["mean_high"], out["mean_low"] = hi.mean(), lo.mean()
    out["welch_p"] = stats.ttest_ind(hi, lo, equal_var=False).pvalue

    high = both["level"] == "high"
    out["emp_share_high"] = both.loc[high, "emp25"].sum() / both["emp25"].sum()
    out["prof_share_high"] = high.mean()

    out["mean_p"] = both["p"].mean()
    out["weighted_p"] = (both["p"] * both["emp25"]).sum() / both["emp25"].sum()
    return out
