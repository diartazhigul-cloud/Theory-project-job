"""Все тексты сайта. Для каждого ключа пара: (английский, русский)."""

T = {
    # меню и общее
    "nav_intro": ("Introduction", "Введение"),
    "nav_main": ("Analysis", "Основа"),
    "nav_concl": ("Conclusion", "Заключение"),
    "author": (
        "Author: Tajigul Dia & Yeslyamova Aidana, Narxoz University",
        "Автор: Тажигул Диар & Еслямова Айдана, Университет Нархоз",
    ),

    # введение
    "i_title": ("Which jobs could automation replace", "Какие профессии может заменить автоматизация"),
    "i_caption": ("Probability theory project", "Проект по теории вероятностей"),
    "i_p1": (
        "In 2013, Oxford researchers Carl Frey and Michael Osborne estimated how susceptible 702 US "
        "occupations are to automation. For each occupation they gave a number from 0 to 1: the "
        "probability that it could be fully automated within the next decade or two. The work was "
        "published in 2017 in Technological Forecasting and Social Change.",
        "В 2013 году исследователи из Оксфорда Карл Фрей и Майкл Осборн оценили, насколько "
        "702 профессии США поддаются автоматизации. Для каждой профессии они назвали число "
        "от 0 до 1: вероятность того, что её можно полностью автоматизировать в ближайшие "
        "десять-двадцать лет. Работа вышла в 2017 году в журнале Technological Forecasting "
        "and Social Change.",
    ),
    "i_p2": (
        "We took a sample of 150 occupations from this list. For 40 of them there is data from the US "
        "Bureau of Labor Statistics (BLS): projected employment growth from 2025 to 2035 and the "
        "median wage in 2025.",
        "Мы взяли выборку из 150 профессий этого списка. Для 40 из них есть данные Бюро "
        "статистики труда США (BLS): прогноз роста занятости с 2025 по 2035 год и медианная "
        "зарплата за 2025 год. Названия профессий и групп оставлены на английском, как в источнике.",
    ),
    "i_q_h": ("What we want to find out", "Что мы хотим выяснить"),
    "i_q": (
        "- what share of occupations falls into the high-risk zone;\n"
        "- how the probabilities are distributed;\n"
        "- how precisely the mean can be estimated from a sample of 150 occupations;\n"
        "- whether automation risk is related to wages and to growth in demand for the occupation.",
        "- какая часть профессий попадает в зону высокого риска;\n"
        "- как распределены вероятности;\n"
        "- насколько точно по выборке из 150 профессий оценивается среднее;\n"
        "- связан ли риск автоматизации с зарплатой и ростом спроса на профессию.",
    ),
    "i_read_h": ("How to read the probability", "Как читать вероятность"),
    "i_read": (
        "The closer the number is to 1, the easier it is to hand the work to an algorithm or a "
        "machine. It is an estimate of technical feasibility and does not forecast job losses. "
        "More on this in the conclusion.",
        "Чем ближе число к 1, тем легче работу передать алгоритму или машине. Это оценка "
        "технической возможности, прогнозом потери рабочих мест она не является. Подробнее "
        "об этом в заключении.",
    ),
    "i_m1": ("Occupations in the sample", "Профессий в выборке"),
    "i_m2": ("Mean probability", "Средняя вероятность"),
    "i_m3": ("High risk (p > 0.7)", "Высокий риск (p > 0.7)"),
    "i_look_h": ("Look up an occupation", "Посмотреть профессию"),
    "i_select": ("Occupation", "Профессия"),
    "i_look": (
        "Probability of automation {p:.3f}. Group: {group}. This is higher than for {below:.0%} of "
        "the occupations in the sample.",
        "Вероятность автоматизации {p:.3f}. Группа: {group}. Это выше, чем у {below:.0%} "
        "профессий выборки.",
    ),
    "i_look_extra": (
        "Projected employment growth from 2025 to 2035: {growth:.1f}%. Median wage in 2025: {wage} USD.",
        "Прогноз роста занятости с 2025 по 2035 год: {growth:.1f}%. Медианная зарплата в 2025 году: {wage} USD.",
    ),
    "i_expander": ("Full sample", "Вся выборка"),
    "i_cols": (["Occupation", "Group", "Probability"], ["Профессия", "Группа", "Вероятность"]),

    # основа
    "a_title": ("Analysis: data and calculations", "Основа: данные и расчёты"),
    "a_conv": (
        "Convention for the whole page: we read the number p of each occupation as the probability "
        "that the occupation turns out to be automatable. Strictly speaking it is an estimate from the "
        "Frey and Osborne model, but without this reading there is nothing to apply probability "
        "theory to.",
        "Договорённость на всю страницу: число p у каждой профессии мы читаем как вероятность "
        "того, что профессия окажется автоматизируемой. Строго говоря, это оценка модели Фрея и "
        "Осборна, но без такой трактовки теорию вероятностей применить не к чему.",
    ),
    "a_h1": ("1. Descriptive statistics", "1. Описательная статистика"),
    "a_stat_cols": (["Measure", "Value"], ["Показатель", "Значение"]),
    "a_stat_names": (
        ["Observations", "Mean", "Median", "Standard deviation", "Minimum", "First quartile",
         "Third quartile", "Maximum"],
        ["Число наблюдений", "Среднее", "Медиана", "Стандартное отклонение", "Минимум",
         "Первый квартиль", "Третий квартиль", "Максимум"],
    ),
    "a_s1": (
        "The mean is {mean:.2f} and the median is {median:.2f}. The median is larger because many "
        "values pile up near 1. A standard deviation of {std:.2f} is large for a variable on the "
        "interval from 0 to 1: its ceiling is about 0.5.",
        "Среднее {mean:.2f}, медиана {median:.2f}. Медиана больше, потому что много "
        "значений скопилось у единицы. Стандартное отклонение {std:.2f} велико для величины "
        "на отрезке от 0 до 1: потолок у него около 0.5.",
    ),
    "a_hist": (
        "The histogram looks like the letter U. The first bar has {first} occupations, the last has "
        "{last}, and each of the five bars between 0.2 and 0.7 has at most {mid}. The occupations "
        "split into two parts: some are almost certainly automatable, the others almost certainly are not.",
        "Гистограмма похожа на букву U. В первом столбце {first} профессий, в последнем "
        "{last}, а в каждом из пяти столбцов между 0.2 и 0.7 не больше {mid}. "
        "Профессии делятся на две части: одни почти наверняка поддаются автоматизации, другие почти "
        "наверняка нет.",
    ),
    "a_h3": ("2. Proportions and the binomial model", "2. Доли и биномиальная модель"),
    "a_s3": (
        "Call an occupation high-risk (event H) if p > 0.7 and low-risk if p < 0.3. The rest are "
        "medium. If we pick an occupation at random, the probability of H is estimated by the "
        "proportion P(H) = {k}/{n} = {ph:.3f}.",
        "Назовём профессию высокорисковой (событие H), если p > 0.7, и низкорисковой, если "
        "p < 0.3. Остальные средние. Если выбрать профессию наугад, вероятность H оценивается "
        "долей: P(H) = {k}/{n} = {ph:.3f}.",
    ),
    "a_cat_col": ("Category", "Категория"),
    "a_cat_cols": (["Count", "Share", "95% confidence interval"], ["Число", "Доля", "95% доверительный интервал"]),
    "a_cat_names": (
        ["Low (p < 0.3)", "Medium", "High (p > 0.7)"],
        ["Низкий (p < 0.3)", "Средний", "Высокий (p > 0.7)"],
    ),
    "a_range": ("{lo:.3f} to {hi:.3f}", "от {lo:.3f} до {hi:.3f}"),
    "a_wilson": (
        'For high risk the interval is from {lo:.3f} to {hi:.3f}. It is built as p ± z · √(p(1 - p)/n) with z = 1.96. If we repeated the sampling many times, an interval built this way would cover the true proportion in about 95% of cases.',
        'Для высокого риска интервал от {lo:.3f} до {hi:.3f}. Он строится как p ± z · √(p(1 - p)/n), где z = 1.96. Это значит, что при повторных выборках такой интервал накрывает настоящую долю примерно в 95% случаев.',
    ),
    "a_binom": (
        "Now pick n occupations at random. The number of high-risk ones among them, X, follows a "
        "binomial distribution with p = {ph:.3f}.",
        "Теперь возьмём наугад n профессий. Число высокорисковых среди них, X, подчиняется "
        "биномиальному закону с p = {ph:.3f}.",
    ),
    "a_slider_n": ("How many occupations we pick (n)", "Сколько профессий выбираем (n)"),
    "a_slider_k": ("At least k high-risk occupations", "Нужно не меньше k высокорисковых"),
    "a_binom_res": (
        "P(X ≥ {k}) = {pb:.4f} under the binomial model and {pf:.4f} under the exact hypergeometric "
        "model, where sampling is without replacement. The expected number of high-risk occupations "
        "is {mean:.2f}, the standard deviation is {sd:.2f}.",
        "P(X ≥ {k}) = {pb:.4f} по биномиальной модели и {pf:.4f} по точной "
        "гипергеометрической, где выбор идёт без возвращения. Ожидаемое число высокорисковых "
        "профессий {mean:.2f}, стандартное отклонение {sd:.2f}.",
    ),
    "a_binom_cap": ("Bars where X ≥ k are dark.", "Тёмным показаны столбцы, где X ≥ k."),
    "a_h4": ("3. Mean and confidence interval", "3. Среднее и доверительный интервал"),
    "a_s4a": (
        "The sample mean is {m:.3f} and the standard error is {se:.3f}. The 95% confidence interval "
        "is built like this:",
        "Выборочное среднее {m:.3f}, стандартная ошибка {se:.3f}. Доверительный интервал 95% "
        "строится так:",
    ),
    "a_s4b": ("This gives {lo:.3f} to {hi:.3f}.", "Получаем от {lo:.3f} до {hi:.3f}."),
    "a_s4c": (
        'The data are not normal, but n = {n}, so by the central limit theorem the mean is approximately normal and the t-interval is suitable. The original data are U-shaped, yet the sample mean is approximately normal.',
        'Данные не нормальные, зато n = {n}, и по центральной предельной теореме среднее приблизительно нормально, поэтому t-интервал подходит. Исходные данные U-образные, а выборочное среднее приблизительно нормально.',
    ),
    "a_h5": ("4. Conditional probability and Bayes' formula", "4. Условная вероятность и формула Байеса"),
    "a_s5": (
        "Let G denote the event \"the occupation belongs to a given group\". The share of high-risk "
        "occupations within the group is P(H | G). The reverse quantity P(G | H) shows what part of "
        "all high-risk occupations falls into the group. Bayes' formula links the two:",
        "Пусть G обозначает событие «профессия из данной группы». Доля высокорисковых внутри группы "
        "равна P(H | G). Обратная величина P(G | H) показывает, какая часть всех высокорисковых "
        "профессий приходится на группу. Между ними связь по формуле Байеса:",
    ),
    "a_s5ex": (
        "Example: the group {g}. It has {n} of the {N} occupations in the sample, so P(G) = {pg:.3f}. "
        "Within the group P(H | G) = {phg:.3f}. Then P(G | H) = {phg:.3f} · {pg:.3f} / {ph:.3f} = "
        "{pgh:.3f}. So {pgh:.0%} of all high-risk occupations belong to this group, although the "
        "group makes up {pg:.0%} of the sample.",
        "Пример: группа {g}. В выборке в ней {n} профессий из {N}, поэтому P(G) = {pg:.3f}. "
        "Внутри группы P(H | G) = {phg:.3f}. Тогда P(G | H) = {phg:.3f} · {pg:.3f} / {ph:.3f} = "
        "{pgh:.3f}. Выходит, что {pgh:.0%} всех высокорисковых профессий относятся к этой "
        "группе, хотя сама группа занимает {pg:.0%} выборки.",
    ),
    "a_s5cap": (
        "Groups with at least 5 occupations are shown. For smaller groups the share is too unstable.",
        "В график попали группы, где не меньше 5 профессий. Для групп поменьше доля слишком неустойчива.",
    ),
    "a_s5cols": (
        ["Group", "Occupations", "Of them high-risk", "Mean p", "P(H | G)", "P(G | H)"],
        ["Группа", "Профессий", "Из них высокого риска", "Средняя p", "P(H | G)", "P(G | H)"],
    ),
    "a_h5b": ("5. Hypothesis tests", "5. Проверка гипотез"),
    "a_t1": (
        "Test 1. H0: the mean probability is 0.5, H1: it is not. One-sample t-test: t = {t:.2f}, df = {df}, p {p}. "
        "We cannot reject H0 at the 0.05 level.",
        "Критерий 1. H0: средняя вероятность равна 0.5, H1: не равна. Одновыборочный t-критерий: t = {t:.2f}, df = {df}, p {p}. "
        "На уровне 0.05 отвергнуть H0 нельзя.",
    ),
    "a_t2": (
        "Test 2. H0: the mean p in {g} equals the mean p in all other occupations. Welch t-test for two means: "
        "{m1:.3f} ({n1} occupations) against {m2:.3f} ({n2}), t = {t:.2f}, p {p}. We reject H0.",
        "Критерий 2. H0: средняя p в группе {g} равна средней p во всех остальных профессиях. t-критерий Уэлча для двух средних: "
        "{m1:.3f} ({n1} профессий) против {m2:.3f} ({n2}), t = {t:.2f}, p {p}. H0 отвергается.",
    ),
    "a_t3": (
        "Test 3. H0: the share of high-risk occupations in {g} equals the share in all other occupations. "
        "Two-proportion z-test: {p1:.3f} ({x1} of {n1}) against {p2:.3f} ({x2} of {n2}), z = {z:.2f}, p {p}. We reject H0.",
        "Критерий 3. H0: доля высокорисковых профессий в группе {g} равна доле во всех остальных профессиях. "
        "z-критерий для разности двух долей: {p1:.3f} ({x1} из {n1}) против {p2:.3f} ({x2} из {n2}), z = {z:.2f}, p {p}. H0 отвергается.",
    ),
    "a_h7": ("6. Risk, wages and employment growth", "6. Риск, зарплата и рост занятости"),
    "a_s7a": (
        'Only {n} occupations have BLS data. We measure the relationship with the Pearson correlation coefficient and test it with a t-test.',
        'Здесь только {n} профессий, для которых есть данные BLS. Взаимосвязь измеряем коэффициентом корреляции Пирсона и проверяем её t-критерием.',
    ),
    "a_corr_cols": (
        ["Pearson r", "p-value"],
        ["Пирсон r", "p-value"],
    ),
    "a_corr_rows": (
        ["Probability and wage", "Probability and employment growth"],
        ["Вероятность и зарплата", "Вероятность и рост занятости"],
    ),
    "a_reg": (
        "Regression line for wages: {a} - {b} · p. A rise of 0.1 in p goes with a drop in the median "
        "wage of about {d} USD.",
        "Линия регрессии для зарплаты: {a} - {b} · p. Рост p на 0.1 связан со снижением "
        "медианной зарплаты примерно на {d} USD.",
    ),
    "a_cmp": (
        'Another comparison: the mean wage in high-risk occupations is {hi} USD ({nh} of them), in low-risk ones {lo} USD ({nl} of them). The Welch t-test for the difference of two means gives p {p}. There are few high-risk occupations, so the conclusion is cautious.',
        'Ещё одно сравнение: средняя зарплата в высокорисковых профессиях {hi} USD (их {nh}), в низкорисковых {lo} USD (их {nl}). t-критерий Уэлча для разности двух средних дал p {p}. Высокорисковых профессий мало, поэтому вывод осторожный.',
    ),
    "a_weight": (
        "If we weight p by employment in 2025, the mean over these {n} occupations is {w:.2f}, against "
        "{m:.2f} without weights. The reason is that high-risk occupations account for {es:.0%} of "
        "employment, while they are only {ps:.0%} of the occupations in this set.",
        "Если взвесить p по числу занятых в 2025 году, среднее по этим {n} профессиям "
        "равно {w:.2f}, без весов {m:.2f}. Причина в том, что на "
        "высокорисковые профессии приходится {es:.0%} занятых, а самих "
        "профессий среди сорока только {ps:.0%}.",
    ),
    "a_bias": (
        "BLS publishes only the fastest-growing occupations and those adding the most jobs. The link "
        "with employment growth comes from such a biased sample, and correlation alone does not show "
        "a cause.",
        "BLS публикует только самые быстрорастущие профессии и профессии с самым большим приростом "
        "рабочих мест. Связь с ростом занятости получена на такой смещённой выборке, а корреляция "
        "сама по себе причину не показывает.",
    ),

    # заключение
    "c_title": ("Conclusion", "Заключение"),
    "c_h1": ("What we found", "Что получилось"),
    "c1": (
        "The mean probability of automation in the sample is {m:.2f}, with a 95% confidence interval "
        "from {lo:.2f} to {hi:.2f}. {k} of {n} occupations, or {share:.0%}, are above 0.7.",
        "Средняя вероятность автоматизации по выборке {m:.2f}, 95% доверительный интервал от "
        "{lo:.2f} до {hi:.2f}. Выше 0.7 лежат {k} профессий из {n}, то есть {share:.0%}.",
    ),
    "c2": (
        'The distribution of probabilities is U-shaped: occupations cluster near 0 and near 1, and the middle is almost empty. The one-sample t-test does not reject a mean of 0.5 (p {p}).',
        'Распределение вероятностей U-образное: профессии сгруппированы у нуля и у единицы, середина почти пуста. Одновыборочный t-критерий не отвергает среднее 0.5 (p {p}).',
    ),
    "c3": (
        'Risk depends strongly on the group. In {g}, {share:.0%} of occupations are high-risk, and the share differs significantly from the other occupations (z-test, p {pz}). In {zero} there are none in the sample.',
        'Риск сильно зависит от группы. В группе {g} высокорисковых профессий {share:.0%}, и эта доля значимо отличается от остальных профессий (z-критерий, p {pz}). В группах {zero} их в выборке нет совсем.',
    ),
    "c4": (
        'The mean wage of high-risk occupations is {hi} USD against {lo} USD for low-risk ones (Welch t-test, p {p}).',
        'Средняя зарплата высокорисковых профессий {hi} USD против {lo} USD у низкорисковых (t-критерий Уэлча, p {p}).',
    ),
    "c5": (
        "Among the {n} occupations with BLS data, risk is related to wages (r = {rw:.2f}) and to "
        "employment growth (r = {rg:.2f}). The higher the probability of automation, the lower both "
        "tend to be.",
        "Среди {n} профессий с данными BLS риск связан с зарплатой (r = "
        "{rw:.2f}) и с ростом занятости (r = {rg:.2f}). "
        "Чем выше вероятность автоматизации, тем ниже в среднем и то, и другое.",
    ),
    "c_h2": ("Limitations", "Ограничения"),
    "c_lim": (
        "- The probabilities were estimated in 2013, before modern language models. They show the "
        "technical feasibility of full automation, not a forecast of job losses.\n"
        "- The sample is not fully random. 40 occupations were included because BLS has data for them, "
        "and the other 110 were drawn at random from the remaining 662, with the category shares "
        "matched to the full list of 702.\n"
        "- The BLS data cover the fastest-growing occupations, so conclusions about employment growth "
        "cannot be extended to the whole economy.\n"
        "- All data are for the US.",
        "- Вероятности оценены в 2013 году, до появления современных языковых моделей. Они "
        "показывают техническую возможность полной автоматизации, а не прогноз потери рабочих мест.\n"
        "- Выборка не полностью случайная. 40 профессий взяты потому, что для них есть данные BLS, "
        "остальные 110 выбраны случайно из оставшихся 662, и доли категорий подогнаны под полный "
        "список из 702.\n"
        "- Данные BLS относятся к самым быстрорастущим профессиям, поэтому выводы о росте занятости "
        "нельзя переносить на всю экономику.\n"
        "- Все данные по США.",
    ),
    "c_h3": ("Sources", "Источники"),
    "c_src": (
        "- Frey C. B., Osborne M. A. (2017). The Future of Employment: How susceptible are jobs to "
        "computerisation? Technological Forecasting and Social Change, 114, 254-280. "
        "[PDF](https://www.oxfordmartin.ox.ac.uk/downloads/academic/The_Future_of_Employment.pdf)\n"
        "- U.S. Bureau of Labor Statistics, Employment Projections 2025-35, table 1.3: "
        "[fastest-growing occupations](https://www.bls.gov/emp/tables/fastest-growing-occupations.htm)\n"
        "- U.S. Bureau of Labor Statistics, Employment Projections 2025-35, table 1.4: "
        "[occupations with the most job growth](https://www.bls.gov/emp/tables/occupations-most-job-growth.htm)",
        "- Frey C. B., Osborne M. A. (2017). The Future of Employment: How susceptible are jobs to "
        "computerisation? Technological Forecasting and Social Change, 114, 254-280. "
        "[PDF](https://www.oxfordmartin.ox.ac.uk/downloads/academic/The_Future_of_Employment.pdf)\n"
        "- U.S. Bureau of Labor Statistics, Employment Projections 2025-35, таблица 1.3: "
        "[fastest-growing occupations](https://www.bls.gov/emp/tables/fastest-growing-occupations.htm)\n"
        "- U.S. Bureau of Labor Statistics, Employment Projections 2025-35, таблица 1.4: "
        "[occupations with the most job growth](https://www.bls.gov/emp/tables/occupations-most-job-growth.htm)",
    ),
}
