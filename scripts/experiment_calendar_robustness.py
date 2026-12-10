"""
Thí nghiệm bổ sung phục vụ PHẢN BIỆN: "Lịch thời vụ lệch thì kết quả có đổi không?"

So sánh trên Tuyến B (90 dòng: An Giang, Kiên Giang, Cần Thơ x 10 năm x 3 vụ):
  (A) Dịch ĐỀU cả cửa sổ: -30, -20, -15, -10, -5, 0, +5, +10, +15, +20, +30 ngày
  (B) Lệch NGẪU NHIÊN từng dòng (mỗi tỉnh-năm-vụ lệch khác nhau, U[-15,15] và U[-30,30]), lặp 10 lần
  (C) Cửa sổ "tháng cố định" thô (không dùng khung tiểu vùng): ĐX 01/12-31/03, HT 01/05-31/08, TĐ 01/09-30/11
  (D) Mô hình KHÔNG dùng khí tượng (Structural_FE_Plus_Trend) -> mốc tham chiếu "lịch không còn ý nghĩa"

Hàm mô hình (build_anomaly_matrices, fit_predict_spec, expanding_cv_select) được nạp NGUYÊN VĂN
từ scripts/run_eda_and_modeling.py để đảm bảo cùng giao thức (Past -> Future, CV 2019-2022, Test 2023-2024).

Chạy:  python scripts/experiment_calendar_robustness.py
Kết quả: results/metrics/calendar_robustness_extended.csv, results/metrics/calendar_robustness_feature_drift.csv,
         results/figures/09_calendar_robustness_extended.png
"""
import os
os.environ['MPLCONFIGDIR'] = os.path.abspath('tmp/mpl-cache')
import json, warnings, time
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression, Ridge, Lasso, HuberRegressor
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.svm import SVR
from sklearn.neural_network import MLPRegressor
from sklearn.metrics import mean_absolute_error
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

warnings.filterwarnings('ignore')
RANDOM_SEED = 42

# ---- 1. Nạp nguyên văn các hàm mô hình từ pipeline chính (dòng 250-468) ----
src = open('scripts/run_eda_and_modeling.py', encoding='utf-8').read().splitlines()
start = next(i for i, l in enumerate(src) if l.startswith('def prepare_demeaned_xy'))
end = next(i for i, l in enumerate(src) if l.startswith('def eval_metrics'))
exec('\n'.join(src[start:end]), globals())

PARSIMONIOUS_METEO = ['vpd_mean_kpa', 'precip_total_mm', 'ws2m_mean_ms', 'pre_season_rain_90d_mm', 'oni_pre_season']
GROUP = ['province_id', 'season']

# ---- 2. Dữ liệu ----
base = pd.read_csv('data/processed/tier1_core_3seasons_model_ready.csv')
wx = pd.read_csv('data/interim/weather_daily_province_zonal.csv', parse_dates=['date'])
wx = wx.sort_values(['province_id', 'date'])
wx_by_prov = {p: g.set_index('date') for p, g in wx.groupby('province_id')}
WX_MIN, WX_MAX = wx['date'].min(), wx['date'].max()


def vpd(t, rh):
    es = 0.6108 * np.exp(17.27 * t / (t + 237.3))
    return np.maximum(0, es * (1 - rh / 100))


def aggregate(prov, s, e):
    """Tái tạo đúng công thức đặc trưng của scripts/build_clean_datasets.mjs."""
    g = wx_by_prov[prov]
    s = max(s, WX_MIN + pd.Timedelta(days=90))
    e = min(e, WX_MAX)
    sl = g.loc[s:e]
    pre = g.loc[s - pd.Timedelta(days=90): s - pd.Timedelta(days=1)]
    return {
        'vpd_mean_kpa': vpd(sl['T2M'], sl['RH2M']).mean(),
        'precip_total_mm': sl['PRECTOTCORR'].sum(),
        'ws2m_mean_ms': sl['WS2M'].mean(),
        'pre_season_rain_90d_mm': pre['PRECTOTCORR'].sum(),
        't2m_max_mean_c': sl['T2M_MAX'].mean(),
        'hot_days_gt35c': int((sl['T2M_MAX'] > 35).sum()),
    }


FIXED_MONTH = {  # cửa sổ "tháng cố định" thô, không dùng khung tiểu vùng
    'dong_xuan': ((-1, 12, 1), (0, 3, 31)),
    'he_thu': ((0, 5, 1), (0, 8, 31)),
    'thu_dong': ((0, 9, 1), (0, 11, 30)),
}


def build_scenario(shift_fn=None, fixed_month=False):
    df = base.copy()
    rows = []
    for i, r in df.iterrows():
        if fixed_month:
            (ys, ms, ds), (ye, me, de) = FIXED_MONTH[r['season']]
            s = pd.Timestamp(r['harvest_year'] + ys, ms, ds)
            e = pd.Timestamp(r['harvest_year'] + ye, me, de)
        else:
            sh = shift_fn(i, r)
            s = pd.Timestamp(r['window_start_date']) + pd.Timedelta(days=sh)
            e = pd.Timestamp(r['window_end_date']) + pd.Timedelta(days=sh)
        rows.append(aggregate(r['province_id'], s, e))
    feat = pd.DataFrame(rows, index=df.index)
    for c in feat.columns:
        df[c] = feat[c].values
    return df


# ---- 3. Kiểm tra tái tạo: shift 0 phải khớp file processed ----
chk = build_scenario(lambda i, r: 0)
for c in ['vpd_mean_kpa', 'precip_total_mm', 'ws2m_mean_ms', 'pre_season_rain_90d_mm']:
    diff = np.abs(chk[c] - base[c]).max()
    assert diff < 0.01, f'Tái tạo đặc trưng lệch ở {c}: {diff}'
print('[OK] Tái tạo đặc trưng tại shift 0 khớp file processed (sai lệch < 0.01).')

MODELS = [
    ('Baseline_Median', 'Baseline_Median', [], [{}]),
    ('FE_Trend_KhongKhiTuong', 'Structural_FE_Plus_Trend', [], [{'alpha': 0.1}]),
    ('Ridge_KhiTuong', 'Ridge_Anomaly_Weather', PARSIMONIOUS_METEO, [{'alpha': a, 'include_year': False} for a in [1.0, 5.0, 10.0, 25.0, 50.0, 100.0, 200.0]]),
    ('Ridge_KhiTuong_Trend', 'Ridge_Anomaly_Weather', PARSIMONIOUS_METEO, [{'alpha': a, 'include_year': True} for a in [1.0, 5.0, 10.0, 25.0, 50.0, 100.0, 200.0]]),
    ('Huber_KhiTuong', 'Huber_Anomaly_Weather', PARSIMONIOUS_METEO, [{'alpha': a, 'epsilon': e, 'include_year': False} for a in [0.1, 1.0, 10.0, 50.0] for e in [1.35, 1.5]]),
    ('Huber_KhiTuong_Trend', 'Huber_Anomaly_Weather', PARSIMONIOUS_METEO, [{'alpha': a, 'epsilon': e, 'include_year': True} for a in [0.1, 1.0, 10.0, 50.0] for e in [1.35, 1.5]]),
]


def within_r(df, col):
    y = df['yield_t_ha'] - df.groupby(GROUP)['yield_t_ha'].transform('mean')
    x = df[col] - df.groupby(GROUP)[col].transform('mean')
    return float(np.corrcoef(x, y)[0, 1])


def evaluate(df, scenario, family, rep=0):
    dev, test = df[df['harvest_year'] <= 2022], df[df['harvest_year'] >= 2023]
    out = []
    for label, spec, feats, grid in MODELS:
        bp, cv_mae, _, _ = expanding_cv_select(dev, spec, GROUP, GROUP, feats, grid)
        _, pte, _ = fit_predict_spec(spec, dev, test, GROUP, GROUP, feats, bp)
        out.append({'family': family, 'scenario': scenario, 'rep': rep, 'model': label,
                    'cv_mae': cv_mae, 'test_mae': mean_absolute_error(test['yield_t_ha'], pte),
                    'within_r_precip': within_r(df, 'precip_total_mm'),
                    'within_r_vpd': within_r(df, 'vpd_mean_kpa')})
    return out


def drift(df, scenario):
    d = {'scenario': scenario}
    for c in ['precip_total_mm', 'vpd_mean_kpa', 'ws2m_mean_ms', 'pre_season_rain_90d_mm', 't2m_max_mean_c']:
        d[f'r_vs_goc_{c}'] = round(float(np.corrcoef(df[c], base[c])[0, 1]), 3)
        d[f'pct_change_{c}'] = round(float((np.abs(df[c] - base[c]) / base[c].abs().clip(lower=1e-6)).median() * 100), 1)
    return d


t0 = time.time()
results, drifts = [], []

# (A) Dịch đều
for sh in [-30, -20, -15, -10, -5, 0, 5, 10, 15, 20, 30]:
    df = build_scenario(lambda i, r, sh=sh: sh)
    name = f'shift_{sh:+d}' if sh else 'goc_0'
    results += evaluate(df, name, 'A_dich_deu')
    drifts.append(drift(df, name))
    print(f'  done {name}  ({time.time() - t0:.0f}s)')

# (B) Lệch ngẫu nhiên từng dòng
for amp in [15, 30]:
    for rep in range(10):
        rng = np.random.default_rng(1000 * amp + rep)
        jit = rng.integers(-amp, amp + 1, size=len(base))
        df = build_scenario(lambda i, r, jit=jit: int(jit[i]))
        results += evaluate(df, f'random_pm{amp}', 'B_lech_ngau_nhien', rep)
        if rep == 0:
            drifts.append(drift(df, f'random_pm{amp}_rep0'))
    print(f'  done random ±{amp} x10  ({time.time() - t0:.0f}s)')

# (C) Tháng cố định
df = build_scenario(fixed_month=True)
results += evaluate(df, 'thang_co_dinh', 'C_thang_co_dinh')
drifts.append(drift(df, 'thang_co_dinh'))

res = pd.DataFrame(results)
res.to_csv('results/metrics/calendar_robustness_extended_raw.csv', index=False, encoding='utf-8-sig')
summary = (res.groupby(['family', 'scenario', 'model'], sort=False)
              .agg(cv_mae=('cv_mae', 'mean'), cv_mae_std=('cv_mae', 'std'),
                   test_mae=('test_mae', 'mean'), test_mae_std=('test_mae', 'std'),
                   within_r_precip=('within_r_precip', 'mean'), within_r_vpd=('within_r_vpd', 'mean'))
              .round(4).reset_index())
summary.to_csv('results/metrics/calendar_robustness_extended.csv', index=False, encoding='utf-8-sig')
pd.DataFrame(drifts).to_csv('results/metrics/calendar_robustness_feature_drift.csv', index=False, encoding='utf-8-sig')

# ---- 4. Biểu đồ ----
pd.set_option('display.width', 250)
piv_cv = summary.pivot_table(index='scenario', columns='model', values='cv_mae', sort=False)
piv_te = summary.pivot_table(index='scenario', columns='model', values='test_mae', sort=False)
print('\n=== CV MAE (2019-2022) ===\n', piv_cv.round(4).to_string())
print('\n=== TEST MAE (2023-2024) ===\n', piv_te.round(4).to_string())
print('\n=== Tương quan nội nhóm (precip, vpd) với năng suất ===\n',
      summary.drop_duplicates('scenario')[['scenario', 'within_r_precip', 'within_r_vpd']].to_string(index=False))
print('\n=== Độ trôi đặc trưng so với lịch gốc ===\n', pd.DataFrame(drifts).to_string(index=False))

fig, axes = plt.subplots(1, 2, figsize=(16, 6))
order = list(piv_cv.index)
for ax, piv, title in [(axes[0], piv_cv, 'Expanding-CV MAE 2019-2022'), (axes[1], piv_te, 'Test MAE 2023-2024')]:
    for m in piv.columns:
        ax.plot(range(len(order)), piv.loc[order, m], marker='o', label=m,
                linestyle='--' if m in ('Baseline_Median', 'FE_Trend_KhongKhiTuong') else '-')
    ax.set_xticks(range(len(order)))
    ax.set_xticklabels(order, rotation=45, ha='right')
    ax.axvline(order.index('goc_0'), color='grey', alpha=.4)
    ax.set_title(title); ax.set_ylabel('MAE (tấn/ha)')
axes[1].legend(fontsize=8, loc='upper left')
fig.suptitle('Hình 09 - Độ vững trước sai lệch lịch thời vụ (Tuyến B, 90 dòng)')
fig.tight_layout()
fig.savefig('results/figures/09_calendar_robustness_extended.png', dpi=200)
print(f'\nXong trong {time.time() - t0:.0f}s. Hình: results/figures/09_calendar_robustness_extended.png')
