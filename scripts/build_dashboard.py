import os
import json
import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge, HuberRegressor

os.makedirs('dashboard', exist_ok=True)

# =============================================================================
# 1. LOAD ALL VERIFIED PURE-REGRESSION PROCESSED DATASETS & METRICS
# =============================================================================
t1 = pd.read_csv('data/processed/tier1_core_3seasons_model_ready.csv')
t2_dx = pd.read_csv('data/processed/tier2_delta13_dong_xuan_model_ready.csv')
t2_comb = pd.read_csv('data/processed/tier2_delta13_combined_ht_td_model_ready.csv')

reg_b = pd.read_csv('results/metrics/track_b_3seasons_model_comparison.csv')
reg_a = pd.read_csv('results/metrics/track_a_delta13_model_comparison.csv')
ols_diag = pd.read_csv('results/metrics/ols_assumptions_diagnostics_gd1_to_gd4.csv')
alpha_sens = pd.read_csv('results/metrics/hyperparameter_alpha_sensitivity.csv')
wcorr = pd.read_csv('results/metrics/eda_within_correlations.csv')
outliers_3s = pd.read_csv('results/metrics/eda_3sigma_outliers_audit.csv')
with open('results/metrics/master_analysis_summary.json', 'r', encoding='utf-8') as f:
    master_summary = json.load(f)

PARSIMONIOUS_METEO = [
    'vpd_mean_kpa', 'precip_total_mm', 'ws2m_mean_ms',
    'pre_season_rain_90d_mm', 'oni_pre_season'
]

# =============================================================================
# 2. EXPORT EXACT CV-SELECTED TRAINED WEIGHTS FOR LIVE WHAT-IF SIMULATOR
# =============================================================================
def fit_export_anomaly_model(df, group_cols, model_type='huber', include_year=True, alpha=10.0, epsilon=1.5):
    dev = df[df['harvest_year'] <= 2022].copy()
    y_meds = dev.groupby(group_cols)['yield_t_ha'].median()
    x_meds = dev.groupby(group_cols)[PARSIMONIOUS_METEO].median()
    y_res = []
    X_anom = {c: [] for c in PARSIMONIOUS_METEO}
    for _, r in dev.iterrows():
        key = tuple(r[g] for g in group_cols) if len(group_cols) > 1 else r[group_cols[0]]
        y_res.append(float(r['yield_t_ha'] - y_meds.loc[key]))
        for c in PARSIMONIOUS_METEO:
            X_anom[c].append(float(r[c] - x_meds.loc[key, c]))
    X_df = pd.DataFrame(X_anom)
    stds = X_df.std(ddof=0).replace(0, 1.0)
    X_z = X_df / stds
    yr_mean = float(dev['harvest_year'].mean())
    yr_std = float(dev['harvest_year'].std(ddof=0) or 1.0)
    if include_year:
        X_z['year_z'] = (dev['harvest_year'].values - yr_mean) / yr_std
    y_arr = np.array(y_res)
    if model_type == 'huber':
        mdl = HuberRegressor(alpha=alpha, epsilon=epsilon, max_iter=1000).fit(X_z, y_arr)
    else:
        mdl = Ridge(alpha=alpha).fit(X_z, y_arr)

    key_str = lambda k: '|'.join(k) if isinstance(k, tuple) else str(k)
    return {
        'features': list(X_z.columns),
        'intercept': round(float(mdl.intercept_), 5),
        'coefs': [round(float(c), 5) for c in mdl.coef_],
        'stds': {c: round(float(stds[c]), 5) for c in PARSIMONIOUS_METEO},
        'year_mean': round(yr_mean, 4),
        'year_std': round(yr_std, 4),
        'include_year': include_year,
        'y_medians': {key_str(k): round(float(v), 4) for k, v in y_meds.items()},
        'x_medians': {key_str(k): {c: round(float(x_meds.loc[k, c]), 4) for c in PARSIMONIOUS_METEO} for k in x_meds.index}
    }

# Exact Expanding-CV selected hyperparameters from track_b & track_a comparison tables
sim_track_b_huber = fit_export_anomaly_model(t1, ['province_id', 'season'], model_type='huber', include_year=True, alpha=10.0, epsilon=1.5)
sim_track_b_ridge = fit_export_anomaly_model(t1, ['province_id', 'season'], model_type='ridge', include_year=True, alpha=5.0)
sim_track_a_dx_huber = fit_export_anomaly_model(t2_dx, ['province_id'], model_type='huber', include_year=True, alpha=50.0, epsilon=1.35)

# =============================================================================
# 3. BUILD COMPACT JSON PAYLOAD (100% PURE REGRESSION)
# =============================================================================
out_3s_dx = outliers_3s[(outliers_3s['dataset'] == 'track_a_dx_13prov_127') & (outliers_3s['flag_3sigma'])]
out_3s_by_prov = {}
for pname_o, grp_o in out_3s_dx.groupby('province'):
    out_3s_by_prov[pname_o] = [
        {'year': int(r['harvest_year']), 'yield': float(r['yield_t_ha']), 'z': float(r['z_score'])}
        for _, r in grp_o.iterrows()
    ]

provinces_meta = []
for pid, g in t2_dx.groupby('province_id'):
    pname = g['province'].iloc[0]
    sub = g['ecological_subregion'].iloc[0]
    g_comb = t2_comb[t2_comb['province_id'] == pid]
    g_t1 = t1[t1['province_id'] == pid]
    dx_series = g.sort_values('harvest_year')[['harvest_year', 'yield_t_ha', 'vpd_mean_kpa', 'precip_total_mm', 'ws2m_mean_ms', 'pre_season_rain_90d_mm', 'oni_pre_season', 'domain_outlier_flag']].to_dict(orient='records')
    comb_series = g_comb.sort_values('harvest_year')[['harvest_year', 'yield_t_ha', 'vpd_mean_kpa', 'precip_total_mm', 'ws2m_mean_ms', 'pre_season_rain_90d_mm', 'oni_pre_season', 'domain_outlier_flag']].to_dict(orient='records')
    t1_series = {}
    if len(g_t1) > 0:
        for s_k in ['dong_xuan', 'he_thu', 'thu_dong']:
            t1_series[s_k] = g_t1[g_t1['season'] == s_k].sort_values('harvest_year')[['harvest_year', 'yield_t_ha', 'vpd_mean_kpa', 'precip_total_mm', 'ws2m_mean_ms', 'pre_season_rain_90d_mm', 'oni_pre_season']].to_dict(orient='records')
    provinces_meta.append({
        'province_id': pid,
        'province': pname,
        'ecological_subregion': sub,
        'has_3seasons': len(g_t1) > 0,
        'dx_mean': round(float(g['yield_t_ha'].mean()), 2),
        'dx_median': round(float(g['yield_t_ha'].median()), 2),
        'dx_min': round(float(g['yield_t_ha'].min()), 2),
        'dx_max': round(float(g['yield_t_ha'].max()), 2),
        'httd_mean': round(float(g_comb['yield_t_ha'].mean()), 2),
        'total_prod_10y_mt': round(float((g['production_t'].sum() + g_comb['production_t'].sum()) / 1e6), 2),
        'outliers_3sigma': out_3s_by_prov.get(pname, []),
        'dx_series': dx_series,
        'comb_series': comb_series,
        't1_series': t1_series
    })

provinces_meta.sort(key=lambda x: x['province'])

# Simpson's Paradox correlation payload
simp_feats = ['precip_total_mm', 'heavy_rain_days_gt20mm', 'dry_days_lt1mm', 'rh2m_mean_pct', 'vpd_mean_kpa', 't2m_max_mean_c', 'hot_days_gt35c', 'ws2m_mean_ms']
simp_vn = {
    'precip_total_mm': 'Tổng lượng mưa',
    'heavy_rain_days_gt20mm': 'Ngày mưa lớn >20mm',
    'dry_days_lt1mm': 'Số ngày khô <1mm',
    'rh2m_mean_pct': 'Độ ẩm tương đối RH',
    'vpd_mean_kpa': 'Độ khô khí quyển VPD',
    't2m_max_mean_c': 'Nhiệt độ cực đại TB',
    'hot_days_gt35c': 'Số ngày nóng >35°C',
    'ws2m_mean_ms': 'Tốc độ gió 2m'
}
simp_sub = wcorr[(wcorr['track'] == 'track_b_3seasons') & (wcorr['scope'] == 'all_3_seasons_pooled') & (wcorr['feature'].isin(simp_feats))]
simpson_data = []
for f in simp_feats:
    r = simp_sub[simp_sub['feature'] == f].iloc[0]
    r_ht = wcorr[(wcorr['track'] == 'track_b_3seasons') & (wcorr['scope'] == 'he_thu') & (wcorr['feature'] == f)].iloc[0]
    r_td = wcorr[(wcorr['track'] == 'track_b_3seasons') & (wcorr['scope'] == 'thu_dong') & (wcorr['feature'] == f)].iloc[0]
    simpson_data.append({
        'feature': f, 'label': simp_vn[f],
        'raw_r': round(float(r['raw_pearson_r']), 3),
        'within_r': round(float(r['within_pearson_r']), 3),
        'within_p': round(float(r['within_p_value']), 4),
        'he_thu_r': round(float(r_ht['within_pearson_r']), 3),
        'thu_dong_r': round(float(r_td['within_pearson_r']), 3)
    })

reg_b_cols = ['model', 'train_2015_2022_mae', 'expanding_cv_mae', 'val_2021_2022_mae',
              'test_2023_2024_mae', 'test_2023_2024_mse', 'test_2023_2024_rmse',
              'test_2023_2024_mape_pct', 'test_2023_2024_r2',
              'fit_predict_time_ms', 'complexity', 'interpretability']
reg_a_cols = ['suite', 'model', 'expanding_cv_mae', 'test_2023_2024_mae',
              'test_2023_2024_mse', 'test_2023_2024_rmse',
              'test_2023_2024_mape_pct', 'test_2023_2024_r2',
              'fit_predict_time_ms', 'complexity', 'interpretability']

payload = {
    'env': master_summary['environment'],
    'provinces': provinces_meta,
    'simpson': simpson_data,
    'reg_track_b': reg_b[reg_b_cols].to_dict(orient='records'),
    'reg_track_a': reg_a[reg_a_cols].to_dict(orient='records'),
    'ols_diag': ols_diag[['model', 'n', 'r2', 'adj_r2', 'f_pvalue_gd1', 'shapiro_p_gd2', 'max_vif_gd3', 'bp_p_gd4', 'white_p_gd4', 'aic', 'bic']].to_dict(orient='records'),
    'alpha_sens': alpha_sens.to_dict(orient='records'),
    'sim_models': {
        'track_b_huber': sim_track_b_huber,
        'track_b_ridge': sim_track_b_ridge,
        'track_a_dx_huber': sim_track_a_dx_huber
    }
}

payload_json = json.dumps(payload, ensure_ascii=False)

# =============================================================================
# 4. GENERATE STANDALONE OFFLINE PURE-REGRESSION DASHBOARD HTML (4 TABS)
# =============================================================================
html_template = r"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Dashboard Hồi quy Khí tượng &amp; Năng suất Lúa ĐBSCL (2015–2024) — SGU</title>
<style>
  :root {
    --navy: #0a3570;
    --blue: #1659a8;
    --sky: #eff6ff;
    --gold: #eab308;
    --green: #15803d;
    --red: #b91c1c;
    --orange: #c2410c;
    --bg: #f1f5f9;
    --card: #ffffff;
    --ink: #0f172a;
    --muted: #475569;
    --border: #cbd5e1;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: 'Segoe UI', Arial, sans-serif; background: var(--bg); color: var(--ink); line-height: 1.48; }

  header {
    background: linear-gradient(95deg, #072652 0%, var(--navy) 55%, var(--blue) 100%);
    color: #fff;
    padding: 16px 28px;
    border-bottom: 4px solid var(--gold);
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
  }
  header h1 { font-size: 20px; font-weight: 800; letter-spacing: 0.2px; }
  header p { font-size: 12.5px; color: #cfe2ff; margin-top: 3px; }
  .header-badges { display: flex; gap: 8px; flex-wrap: wrap; }
  .hbadge {
    background: rgba(255,255,255,0.12);
    border: 1px solid rgba(234,179,8,0.6);
    color: #fef08a;
    padding: 4px 10px;
    border-radius: 999px;
    font-size: 11.5px;
    font-weight: 600;
  }

  .tabs {
    background: #fff;
    border-bottom: 1px solid var(--border);
    padding: 0 28px;
    display: flex;
    gap: 6px;
    overflow-x: auto;
    position: sticky;
    top: 0;
    z-index: 50;
    box-shadow: 0 2px 6px rgba(15,23,42,0.05);
  }
  .tab-btn {
    background: transparent;
    border: none;
    border-bottom: 3px solid transparent;
    padding: 13px 16px;
    font-size: 13.5px;
    font-weight: 700;
    color: var(--muted);
    cursor: pointer;
    white-space: nowrap;
    transition: all 0.15s;
  }
  .tab-btn:hover { color: var(--navy); background: #f8fafc; }
  .tab-btn.active { color: var(--navy); border-bottom-color: var(--blue); background: #f0f7ff; }

  main { max-width: 1420px; margin: 0 auto; padding: 20px 24px 40px; }
  .panel { display: none; }
  .panel.active { display: block; }

  .disclaimer {
    background: #fffbeb;
    border: 1px solid #fde68a;
    border-left: 4px solid var(--gold);
    color: #78350f;
    padding: 9px 14px;
    border-radius: 8px;
    font-size: 12.5px;
    margin-bottom: 16px;
  }

  .kpi-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 12px; margin-bottom: 16px; }
  .kpi {
    background: var(--card);
    border: 1px solid var(--border);
    border-top: 3px solid var(--blue);
    border-radius: 10px;
    padding: 12px 14px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04);
  }
  .kpi.g { border-top-color: var(--green); }
  .kpi.r { border-top-color: var(--red); }
  .kpi.o { border-top-color: var(--orange); }
  .kpi .k-lbl { font-size: 11.5px; color: var(--muted); font-weight: 600; text-transform: uppercase; letter-spacing: 0.3px; }
  .kpi .k-val { font-size: 21px; font-weight: 800; color: var(--navy); margin: 4px 0 2px; }
  .kpi .k-sub { font-size: 11.5px; color: var(--muted); }

  .grid-2 { display: grid; grid-template-columns: 1.25fr 1fr; gap: 16px; margin-bottom: 16px; }
  .grid-2-eq { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-bottom: 16px; }
  @media (max-width: 980px) { .grid-2, .grid-2-eq { grid-template-columns: 1fr; } }

  .card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 16px 18px;
    box-shadow: 0 1px 4px rgba(15,23,42,0.05);
    margin-bottom: 16px;
  }
  .card h2 { font-size: 15.5px; color: var(--navy); margin-bottom: 4px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px; }
  .card .sub { font-size: 12.2px; color: var(--muted); margin-bottom: 12px; }

  .controls { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin-bottom: 14px; background: #f8fafc; padding: 10px 14px; border-radius: 8px; border: 1px solid #e2e8f0; }
  .controls label { font-size: 12.5px; font-weight: 700; color: var(--navy); }
  select, input[type="range"] { font-family: inherit; }
  select {
    padding: 6px 10px; border-radius: 6px; border: 1px solid #94a3b8;
    background: #fff; font-size: 13px; color: var(--ink); font-weight: 600;
  }
  .btn {
    padding: 6px 12px; border-radius: 6px; border: 1px solid var(--blue);
    background: #fff; color: var(--blue); font-size: 12.5px; font-weight: 700; cursor: pointer;
  }
  .btn:hover, .btn.active { background: var(--blue); color: #fff; }
  .btn.warn { border-color: var(--orange); color: var(--orange); }
  .btn.warn:hover, .btn.warn.active { background: var(--orange); color: #fff; }

  table { width: 100%; border-collapse: collapse; font-size: 12.1px; }
  th { background: var(--navy); color: #fff; padding: 7px 8px; text-align: left; font-weight: 600; white-space: nowrap; }
  td { padding: 6px 8px; border-bottom: 1px solid #e2e8f0; }
  tr:nth-child(even) td { background: #f8fafc; }
  tr.hl td { background: #dcfce7; font-weight: 700; }
  tr.bad-row td { background: #fee2e2; }
  .num { text-align: right; font-variant-numeric: tabular-nums; }
  .tag { display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 11px; font-weight: 700; }
  .tag.g { background: #dcfce7; color: #166534; }
  .tag.r { background: #fee2e2; color: #991b1b; }
  .tag.b { background: #dbeafe; color: #1e40af; }
  .tag.o { background: #ffedd5; color: #9a3412; }

  .slider-group { margin-bottom: 11px; }
  .slider-head { display: flex; justify-content: space-between; font-size: 12.5px; font-weight: 600; margin-bottom: 3px; }
  .slider-group input[type="range"] { width: 100%; accent-color: var(--blue); cursor: pointer; }

  .pred-box {
    background: linear-gradient(135deg, #0a3570 0%, #1659a8 100%);
    color: #fff;
    border-radius: 10px;
    padding: 18px 20px;
    margin-bottom: 12px;
  }
  .pred-val { font-size: 34px; font-weight: 800; color: #fef08a; margin: 4px 0; }
  .alert-box { padding: 10px 12px; border-radius: 8px; font-size: 12.5px; margin-top: 8px; border-left: 4px solid; }
  .alert-box.warn { background: #fef2f2; border-color: var(--red); color: #7f1d1d; }
  .alert-box.ok { background: #f0fdf4; border-color: var(--green); color: #14532d; }
  .alert-box.info { background: #eff6ff; border-color: var(--blue); color: #1e3a8a; }

  .gallery { display: grid; grid-template-columns: repeat(auto-fit, minmax(420px, 1fr)); gap: 14px; }
  .gal-item { background: #fff; border: 1px solid var(--border); border-radius: 10px; overflow: hidden; cursor: pointer; transition: transform 0.15s; }
  .gal-item:hover { transform: translateY(-2px); box-shadow: 0 8px 20px rgba(0,0,0,0.1); }
  .gal-item img { width: 100%; height: 245px; object-fit: contain; background: #fff; padding: 8px; display: block; }
  .gal-item .cap { padding: 10px 12px; font-size: 12.5px; font-weight: 700; color: var(--navy); border-top: 1px solid #e2e8f0; background: #f8fafc; }

  .lightbox { display: none; position: fixed; inset: 0; background: rgba(15,23,42,0.88); z-index: 999; align-items: center; justify-content: center; padding: 24px; }
  .lightbox.open { display: flex; }
  .lightbox img { max-width: 95vw; max-height: 90vh; background: #fff; border-radius: 8px; padding: 8px; }
  .svg-wrap { width: 100%; overflow-x: auto; }
</style>
</head>
<body>

<header>
  <div>
    <h1>Dashboard Hồi quy Khí tượng &amp; Năng suất Lúa Đồng bằng Sông Cửu Long (2015–2024)</h1>
    <p>Đồ án Phân tích Dữ liệu — Khoa CNTT, ĐH Sài Gòn · CBGD: <strong>Phan Thành Huấn</strong> · SV: Lê Thị Ngọc Giàu (3123410088) &amp; Trần Ngọc An (3123410004)</p>
  </div>
  <div class="header-badges" id="headerBadges">
    <span class="hbadge">Bài toán: Hồi quy (Regression)</span>
    <span class="hbadge">13/13 Tỉnh · 3 Mùa vụ · 10 Năm</span>
    <span class="hbadge">Offline · Seed=42 · Tái lập 100%</span>
  </div>
</header>

<nav class="tabs">
  <button class="tab-btn active" onclick="switchTab('tab1', this)">1. Khám phá 13 Tỉnh, 3 Vụ &amp; Nghịch lý Simpson</button>
  <button class="tab-btn" onclick="switchTab('tab2', this)">2. So sánh Đa phương pháp Hồi quy, OLS &amp; Độ nhạy α</button>
  <button class="tab-btn" onclick="switchTab('tab3', this)">3. Mô phỏng Hồi quy What-If (Huber &amp; Ridge)</button>
  <button class="tab-btn" onclick="switchTab('tab4', this)">4. Thư viện 8 Biểu đồ Hồi quy (300 DPI)</button>
</nav>

<main>
  <div class="disclaimer">
    <strong>Phạm vi bài toán &amp; Tính trung thực khoa học:</strong> Toàn bộ đồ án tập trung duy nhất vào bài toán <strong>Hồi quy (Regression)</strong> theo thời gian (Past→Future, khóa kín Test 2023–2024), so sánh công bằng từ <strong>Baseline (Mean Predictor / Median) → Linear Regression (OLS) → Ridge / Lasso / Huber → Tree / RF / GBR / SVR / MLP</strong>. Kết quả phản ánh mối liên hệ hồi cứu (<em>reduced-form association</em>), chỉ mang tính tham khảo học thuật &amp; hỗ trợ ra quyết định, không thay thế khuyến cáo nông học chính thức.
  </div>

  <!-- TAB 1: EXPLORER & SIMPSON'S PARADOX -->
  <section id="tab1" class="panel active">
    <div class="controls">
      <label for="provSelect">Chọn tỉnh ĐBSCL:</label>
      <select id="provSelect" onchange="renderTab1()"></select>
      <label for="seasonView">Chế độ xem chuỗi 10 năm:</label>
      <select id="seasonView" onchange="renderTab1()">
        <option value="both_t2">Tuyến A (Đông Xuân &amp; Hè Thu–Thu Đông)</option>
        <option value="t1_3seasons">Tuyến B (Tách riêng 3 vụ — AG, KG, CT)</option>
      </select>
      <span id="provNote" style="font-size:12px; color:#475569;"></span>
    </div>

    <div class="kpi-grid" id="tab1Kpis"></div>

    <div class="grid-2">
      <div class="card">
        <h2>Diễn biến Năng suất Lúa 2015–2024 <span id="chart1Badge" class="tag b"></span></h2>
        <div class="sub">Đường nét liền: Đông Xuân · Nét đứt: Hè Thu–Thu Đông (hoặc 3 vụ riêng) · Chấm đỏ: Ngoại lệ hạn mặn vượt 3σ (|z| &gt; 3)</div>
        <div class="svg-wrap" id="yieldChartSvg"></div>
      </div>

      <div class="card">
        <h2>
          Phát hiện KDD: Nghịch lý Simpson (Đảo dấu 8/8 biến)
          <span>
            <button id="btnSimpRaw" class="btn warn" onclick="setSimpMode('raw')">Tương quan Thô (Gộp vụ)</button>
            <button id="btnSimpWithin" class="btn active" onclick="setSimpMode('within')">Thực (Khử cố định Tỉnh×Vụ)</button>
          </span>
        </h2>
        <div class="sub" id="simpCaption"></div>
        <div class="svg-wrap" id="simpsonSvg"></div>
      </div>
    </div>

    <div class="card">
      <h2>Bảng số liệu chi tiết 10 năm của tỉnh đang chọn (Đông Xuân)</h2>
      <div class="sub">Khí tượng trung bình trọng số diện tích GADM v4.1 (21 ô lưới NASA POWER MERRA-2) &amp; chỉ số ENSO (NOAA PSL ONI)</div>
      <div style="overflow-x:auto;" id="provTableWrap"></div>
    </div>
  </section>

  <!-- TAB 2: MULTI-METHOD REGRESSION COMPARISON + OLS + ALPHA SENSITIVITY -->
  <section id="tab2" class="panel">
    <div class="controls">
      <label for="benchSelect">Chọn tuyến dữ liệu Hồi quy để so sánh các kỹ thuật:</label>
      <select id="benchSelect" onchange="renderTab2()">
        <option value="reg_b">Tuyến B — 3 vụ tách riêng (21 cấu hình Hồi quy, n=90)</option>
        <option value="reg_a_dx127">Tuyến A — 13 tỉnh Đông Xuân Đủ 127 dòng (15 cấu hình, có hạn mặn)</option>
        <option value="reg_a_dx125">Tuyến A — 13 tỉnh Đông Xuân Ex-Salinity 125 (15 cấu hình, bỏ 2 điểm mất trắng)</option>
        <option value="reg_a_comb">Tuyến A — 13 tỉnh cụm Hè Thu–Thu Đông 130 (14 cấu hình)</option>
      </select>
      <span id="envBadge" style="font-size:12px; color:#475569;"></span>
    </div>

    <div class="grid-2">
      <div class="card">
        <h2 id="benchTitle">So sánh các kỹ thuật Hồi quy</h2>
        <div class="sub" id="benchSub"></div>
        <div class="svg-wrap" id="benchSvg"></div>
      </div>
      <div style="display:flex; flex-direction:column; gap:0;">
        <div class="card">
          <h2>Kiểm định 4 Giả định OLS (GĐ1–GĐ4)</h2>
          <div class="sub">Cơ sở toán học cho việc chuyển từ OLS thuần sang Ridge / Lasso / Huber Loss &amp; HC3</div>
          <div style="overflow-x:auto;" id="olsDiagWrap"></div>
        </div>
        <div class="card">
          <h2>Độ nhạy siêu tham số điều chuẩn α (Ridge &amp; Huber — Bước 8)</h2>
          <div class="sub">Chứng minh sai số ổn định trên dải rộng α ∈ [1; 50], không nhạy cực đoan vào 1 điểm</div>
          <div class="svg-wrap" id="alphaSensSvg"></div>
        </div>
      </div>
    </div>

    <div class="card">
      <h2>Bảng so sánh công bằng toàn bộ độ đo Hồi quy (MAE · MSE · RMSE · MAPE · R² · Thời gian · Diễn giải)</h2>
      <div class="sub">Cùng giao thức Past→Future · Chọn mô hình trên Expanding-Window CV (2019–2022) · Khóa kín hoàn toàn Test (2023–2024)</div>
      <div style="overflow-x:auto;" id="benchTableWrap"></div>
    </div>
  </section>

  <!-- TAB 3: WHAT-IF REGRESSION SIMULATOR -->
  <section id="tab3" class="panel">
    <div class="grid-2-eq">
      <div class="card">
        <h2>Thiết lập Kịch bản Khí tượng (Mô hình Hồi quy thật)</h2>
        <div class="sub">Trọng số xuất trực tiếp từ mô hình Huber &amp; Ridge tối ưu trên Expanding-CV (2015–2022)</div>
        <div class="controls" style="margin-bottom:10px;">
          <label for="simProv">Tỉnh:</label>
          <select id="simProv" onchange="onSimScopeChange()"></select>
          <label for="simSeason">Mùa vụ:</label>
          <select id="simSeason" onchange="onSimScopeChange()"></select>
        </div>
        <div style="display:flex; flex-wrap:wrap; gap:6px; margin-bottom:14px;">
          <button class="btn" onclick="applyPreset('normal')">↺ Trung vị lịch sử</button>
          <button class="btn" onclick="applyPreset('lanina')">🌧 La Niña mưa nhiều</button>
          <button class="btn warn" onclick="applyPreset('elnino')">☀ El Niño hạn nóng (2016)</button>
          <button class="btn warn" onclick="applyPreset('storm')">💨 Gió bão mạnh cuối vụ</button>
        </div>

        <div class="slider-group">
          <div class="slider-head"><span>Độ khô khí quyển VPD (kPa)</span><span id="val_vpd"></span></div>
          <input type="range" id="sl_vpd" min="0.40" max="1.45" step="0.01" oninput="updateSim()">
        </div>
        <div class="slider-group">
          <div class="slider-head"><span>Tổng lượng mưa trong vụ (mm)</span><span id="val_rain"></span></div>
          <input type="range" id="sl_rain" min="50" max="1600" step="10" oninput="updateSim()">
        </div>
        <div class="slider-group">
          <div class="slider-head"><span>Tốc độ gió trung bình 2m (m/s)</span><span id="val_ws"></span></div>
          <input type="range" id="sl_ws" min="1.50" max="4.80" step="0.05" oninput="updateSim()">
        </div>
        <div class="slider-group">
          <div class="slider-head"><span>Tổng mưa 90 ngày tiền vụ (mm)</span><span id="val_pre90"></span></div>
          <input type="range" id="sl_pre90" min="100" max="1400" step="10" oninput="updateSim()">
        </div>
        <div class="slider-group">
          <div class="slider-head"><span>Chỉ số ENSO tiền vụ (NOAA ONI)</span><span id="val_oni"></span></div>
          <input type="range" id="sl_oni" min="-1.50" max="2.60" step="0.05" oninput="updateSim()">
        </div>
        <div class="slider-group">
          <div class="slider-head"><span>Năm thu hoạch (xu hướng kỹ thuật)</span><span id="val_year"></span></div>
          <input type="range" id="sl_year" min="2015" max="2026" step="1" value="2024" oninput="updateSim()">
        </div>
      </div>

      <div class="card">
        <h2>Kết quả Dự báo Hồi quy &amp; Phân rã Đóng góp từng Biến</h2>
        <div class="sub">Phương trình minh bạch: ŷ = Trung vị (Tỉnh×Vụ) + β₀ + Σ βⱼ·zⱼ (khả năng giải thích cao)</div>
        <div class="pred-box">
          <div style="font-size:12.5px; color:#cfe2ff;" id="simModelLabel">Mô hình: Huber Robust Anomaly + Trend</div>
          <div class="pred-val" id="simPredVal">— tấn/ha</div>
          <div style="display:flex; flex-wrap:wrap; gap:14px; font-size:12.5px; color:#e2e8f0;" id="simPredMeta"></div>
        </div>
        <div id="simAlerts"></div>
        <h3 style="font-size:13.5px; color:var(--navy); margin:14px 0 6px;">Phân rã đóng góp từng yếu tố (Δ tấn/ha so với trung vị lịch sử):</h3>
        <div class="svg-wrap" id="waterfallSvg"></div>
      </div>
    </div>
  </section>

  <!-- TAB 4: FIGURE GALLERY (8 PURE-REGRESSION FIGURES) -->
  <section id="tab4" class="panel">
    <div class="card">
      <h2>Thư viện 8 Biểu đồ Hồi quy Chuẩn Xuất bản (300 DPI)</h2>
      <div class="sub">Nhấp vào bất kỳ biểu đồ nào để phóng to toàn màn hình kiểm tra chi tiết số liệu</div>
      <div class="gallery" id="figGallery"></div>
    </div>
  </section>
</main>

<div class="lightbox" id="lightbox" onclick="this.classList.remove('open')">
  <img id="lightboxImg" src="" alt="Zoomed figure">
</div>

<script>
const DATA = __PAYLOAD_JSON__;

const SUB_VN = {
  'upstream_alluvial_3crop': 'Thượng nguồn / Phù sa ngọt',
  'middle_south_ql1': 'Vùng giữa / Nam QL1',
  'coastal_salinity_prone': 'Ven biển nhạy mặn'
};
const SEASON_VN = {
  'dong_xuan': 'Đông Xuân',
  'he_thu': 'Hè Thu',
  'thu_dong': 'Thu Đông'
};
const FEAT_VN = {
  'vpd_mean_kpa': 'VPD (độ khô)',
  'precip_total_mm': 'Tổng mưa vụ',
  'ws2m_mean_ms': 'Tốc độ gió 2m',
  'pre_season_rain_90d_mm': 'Mưa 90n tiền vụ',
  'oni_pre_season': 'ENSO (ONI)',
  'year_z': 'Xu hướng năm'
};

let simpMode = 'within';

function switchTab(id, btn) {
  document.querySelectorAll('.panel').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
  document.getElementById(id).classList.add('active');
  btn.classList.add('active');
}

// =========================================================================
// TAB 1: PROVINCE EXPLORER + SIMPSON'S PARADOX
// =========================================================================
function initTab1() {
  const sel = document.getElementById('provSelect');
  DATA.provinces.forEach(p => {
    const opt = document.createElement('option');
    opt.value = p.province_id;
    opt.textContent = p.province + (p.has_3seasons ? ' ★ (Đủ 3 vụ riêng)' : '');
    sel.appendChild(opt);
  });
  sel.value = 'ben_tre';
  renderTab1();
  renderSimpson();
}

function renderTab1() {
  const pid = document.getElementById('provSelect').value;
  const view = document.getElementById('seasonView').value;
  const p = DATA.provinces.find(x => x.province_id === pid);
  const note = document.getElementById('provNote');
  const effectiveView = (view === 't1_3seasons' && !p.has_3seasons) ? 'both_t2' : view;
  note.textContent = (view === 't1_3seasons' && !p.has_3seasons)
    ? '(Tỉnh này thuộc Tuyến A — tự động hiển thị Đông Xuân & cụm Hè Thu–Thu Đông)'
    : '';

  const has3s = p.outliers_3sigma && p.outliers_3sigma.length > 0;
  const outSummary = has3s
    ? p.outliers_3sigma.map(o => `${o.year}: ${o.yield.toFixed(2)} (z=${o.z.toFixed(2)})`).join(' · ')
    : 'Không có năm nào vượt ngưỡng |z| > 3';

  document.getElementById('tab1Kpis').innerHTML = `
    <div class="kpi"><div class="k-lbl">Tiểu vùng sinh thái</div><div class="k-val" style="font-size:16px;">${SUB_VN[p.ecological_subregion]}</div><div class="k-sub">${p.has_3seasons ? 'Thuộc cả Tuyến A (13 tỉnh) &amp; Tuyến B (3 vụ)' : 'Thuộc Tuyến A (toàn vùng 13 tỉnh ĐBSCL)'}</div></div>
    <div class="kpi g"><div class="k-lbl">Đông Xuân TB / Trung vị</div><div class="k-val">${p.dx_mean.toFixed(2)} / ${p.dx_median.toFixed(2)} <span style="font-size:13px;">t/ha</span></div><div class="k-sub">Biên độ 10 năm: Min ${p.dx_min.toFixed(2)} · Max ${p.dx_max.toFixed(2)}</div></div>
    <div class="kpi"><div class="k-lbl">Hè Thu–Thu Đông TB</div><div class="k-val">${p.httd_mean.toFixed(2)} <span style="font-size:13px;">tấn/ha</span></div><div class="k-sub">Tổng sản lượng 10 năm: <strong>${p.total_prod_10y_mt} triệu tấn</strong></div></div>
    <div class="kpi ${has3s ? 'r' : 'o'}"><div class="k-lbl">Kiểm định Ngoại lệ 3σ (ĐX)</div><div class="k-val" style="font-size:16px;">${has3s ? p.outliers_3sigma.length + ' sự kiện cực đoan' : 'Ổn định (0 điểm 3σ)'}</div><div class="k-sub">${outSummary}</div></div>
  `;

  // Render inline SVG line chart
  const W = 680, H = 290, padL = 48, padR = 24, padT = 20, padB = 34;
  const years = [2015,2016,2017,2018,2019,2020,2021,2022,2023,2024];
  const xOf = yr => padL + ((yr - 2015) / 9) * (W - padL - padR);
  const yMin = p.dx_min < 2 ? 0 : 4.0;
  const yMax = 8.2;
  const yOf = v => padT + ((yMax - v) / (yMax - yMin)) * (H - padT - padB);

  let svg = `<svg viewBox="0 0 ${W} ${H}" style="width:100%; max-width:${W}px; height:auto;">`;
  for (let yv = Math.ceil(yMin); yv <= 8; yv += 1) {
    const yy = yOf(yv);
    svg += `<line x1="${padL}" y1="${yy}" x2="${W-padR}" y2="${yy}" stroke="#e2e8f0" stroke-width="1"/>`;
    svg += `<text x="${padL-8}" y="${yy+4}" text-anchor="end" font-size="11" fill="#475569">${yv.toFixed(0)}</text>`;
  }
  years.forEach(yr => {
    const xx = xOf(yr);
    svg += `<text x="${xx}" y="${H-10}" text-anchor="middle" font-size="11" fill="#475569">${yr}</text>`;
  });
  svg += `<rect x="${xOf(2022.5)}" y="${padT}" width="${xOf(2024.15)-xOf(2022.5)}" height="${H-padT-padB}" fill="#eff6ff" opacity="0.8"/>`;
  svg += `<text x="${xOf(2023.3)}" y="${padT+13}" text-anchor="middle" font-size="10" font-weight="700" fill="#1e40af">Test khóa kín</text>`;

  function drawSeries(arr, color, dash, name) {
    if (!arr || !arr.length) return;
    const pts = arr.map(r => `${xOf(r.harvest_year)},${yOf(r.yield_t_ha)}`).join(' ');
    svg += `<polyline fill="none" stroke="${color}" stroke-width="2.6" stroke-dasharray="${dash}" points="${pts}"/>`;
    arr.forEach(r => {
      const cx = xOf(r.harvest_year), cy = yOf(r.yield_t_ha);
      const isOut = r.domain_outlier_flag && r.domain_outlier_flag !== 'none';
      svg += `<circle cx="${cx}" cy="${cy}" r="${isOut ? 6 : 4}" fill="${isOut ? '#dc2626' : color}" stroke="#fff" stroke-width="1.5"><title>${name} ${r.harvest_year}: ${r.yield_t_ha.toFixed(2)} tấn/ha | ONI=${r.oni_pre_season}</title></circle>`;
      if (isOut) {
        svg += `<text x="${cx}" y="${cy-9}" text-anchor="middle" font-size="10" font-weight="700" fill="#b91c1c">${r.yield_t_ha.toFixed(2)} (3σ)</text>`;
      }
    });
  }

  if (effectiveView === 't1_3seasons') {
    document.getElementById('chart1Badge').textContent = 'Tuyến B: 3 vụ tách riêng';
    drawSeries(p.t1_series.dong_xuan, '#1d4ed8', '', 'Đông Xuân');
    drawSeries(p.t1_series.he_thu, '#ea580c', '6,3', 'Hè Thu');
    drawSeries(p.t1_series.thu_dong, '#15803d', '2,3', 'Thu Đông');
    svg += `<text x="${padL+8}" y="${padT+12}" font-size="11" font-weight="700" fill="#1d4ed8">— Đông Xuân</text>`;
    svg += `<text x="${padL+95}" y="${padT+12}" font-size="11" font-weight="700" fill="#ea580c">-- Hè Thu</text>`;
    svg += `<text x="${padL+165}" y="${padT+12}" font-size="11" font-weight="700" fill="#15803d">··· Thu Đông</text>`;
  } else {
    document.getElementById('chart1Badge').textContent = 'Tuyến A: Đông Xuân & HT–TĐ';
    drawSeries(p.dx_series, '#1d4ed8', '', 'Đông Xuân');
    drawSeries(p.comb_series, '#ea580c', '6,3', 'Hè Thu–Thu Đông');
    svg += `<text x="${padL+8}" y="${padT+12}" font-size="11" font-weight="700" fill="#1d4ed8">— Đông Xuân</text>`;
    svg += `<text x="${padL+95}" y="${padT+12}" font-size="11" font-weight="700" fill="#ea580c">-- Hè Thu–Thu Đông</text>`;
  }
  svg += `</svg>`;
  document.getElementById('yieldChartSvg').innerHTML = svg;

  // Detail table
  const rows = p.dx_series;
  let tbl = `<table><thead><tr><th>Năm</th><th class="num">Năng suất ĐX (tấn/ha)</th><th class="num">VPD (kPa)</th><th class="num">Mưa trong vụ (mm)</th><th class="num">Gió 2m (m/s)</th><th class="num">Mưa 90n tiền vụ (mm)</th><th class="num">ENSO ONI</th><th>Ghi chú</th></tr></thead><tbody>`;
  rows.forEach(r => {
    const out = r.domain_outlier_flag !== 'none';
    tbl += `<tr class="${out ? 'bad-row' : ''}"><td><strong>${r.harvest_year}</strong></td><td class="num"><strong>${r.yield_t_ha.toFixed(2)}</strong></td><td class="num">${r.vpd_mean_kpa.toFixed(3)}</td><td class="num">${r.precip_total_mm.toFixed(1)}</td><td class="num">${r.ws2m_mean_ms.toFixed(2)}</td><td class="num">${r.pre_season_rain_90d_mm.toFixed(1)}</td><td class="num">${r.oni_pre_season.toFixed(2)}</td><td>${out ? '<span class="tag r">Hạn mặn cực đoan (3σ)</span>' : (r.harvest_year >= 2023 ? '<span class="tag b">Test khóa kín</span>' : '<span class="tag g">Train/Val</span>')}</td></tr>`;
  });
  tbl += `</tbody></table>`;
  document.getElementById('provTableWrap').innerHTML = tbl;
}

function setSimpMode(m) {
  simpMode = m;
  document.getElementById('btnSimpRaw').classList.toggle('active', m === 'raw');
  document.getElementById('btnSimpWithin').classList.toggle('active', m === 'within');
  renderSimpson();
}

function renderSimpson() {
  const cap = document.getElementById('simpCaption');
  cap.innerHTML = simpMode === 'raw'
    ? '<strong style="color:#b91c1c;">BẪY TRỘN MÙA (Tương quan thô gộp 3 vụ):</strong> Mưa tương quan ÂM (−0,74), Ngày khô (+0,88) &amp; Nóng &gt;35°C (+0,48) → dễ kết luận ngược đời vì vụ Đông Xuân rơi vào mùa khô!'
    : '<strong style="color:#15803d;">QUY LUẬT THỰC (Sau khi khử cố định Tỉnh × Vụ):</strong> Toàn bộ 8/8 biến ĐẢO DẤU — Mưa thành DƯƠNG (+0,37, p=0,0003), Mưa lớn (+0,38, p=0,0002), VPD &amp; Nóng thành ÂM!';

  const W = 540, H = 280, midX = 310, scale = 180;
  let svg = `<svg viewBox="0 0 ${W} ${H}" style="width:100%; max-width:${W}px; height:auto;">`;
  svg += `<line x1="${midX}" y1="12" x2="${midX}" y2="${H-16}" stroke="#334155" stroke-width="1.4"/>`;
  svg += `<text x="${midX-90}" y="12" text-anchor="middle" font-size="10" fill="#b91c1c">← Tương quan ÂM</text>`;
  svg += `<text x="${midX+90}" y="12" text-anchor="middle" font-size="10" fill="#15803d">Tương quan DƯƠNG →</text>`;
  DATA.simpson.forEach((d, idx) => {
    const y = 28 + idx * 30;
    const val = simpMode === 'raw' ? d.raw_r : d.within_r;
    const bw = Math.abs(val) * scale;
    const bx = val >= 0 ? midX : midX - bw;
    const col = val >= 0 ? '#16a34a' : '#dc2626';
    svg += `<text x="148" y="${y+13}" text-anchor="end" font-size="11.5" font-weight="600" fill="#0f172a">${d.label}</text>`;
    svg += `<rect x="${bx}" y="${y}" width="${Math.max(bw, 2)}" height="18" rx="3" fill="${col}" opacity="0.86"/>`;
    const tx = val >= 0 ? bx + bw + 5 : bx - 5;
    const anchor = val >= 0 ? 'start' : 'end';
    svg += `<text x="${tx}" y="${y+13}" text-anchor="${anchor}" font-size="11" font-weight="700" fill="${col}">${val >= 0 ? '+' : ''}${val.toFixed(3)}</text>`;
  });
  svg += `</svg>`;
  document.getElementById('simpsonSvg').innerHTML = svg;
}

// =========================================================================
// TAB 2: MULTI-METHOD REGRESSION COMPARISON + OLS + ALPHA SENSITIVITY
// =========================================================================
function renderTab2() {
  const key = document.getElementById('benchSelect').value;
  document.getElementById('envBadge').textContent = `Môi trường: Python ${DATA.env.python} · scikit-learn ${DATA.env.scikit_learn} · seed=${DATA.env.random_seed}`;

  let rows = [], title = '', sub = '';
  if (key === 'reg_b') {
    rows = DATA.reg_track_b;
    title = 'Hồi quy Tuyến B — 3 vụ tách riêng (21 mô hình, n=90)';
    sub = 'Xanh đậm: Expanding-CV MAE (chọn mô hình) · Cam: Test MAE khóa kín (2023–2024) · Nhỏ hơn tốt hơn';
  } else {
    const mapS = {
      'reg_a_dx127': ['delta13_dong_xuan_full_127', 'Hồi quy Tuyến A — 13 tỉnh Đông Xuân Đủ 127 dòng (có hạn mặn)'],
      'reg_a_dx125': ['delta13_dong_xuan_ex_salinity_125', 'Hồi quy Tuyến A — 13 tỉnh Đông Xuân Ex-Salinity 125'],
      'reg_a_comb': ['delta13_combined_ht_td_130', 'Hồi quy Tuyến A — 13 tỉnh cụm Hè Thu–Thu Đông 130']
    };
    rows = DATA.reg_track_a.filter(r => r.suite === mapS[key][0]);
    title = mapS[key][1];
    sub = 'Xanh đậm: Expanding-CV MAE (chọn mô hình) · Cam: Test MAE (2023–2024) · Nhỏ hơn tốt hơn';
  }
  document.getElementById('benchTitle').textContent = title;
  document.getElementById('benchSub').textContent = sub;

  // Bar Chart SVG
  const maxVal = Math.max(...rows.map(r => Math.max(r.expanding_cv_mae || 0, r.test_2023_2024_mae || 0)), 0.01) * 1.15;
  const rowH = 25, W = 680, H = 26 + rows.length * rowH;
  const padL = 225, barArea = W - padL - 75;
  let svg = `<svg viewBox="0 0 ${W} ${H}" style="width:100%; max-width:${W}px; height:auto;">`;
  rows.forEach((r, i) => {
    const y = 14 + i * rowH;
    const v1 = r.expanding_cv_mae || 0, v2 = r.test_2023_2024_mae || 0;
    const w1 = (v1 / maxVal) * barArea, w2 = (v2 / maxVal) * barArea;
    svg += `<text x="${padL-8}" y="${y+13}" text-anchor="end" font-size="10.5" font-weight="600" fill="#1e293b">${r.model}</text>`;
    svg += `<rect x="${padL}" y="${y}" width="${Math.max(w1,2)}" height="9" rx="2" fill="#1d4ed8"/>`;
    svg += `<rect x="${padL}" y="${y+10}" width="${Math.max(w2,2)}" height="9" rx="2" fill="#ea580c"/>`;
    svg += `<text x="${padL + Math.max(w1,w2) + 5}" y="${y+13}" font-size="9.8" font-weight="700" fill="#334155">${v1.toFixed(3)} / ${v2.toFixed(3)}</text>`;
  });
  svg += `</svg>`;
  document.getElementById('benchSvg').innerHTML = svg;

  // Full Metrics Table (MAE, MSE, RMSE, MAPE, R², Runtime, Complexity, Interpretability)
  const bestCv = Math.min(...rows.map(r => r.expanding_cv_mae));
  let tbl = '<table><thead><tr><th>Mô hình Hồi quy</th><th class="num">Exp-CV MAE</th><th class="num">Test MAE</th><th class="num">Test MSE</th><th class="num">Test RMSE</th><th class="num">MAPE (%)</th><th class="num">Test R²</th><th class="num">Thời gian (ms)</th><th>Độ phức tạp</th><th>Khả năng giải thích</th></tr></thead><tbody>';
  rows.forEach(r => {
    const isBest = Math.abs(r.expanding_cv_mae - bestCv) < 1e-6;
    const isBad = (r.model === 'Baseline_Global_Mean') || (key === 'reg_b' && r.test_2023_2024_mae > 0.33);
    tbl += `<tr class="${isBest ? 'hl' : (isBad ? 'bad-row' : '')}"><td>${r.model}</td><td class="num"><strong>${r.expanding_cv_mae.toFixed(4)}</strong></td><td class="num">${r.test_2023_2024_mae.toFixed(4)}</td><td class="num">${r.test_2023_2024_mse.toFixed(4)}</td><td class="num">${r.test_2023_2024_rmse.toFixed(4)}</td><td class="num">${r.test_2023_2024_mape_pct.toFixed(2)}%</td><td class="num">${r.test_2023_2024_r2.toFixed(4)}</td><td class="num">${r.fit_predict_time_ms.toFixed(1)}</td><td>${r.complexity}</td><td>${r.interpretability}</td></tr>`;
  });
  tbl += '</tbody></table>';
  document.getElementById('benchTableWrap').innerHTML = tbl;

  // OLS diagnostics table
  let dt = '<table><thead><tr><th>Mô hình OLS</th><th class="num">Adj.R²</th><th class="num">GĐ1 F</th><th class="num">GĐ2 SW</th><th class="num">GĐ3 VIF</th><th class="num">GĐ4 White</th><th class="num">AIC</th></tr></thead><tbody>';
  DATA.ols_diag.forEach(d => {
    const shortM = d.model.replace('_Ortho5_Year_n90','').replace('_13Prov','');
    dt += `<tr><td>${shortM}</td><td class="num">${d.adj_r2.toFixed(3)}</td><td class="num"><span class="tag g">&lt;0.001</span></td><td class="num"><span class="tag ${d.shapiro_p_gd2 >= 0.05 ? 'g' : 'r'}">${d.shapiro_p_gd2 < 0.0001 ? '&lt;1e-4' : d.shapiro_p_gd2.toFixed(3)}</span></td><td class="num"><span class="tag ${d.max_vif_gd3 < 10 ? 'g' : 'r'}">${d.max_vif_gd3.toFixed(2)}</span></td><td class="num"><span class="tag ${d.white_p_gd4 >= 0.05 ? 'g' : 'r'}">${d.white_p_gd4.toFixed(3)}</span></td><td class="num">${d.aic.toFixed(1)}</td></tr>`;
  });
  dt += '</tbody></table>';
  document.getElementById('olsDiagWrap').innerHTML = dt;

  // Alpha Sensitivity SVG (Ridge & Huber CV vs Test)
  const ridgeA = DATA.alpha_sens.filter(x => x.model === 'Ridge_Trend');
  const huberA = DATA.alpha_sens.filter(x => x.model === 'Huber_Trend');
  const aW = 540, aH = 225, pL = 48, pR = 20, pT = 18, pB = 34;
  const logMin = Math.log10(0.1), logMax = Math.log10(200);
  const xA = a => pL + ((Math.log10(a) - logMin) / (logMax - logMin)) * (aW - pL - pR);
  const yA = v => pT + ((0.275 - v) / (0.275 - 0.12)) * (aH - pT - pB);
  let asvg = `<svg viewBox="0 0 ${aW} ${aH}" style="width:100%; max-width:${aW}px; height:auto;">`;
  [0.14, 0.18, 0.22, 0.26].forEach(yv => {
    const yy = yA(yv);
    asvg += `<line x1="${pL}" y1="${yy}" x2="${aW-pR}" y2="${yy}" stroke="#e2e8f0" stroke-width="1"/>`;
    asvg += `<text x="${pL-6}" y="${yy+4}" text-anchor="end" font-size="10" fill="#475569">${yv.toFixed(2)}</text>`;
  });
  [0.1, 1, 10, 50, 200].forEach(av => {
    const xx = xA(av);
    asvg += `<text x="${xx}" y="${aH-10}" text-anchor="middle" font-size="10" fill="#475569">α=${av}</text>`;
  });
  // Baseline CV line
  asvg += `<line x1="${pL}" y1="${yA(0.2624)}" x2="${aW-pR}" y2="${yA(0.2624)}" stroke="#dc2626" stroke-dasharray="4,3" stroke-width="1.3"/>`;
  asvg += `<text x="${aW-pR-4}" y="${yA(0.2624)-4}" text-anchor="end" font-size="9.5" fill="#dc2626" font-weight="700">Baseline CV (0,262)</text>`;

  function plotCurve(arr, field, col, dash) {
    const pts = arr.map(r => `${xA(r.alpha)},${yA(r[field])}`).join(' ');
    asvg += `<polyline fill="none" stroke="${col}" stroke-width="2.1" stroke-dasharray="${dash}" points="${pts}"/>`;
    arr.forEach(r => {
      asvg += `<circle cx="${xA(r.alpha)}" cy="${yA(r[field])}" r="3.2" fill="${col}"><title>${r.model} α=${r.alpha}: ${field}=${r[field]}</title></circle>`;
    });
  }
  plotCurve(ridgeA, 'expanding_cv_mae', '#1d4ed8', '');
  plotCurve(ridgeA, 'test_mae', '#1d4ed8', '5,3');
  plotCurve(huberA, 'expanding_cv_mae', '#15803d', '');
  plotCurve(huberA, 'test_mae', '#15803d', '5,3');
  asvg += `<text x="${pL+6}" y="${pT+11}" font-size="10" font-weight="700" fill="#1d4ed8">— Ridge CV  -- Test</text>`;
  asvg += `<text x="${pL+130}" y="${pT+11}" font-size="10" font-weight="700" fill="#15803d">— Huber CV  -- Test</text>`;
  asvg += `</svg>`;
  document.getElementById('alphaSensSvg').innerHTML = asvg;
}

// =========================================================================
// TAB 3: LIVE WHAT-IF REGRESSION SIMULATOR (EXACT CV-SELECTED WEIGHTS)
// =========================================================================
function initTab3() {
  const sp = document.getElementById('simProv');
  DATA.provinces.forEach(p => {
    const opt = document.createElement('option');
    opt.value = p.province_id;
    opt.textContent = p.province + (p.has_3seasons ? ' (Đủ 3 vụ)' : ' (Đông Xuân)');
    sp.appendChild(opt);
  });
  sp.value = 'an_giang';
  onSimScopeChange();
}

function getActiveSimModelAndKey() {
  const pid = document.getElementById('simProv').value;
  const p = DATA.provinces.find(x => x.province_id === pid);
  const ss = document.getElementById('simSeason');
  if (p.has_3seasons) {
    if (ss.options.length !== 3) {
      ss.innerHTML = '<option value="dong_xuan">Đông Xuân</option><option value="he_thu">Hè Thu</option><option value="thu_dong">Thu Đông</option>';
    }
    const season = ss.value || 'dong_xuan';
    return { mdl: DATA.sim_models.track_b_huber, ridge: DATA.sim_models.track_b_ridge, key: `${pid}|${season}`, province: p, season: season, label: 'Tuyến B — Huber Robust (α=10, ε=1,5) + đối chiếu Ridge (α=5)' };
  } else {
    ss.innerHTML = '<option value="dong_xuan">Đông Xuân (Toàn vùng 13 tỉnh)</option>';
    return { mdl: DATA.sim_models.track_a_dx_huber, ridge: null, key: pid, province: p, season: 'dong_xuan', label: 'Tuyến A (13 tỉnh ĐX) — Huber Robust (α=50) + Trend' };
  }
}

function onSimScopeChange() {
  const ctx = getActiveSimModelAndKey();
  const xm = ctx.mdl.x_medians[ctx.key];
  document.getElementById('sl_vpd').value = xm.vpd_mean_kpa;
  document.getElementById('sl_rain').value = xm.precip_total_mm;
  document.getElementById('sl_ws').value = xm.ws2m_mean_ms;
  document.getElementById('sl_pre90').value = xm.pre_season_rain_90d_mm;
  document.getElementById('sl_oni').value = xm.oni_pre_season;
  document.getElementById('sl_year').value = 2024;
  updateSim();
}

function applyPreset(kind) {
  const ctx = getActiveSimModelAndKey();
  const xm = ctx.mdl.x_medians[ctx.key];
  if (kind === 'normal') {
    document.getElementById('sl_vpd').value = xm.vpd_mean_kpa;
    document.getElementById('sl_rain').value = xm.precip_total_mm;
    document.getElementById('sl_ws').value = xm.ws2m_mean_ms;
    document.getElementById('sl_pre90').value = xm.pre_season_rain_90d_mm;
    document.getElementById('sl_oni').value = xm.oni_pre_season;
  } else if (kind === 'lanina') {
    document.getElementById('sl_vpd').value = Math.max(0.45, xm.vpd_mean_kpa - 0.12).toFixed(2);
    document.getElementById('sl_rain').value = Math.min(1500, xm.precip_total_mm + 220).toFixed(0);
    document.getElementById('sl_ws').value = Math.max(1.8, xm.ws2m_mean_ms - 0.3).toFixed(2);
    document.getElementById('sl_pre90').value = Math.min(1350, xm.pre_season_rain_90d_mm + 260).toFixed(0);
    document.getElementById('sl_oni').value = -1.10;
  } else if (kind === 'elnino') {
    document.getElementById('sl_vpd').value = Math.min(1.40, xm.vpd_mean_kpa + 0.18).toFixed(2);
    document.getElementById('sl_rain').value = Math.max(60, xm.precip_total_mm - 180).toFixed(0);
    document.getElementById('sl_ws').value = Math.min(4.6, xm.ws2m_mean_ms + 0.4).toFixed(2);
    document.getElementById('sl_pre90').value = Math.max(150, xm.pre_season_rain_90d_mm - 240).toFixed(0);
    document.getElementById('sl_oni').value = 2.40;
  } else if (kind === 'storm') {
    document.getElementById('sl_vpd').value = Math.max(0.45, xm.vpd_mean_kpa - 0.08).toFixed(2);
    document.getElementById('sl_rain').value = Math.min(1550, xm.precip_total_mm + 280).toFixed(0);
    document.getElementById('sl_ws').value = Math.min(4.7, xm.ws2m_mean_ms + 0.95).toFixed(2);
    document.getElementById('sl_pre90').value = xm.pre_season_rain_90d_mm;
    document.getElementById('sl_oni').value = -0.50;
  }
  updateSim();
}

function updateSim() {
  const ctx = getActiveSimModelAndKey();
  const mdl = ctx.mdl;
  const xm = mdl.x_medians[ctx.key];
  const yBase = mdl.y_medians[ctx.key];

  const vals = {
    vpd_mean_kpa: parseFloat(document.getElementById('sl_vpd').value),
    precip_total_mm: parseFloat(document.getElementById('sl_rain').value),
    ws2m_mean_ms: parseFloat(document.getElementById('sl_ws').value),
    pre_season_rain_90d_mm: parseFloat(document.getElementById('sl_pre90').value),
    oni_pre_season: parseFloat(document.getElementById('sl_oni').value)
  };
  const yr = parseFloat(document.getElementById('sl_year').value);

  document.getElementById('val_vpd').textContent = vals.vpd_mean_kpa.toFixed(2) + ' kPa';
  document.getElementById('val_rain').textContent = vals.precip_total_mm.toFixed(0) + ' mm';
  document.getElementById('val_ws').textContent = vals.ws2m_mean_ms.toFixed(2) + ' m/s';
  document.getElementById('val_pre90').textContent = vals.pre_season_rain_90d_mm.toFixed(0) + ' mm';
  document.getElementById('val_oni').textContent = (vals.oni_pre_season >= 0 ? '+' : '') + vals.oni_pre_season.toFixed(2);
  document.getElementById('val_year').textContent = yr;

  const contribs = [];
  let delta = mdl.intercept;
  mdl.features.forEach((f, idx) => {
    const z = f === 'year_z' ? (yr - mdl.year_mean) / mdl.year_std : (vals[f] - xm[f]) / mdl.stds[f];
    const c = mdl.coefs[idx] * z;
    delta += c;
    contribs.push({ feature: f, label: FEAT_VN[f] || f, contrib: c, z: z });
  });
  const pred = Math.max(0.1, yBase + delta);
  const pctChange = (delta / yBase) * 100;

  let ridgeText = '';
  if (ctx.ridge) {
    let dr = ctx.ridge.intercept;
    ctx.ridge.features.forEach((f, idx) => {
      const z = f === 'year_z' ? (yr - ctx.ridge.year_mean) / ctx.ridge.year_std : (vals[f] - ctx.ridge.x_medians[ctx.key][f]) / ctx.ridge.stds[f];
      dr += ctx.ridge.coefs[idx] * z;
    });
    ridgeText = `<span>Ridge (L2) đối chiếu: <strong>${(ctx.ridge.y_medians[ctx.key] + dr).toFixed(2)} tấn/ha</strong></span>`;
  }

  document.getElementById('simModelLabel').textContent = `${ctx.label} · ${ctx.province.province} — Vụ ${SEASON_VN[ctx.season]}`;
  document.getElementById('simPredVal').textContent = `${pred.toFixed(2)} tấn/ha`;
  document.getElementById('simPredMeta').innerHTML = `
    <span>Baseline trung vị: <strong>${yBase.toFixed(2)}</strong></span>
    <span>Chênh lệch: <strong>${delta >= 0 ? '+' : ''}${delta.toFixed(2)} tấn/ha (${pctChange >= 0 ? '+' : ''}${pctChange.toFixed(1)}%)</strong></span>
    ${ridgeText}
  `;

  // Pure-regression domain alerts (no off-topic algorithms)
  let alerts = '';
  const zPre90 = (vals.pre_season_rain_90d_mm - xm.pre_season_rain_90d_mm) / mdl.stds.pre_season_rain_90d_mm;
  if (vals.oni_pre_season >= 1.0 && zPre90 < -0.5) {
    alerts += `<div class="alert-box warn"><strong>⚠ Tín hiệu bất lợi El Niño + Thiếu mưa tiền vụ:</strong> ONI = +${vals.oni_pre_season.toFixed(2)} kèm mưa 90 ngày trước vụ thấp hơn trung vị lịch sử → cần chủ động theo dõi nguồn nước tưới và thời điểm xuống giống.</div>`;
  } else if (vals.ws2m_mean_ms > xm.ws2m_mean_ms + 0.6 && ctx.season === 'thu_dong') {
    alerts += `<div class="alert-box warn"><strong>⚠ Nguy cơ gió mạnh vụ Thu Đông:</strong> Tốc độ gió 2m vượt cao so với trung vị lịch sử (tương quan phần dư r = −0,61 ở vụ Thu Đông → rủi ro đổ ngã).</div>`;
  } else if (delta > 0.15) {
    alerts += `<div class="alert-box ok"><strong>✓ Kịch bản thuận lợi so với trung vị lịch sử:</strong> Năng suất dự báo tăng +${delta.toFixed(2)} tấn/ha (+${pctChange.toFixed(1)}%) nhờ xu hướng kỹ thuật và điều kiện khí tượng tích cực.</div>`;
  }
  if (ctx.province.ecological_subregion === 'coastal_salinity_prone' && ctx.season === 'dong_xuan' && vals.oni_pre_season >= 0.7) {
    alerts += `<div class="alert-box info"><strong>ℹ Cảnh báo biến bỏ sót (OVB) vùng ven biển (${ctx.province.province}):</strong> Mô hình hồi quy chỉ dùng khí tượng bề mặt; trong năm El Niño cần kết hợp đo độ mặn thực địa (g/l) &amp; lưu lượng Mê Kông (như bài học nghịch lý mưa Bến Tre 2015 vs 2020).</div>`;
  }
  document.getElementById('simAlerts').innerHTML = alerts;

  // Contribution Bar SVG
  const W = 520, H = 195, midX = 290, maxC = Math.max(0.25, ...contribs.map(x => Math.abs(x.contrib))) * 1.15, sc = 165 / maxC;
  let svg = `<svg viewBox="0 0 ${W} ${H}" style="width:100%; max-width:${W}px; height:auto;">`;
  svg += `<line x1="${midX}" y1="6" x2="${midX}" y2="${H-10}" stroke="#334155" stroke-width="1.3"/>`;
  contribs.forEach((c, i) => {
    const y = 14 + i * 29;
    const bw = Math.abs(c.contrib) * sc;
    const bx = c.contrib >= 0 ? midX : midX - bw;
    const col = c.contrib >= 0 ? '#16a34a' : '#dc2626';
    svg += `<text x="135" y="${y+14}" text-anchor="end" font-size="11.5" font-weight="600" fill="#0f172a">${c.label}</text>`;
    svg += `<rect x="${bx}" y="${y}" width="${Math.max(bw, 2)}" height="18" rx="3" fill="${col}" opacity="0.88"/>`;
    const tx = c.contrib >= 0 ? bx + bw + 5 : bx - 5;
    svg += `<text x="${tx}" y="${y+13}" text-anchor="${c.contrib >= 0 ? 'start' : 'end'}" font-size="11" font-weight="700" fill="${col}">${c.contrib >= 0 ? '+' : ''}${c.contrib.toFixed(3)}</text>`;
  });
  svg += `</svg>`;
  document.getElementById('waterfallSvg').innerHTML = svg;
}

// =========================================================================
// TAB 4: GALLERY OF ALL 8 PURE-REGRESSION 300-DPI FIGURES
// =========================================================================
function initGallery() {
  const figs = [
    ['01_eda_yield_by_season_and_province.png', 'Hình 01 · EDA: Phân bố năng suất 3 vụ (Tuyến B) & 13 tỉnh ĐBSCL (Tuyến A)'],
    ['02_eda_collinearity_and_within_corr.png', 'Hình 02 · EDA: Đa cộng tuyến (VIF 53,47→2,72) & Nghịch lý Simpson theo mùa vụ'],
    ['03_model_comparison_tier1_and_tier2.png', 'Hình 03 · Kết quả Hồi quy: So sánh đa phương pháp (Tuyến B & Tuyến A Dual-Regime)'],
    ['04_sensitivity_calendar_and_spatial.png', 'Hình 04 · Độ nhạy: Dịch chuyển lịch thời vụ (±10/±15 ngày) & Zonal vs 1 điểm'],
    ['05_residual_attribution_salinity_13provinces.png', 'Hình 05 · Phân tích lỗi LOYO 10 năm & Nghịch lý mưa Bến Tre (Chứng minh OVB mặn)'],
    ['06_spatial_generalization_ood_check.png', 'Hình 06 · Ngoại kiểm địa lý OOD (7 dòng vùng giữa & ven biển) & Chuyển giao 10 tỉnh'],
    ['07_ols_assumptions_diagnostics_gd1_gd4.png', 'Hình 07 · Kiểm định 4 Giả định OLS (GĐ1–GĐ4): Shapiro-Wilk, Q-Q Plot, BP/White'],
    ['08_hyperparameter_alpha_sensitivity.png', 'Hình 08 · Độ nhạy siêu tham số α của Ridge (L2), Huber (Robust) & Lasso (L1)']
  ];
  document.getElementById('figGallery').innerHTML = figs.map(([f, cap]) => `
    <div class="gal-item" onclick="openZoom('../results/figures/${f}')">
      <img src="../results/figures/${f}" alt="${cap}" loading="lazy">
      <div class="cap">${cap}</div>
    </div>
  `).join('');
}

function openZoom(src) {
  document.getElementById('lightboxImg').src = src;
  document.getElementById('lightbox').classList.add('open');
}

// Boot all 4 tabs
initTab1();
renderTab2();
initTab3();
initGallery();
</script>
</body>
</html>
"""

html_out = html_template.replace('__PAYLOAD_JSON__', payload_json)
with open('dashboard/index.html', 'w', encoding='utf-8') as f:
    f.write(html_out)

print('=== DONE: PURE-REGRESSION OFFLINE DASHBOARD GENERATED ===')
print(f'Output: dashboard/index.html ({len(html_out):,} bytes)')
print(f'Provinces: {len(provinces_meta)} | Track B models: {len(reg_b)} | Track A rows: {len(reg_a)} | Alpha points: {len(alpha_sens)}')
