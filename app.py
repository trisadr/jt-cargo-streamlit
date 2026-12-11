from __future__ import annotations

from pathlib import Path
import io

import pandas as pd
import streamlit as st

from knapsack_core import solve_knapsack


# -----------------------------------------------------------------------------
# Konfigurasi halaman dan gaya
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="J&T Cargo | Optimasi Muatan",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
      :root {
        --white:  #F5F5F5;
        --cream:  #DAD7CD;
        --beige:  #A3B18A;
        --leaf:   #588157;
        --moss:   #3A5A40;
        --ink:    #2a3f2f;
        --muted:  #6f7b6d;
        --line:   #E3E1D8;
        --tint:   #EEF1E9;
        --page:   #FCFCFA;
      }
      html, body, [class*="css"] { font-family: 'Plus Jakarta Sans', sans-serif; color: var(--ink); }
      .stApp { background: var(--page); }
      header[data-testid="stHeader"] { background: transparent; }
      .block-container { padding-top: 2.6rem; padding-bottom: 2.5rem; max-width: 1200px; }
      h1, h2, h3, h4 { font-family: 'Plus Jakarta Sans', sans-serif; letter-spacing: -0.02em; color: var(--moss); }
      h3 { font-weight: 700; }
      h4 { font-weight: 600; }

      /* Header: gradasi moss ke leaf, teks putih */
      .hero {
        padding: 1.9rem 2.1rem; border-radius: 18px; margin-bottom: 1.5rem;
        background: linear-gradient(120deg, var(--moss) 0%, #4a7050 60%, var(--leaf) 100%);
        border-bottom: 4px solid var(--beige);
      }
      .hero h1 { color: var(--white); margin: .25rem 0 .4rem 0; font-size: 1.95rem; font-weight: 800; }
      .hero p { color: #e4eadb; margin: 0; font-size: .98rem; max-width: 680px; }
      .eyebrow { color: #cdd8b9; font-size: .72rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; }

      .section-kicker { color: var(--muted); font-weight: 700; font-size: .75rem; letter-spacing: .1em; text-transform: uppercase; }
      .info-card { border: 1px solid var(--line); border-radius: 12px; padding: 1rem 1.1rem; background: #ffffff; height: 100%; }
      .info-card .label { color: var(--muted); font-size: .77rem; margin-bottom: .3rem; }
      .info-card .value { font-size: 1.38rem; font-weight: 800; letter-spacing: -.03em; }
      .small-muted { color: var(--muted); font-size: .83rem; }
      .success-note { border-left: 4px solid var(--leaf); padding: .8rem 1.05rem; background: var(--tint); border-radius: 0 10px 10px 0; color: var(--ink); }
      .warning-note { border-left: 4px solid var(--beige); padding: .8rem 1.05rem; background: var(--tint); border-radius: 0 10px 10px 0; }

      /* Kartu metrik */
      div[data-testid="stMetric"] {
        background: #ffffff; border: 1px solid var(--line);
        padding: .9rem 1.05rem; border-radius: 12px;
      }
      div[data-testid="stMetricLabel"] p { font-size: .8rem; color: var(--muted); font-weight: 500; }
      div[data-testid="stMetricValue"] { color: var(--moss); font-weight: 700; }

      /* Tab */
      div[data-baseweb="tab-list"] { gap: .25rem; background: transparent; border-bottom: 1px solid var(--line); padding: 0; }
      button[data-baseweb="tab"] { padding: .55rem 1rem; height: auto; color: var(--muted); font-weight: 500; background: transparent; border-radius: 0; }
      button[data-baseweb="tab"]:hover { color: var(--moss); background: transparent; }
      button[data-baseweb="tab"][aria-selected="true"] { color: var(--moss); font-weight: 700; }
      button[data-baseweb="tab"][aria-selected="true"] p { color: var(--moss); }
      div[data-baseweb="tab-highlight"] { background-color: var(--leaf) !important; height: 3px !important; }
      div[data-baseweb="tab-border"] { display: none; }

      /* Tombol */
      .stButton > button, .stDownloadButton > button { border-radius: 10px; font-weight: 600; min-height: 2.6rem; border: 1px solid var(--cream); background: #ffffff; color: var(--moss); box-shadow: none; }
      .stButton > button:hover, .stDownloadButton > button:hover { border-color: var(--leaf); color: var(--moss); background: var(--tint); }
      .stDownloadButton > button[kind="primary"], .stButton > button[kind="primary"] {
        background: var(--moss); color: #ffffff; border: 1px solid var(--moss); box-shadow: none;
      }
      .stDownloadButton > button[kind="primary"]:hover, .stButton > button[kind="primary"]:hover { background: var(--leaf); border-color: var(--leaf); color: #ffffff; }

      /* Sidebar */
      [data-testid="stSidebar"] { background: var(--white); border-right: 1px solid var(--cream); }
      .brand { font-weight: 800; font-size: 1.3rem; color: var(--moss); letter-spacing: -.02em; }
      .brand span { color: var(--leaf); }

      /* Tabel, progress, alert */
      div[data-testid="stDataFrame"] { border: 1px solid var(--line); border-radius: 12px; overflow: hidden; }
      div[data-testid="stProgress"] > div > div > div > div { background: var(--leaf); }
      div[data-testid="stAlert"] { border-radius: 12px; }
      hr { border-color: var(--line); }

      /* Sidebar: jarak rapat dan terstruktur */
      [data-testid="stSidebarHeader"] { height: 1.2rem; padding: 0; }
      [data-testid="stSidebarUserContent"] { padding: .6rem 1.2rem 1.5rem 1.2rem; }
      [data-testid="stSidebar"] [data-testid="stVerticalBlock"] { gap: .7rem; }
      [data-testid="stSidebar"] hr { margin: .3rem 0; border-color: var(--cream); }
      [data-testid="stSidebar"] [data-testid="stCaptionContainer"] { color: var(--muted); font-size: .82rem; line-height: 1.5; }
      [data-testid="stSidebar"] label p { font-weight: 600; font-size: .86rem; }
      [data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"] {
        background: #ffffff; border: 1px solid var(--cream); border-radius: 10px;
        padding: .5rem .75rem; margin-bottom: .35rem; width: 100%;
      }
      [data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"] p { font-weight: 500; }
      [data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"]:hover { border-color: var(--beige); }
      [data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) { border-color: var(--leaf); background: var(--tint); }
      [data-testid="stSidebar"] [data-testid="stNumberInput"] input { background: #ffffff; }
      [data-testid="stSidebar"] [data-testid="stNumberInput"] > div > div { border-radius: 10px; border: 1px solid var(--cream); background: #ffffff; }
      [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] strong { font-size: .8rem; letter-spacing: .08em; text-transform: uppercase; color: var(--moss); }

      .footer { color: var(--muted); font-size: .76rem; padding-top: 1.2rem; border-top: 1px solid var(--line); margin-top: 2rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

BASE_DIR = Path(__file__).resolve().parent
PAPER_DATA_PATH = BASE_DIR / "data" / "data_1_juli_2025.csv"
PAPER_CAPACITY = 700
PAPER_PROFIT = 3_038_850
PAPER_WEIGHT = 700
PAPER_SELECTED_IDS = set(range(1, 11)) | set(range(13, 35))


@st.cache_data(show_spinner=False)
def load_paper_data() -> pd.DataFrame:
    df = pd.read_csv(PAPER_DATA_PATH)
    return normalize_dataset(df)


def normalize_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """Validate and normalize uploaded or bundled CSV data."""
    if df is None or df.empty:
        raise ValueError("Dataset kosong. Masukkan setidaknya satu barang.")

    normalized_columns = {str(col).strip().lower().replace(" ", "_"): col for col in df.columns}
    required = ["no", "berat", "profit"]
    missing = [col for col in required if col not in normalized_columns]
    if missing:
        raise ValueError(
            "Kolom wajib belum lengkap: " + ", ".join(missing)
            + ". Gunakan format: no, tujuan, berat, profit."
        )

    no_col = normalized_columns["no"]
    weight_col = normalized_columns["berat"]
    profit_col = normalized_columns["profit"]
    tujuan_col = normalized_columns.get("tujuan")

    out = pd.DataFrame()
    out["no"] = pd.to_numeric(df[no_col], errors="coerce")
    out["berat"] = pd.to_numeric(df[weight_col], errors="coerce")
    out["profit"] = pd.to_numeric(df[profit_col], errors="coerce")
    out["tujuan"] = df[tujuan_col].fillna("").astype(str) if tujuan_col else "-"

    if out[["no", "berat", "profit"]].isna().any().any():
        raise ValueError("Kolom no, berat, dan profit harus berisi angka yang valid.")

    for col in ["no", "berat", "profit"]:
        if (out[col] % 1 != 0).any():
            raise ValueError(f"Kolom {col} harus berupa bilangan bulat.")
        out[col] = out[col].astype(int)

    if (out["berat"] <= 0).any():
        raise ValueError("Berat setiap barang harus lebih besar dari 0 kg.")
    if (out["profit"] < 0).any():
        raise ValueError("Keuntungan tidak boleh negatif.")
    if out["no"].duplicated().any():
        raise ValueError("Nomor barang harus unik agar hasil mudah ditelusuri.")
    if len(out) > 500:
        raise ValueError("Maksimal 500 barang per proses untuk menjaga performa aplikasi.")

    return out[["no", "tujuan", "berat", "profit"]].sort_values("no").reset_index(drop=True)


def to_items(df: pd.DataFrame) -> list[dict]:
    return df.to_dict(orient="records")


def format_rupiah(value: int) -> str:
    return f"Rp{int(value):,}".replace(",", ".")


def make_result_csv(result: dict) -> bytes:
    export_df = pd.DataFrame(result["all_results"])
    export_df = export_df[["no", "tujuan", "berat", "profit", "status", "keputusan"]]
    export_df = export_df.rename(columns={
        "no": "nomor_barang",
        "tujuan": "tujuan_pengiriman",
        "berat": "berat_kg",
        "profit": "keuntungan_rupiah",
        "status": "status_pengiriman",
        "keputusan": "variabel_keputusan_x",
    })
    return export_df.to_csv(index=False).encode("utf-8-sig")


def render_result_summary(result: dict) -> None:
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Keuntungan maksimum", format_rupiah(result["max_profit"]))
    c2.metric("Berat terpilih", f'{result["total_weight"]:,} kg'.replace(",", "."))
    c3.metric("Barang terpilih", f'{len(result["selected"])} barang')
    c4.metric("Kapasitas tersisa", f'{result["unused_capacity"]:,} kg'.replace(",", "."))


# -----------------------------------------------------------------------------
# Sidebar: sumber data dan parameter
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown('<div class="brand">J&T <span>Cargo</span></div>', unsafe_allow_html=True)
    st.caption("Aplikasi optimasi pemilihan barang")
    st.divider()
    data_mode = st.radio(
        "Sumber dataset",
        ["Data paper (1 Juli 2025)", "Upload CSV (data uji)"],
        index=0,
        help="Data paper adalah dataset penelitian asli. Upload CSV digunakan hanya untuk pengujian tambahan.",
    )

    uploaded_file = None
    if data_mode == "Upload CSV (data uji)":
        uploaded_file = st.file_uploader("Unggah dataset CSV", type=["csv"])
        st.caption("Kolom wajib: no, berat, profit. Kolom tujuan bersifat opsional.")
        st.download_button(
            "Unduh template CSV",
            data=b"no,tujuan,berat,profit\n",
            file_name="template_dataset_knapsack.csv",
            mime="text/csv",
            use_container_width=True,
        )

    st.divider()
    capacity = st.number_input(
        "Kapasitas kendaraan (kg)",
        min_value=1,
        max_value=10000,
        value=PAPER_CAPACITY,
        step=1,
        help="Untuk replikasi paper, gunakan kapasitas 700 kg.",
    )
    st.caption("Metode utama: 0/1 Knapsack – Forward Recursive Dynamic Programming")
    st.divider()
    st.markdown("**Navigasi**")
    st.caption("Gunakan tab pada halaman utama untuk melihat ringkasan, dataset, hasil optimasi, dan validasi paper.")


# -----------------------------------------------------------------------------
# Muat sumber data
# -----------------------------------------------------------------------------
source_is_paper = data_mode == "Data paper (1 Juli 2025)"
try:
    if source_is_paper:
        dataset = load_paper_data()
        source_description = "Dataset asli Tabel 1 pada paper, tanggal 1 Juli 2025."
    elif uploaded_file is not None:
        raw_df = pd.read_csv(uploaded_file)
        dataset = normalize_dataset(raw_df)
        source_description = "Dataset uji yang diunggah pengguna; bukan data asli dari paper."
    else:
        dataset = None
        source_description = "Belum ada dataset yang diunggah."
except Exception as exc:
    dataset = None
    source_description = "Dataset tidak dapat dibaca."
    st.error(f"Dataset tidak valid: {exc}")


# -----------------------------------------------------------------------------
# Header
# -----------------------------------------------------------------------------
st.markdown(
    """
    <div class="hero">
      <div class="eyebrow">Operations Research · 0/1 Knapsack</div>
      <h1>Optimasi Muatan Pengiriman</h1>
      <p>Menentukan kombinasi barang dengan keuntungan maksimum tanpa melampaui kapasitas kendaraan.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

if dataset is None:
    st.info("Pilih dataset paper atau unggah file CSV untuk mulai menjalankan optimasi.")
    st.stop()

items = to_items(dataset)
if capacity > 10000:
    st.error("Kapasitas terlalu besar.")
    st.stop()

try:
    with st.spinner("Menghitung kombinasi optimal menggunakan Dynamic Programming..."):
        result = solve_knapsack(items, int(capacity))
except Exception as exc:
    st.error(f"Proses optimasi gagal: {exc}")
    st.stop()

is_paper_validation = source_is_paper and int(capacity) == PAPER_CAPACITY

# -----------------------------------------------------------------------------
# Tabs
# -----------------------------------------------------------------------------
tab_overview, tab_data, tab_optimization, tab_validation, tab_method = st.tabs(
    ["Ringkasan", "Dataset", "Hasil Optimasi", "Validasi Paper", "Metode"]
)

with tab_overview:
    st.markdown("### Ringkasan project")
    st.markdown(
        f'<div class="success-note"><b>Sumber data:</b> {source_description}</div>',
        unsafe_allow_html=True,
    )
    st.write("")
    overview_cols = st.columns(4)
    overview_cols[0].metric("Jumlah barang", f'{len(dataset)} barang')
    overview_cols[1].metric("Total berat tersedia", f'{dataset["berat"].sum():,} kg'.replace(",", "."))
    overview_cols[2].metric("Kapasitas kendaraan", f'{int(capacity):,} kg'.replace(",", "."))
    overview_cols[3].metric("Total keuntungan awal", format_rupiah(int(dataset["profit"].sum())))

    st.markdown("#### Hasil terbaik saat ini")
    render_result_summary(result)

    left, right = st.columns([1.15, 1])
    with left:
        st.markdown("#### Komposisi keputusan")
        decision_chart = pd.DataFrame(
            {"Jumlah barang": [len(result["selected"]), len(result["pending"])]},
            index=["Terpilih", "Tidak terpilih"],
        )
        st.bar_chart(decision_chart, horizontal=True, height=190)
    with right:
        st.markdown("#### Ringkasan kapasitas")
        used_pct = (result["total_weight"] / int(capacity) * 100) if capacity else 0
        st.progress(min(max(used_pct / 100, 0.0), 1.0))
        st.write(f'**{used_pct:.1f}%** kapasitas digunakan')
        st.caption(
            f'{result["total_weight"]:,} kg terpakai dari {int(capacity):,} kg kapasitas.'
            .replace(",", ".")
        )

    if is_paper_validation:
        st.markdown(
            '<div class="success-note"><b>Mode replikasi paper aktif.</b> '
            'Hasil keuntungan dan berat dapat dibandingkan dengan hasil penelitian untuk 1 Juli 2025.</div>',
            unsafe_allow_html=True,
        )
    else:
        st.info("Validasi terhadap paper hanya berlaku untuk dataset paper dengan kapasitas 700 kg.")

with tab_data:
    st.markdown("### Dataset pengiriman")
    st.caption(source_description)
    d1, d2, d3 = st.columns(3)
    d1.metric("Jumlah barang", len(dataset))
    d2.metric("Total berat", f'{dataset["berat"].sum():,} kg'.replace(",", "."))
    d3.metric("Total keuntungan", format_rupiah(int(dataset["profit"].sum())))

    display_df = dataset.copy()
    display_df = display_df.rename(columns={
        "no": "Nomor barang",
        "tujuan": "Tujuan pengiriman",
        "berat": "Berat (kg)",
        "profit": "Keuntungan (Rp)",
    })
    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Keuntungan (Rp)": st.column_config.NumberColumn(format="Rp %d"),
            "Berat (kg)": st.column_config.NumberColumn(format="%d kg"),
        },
    )
    st.download_button(
        "Unduh dataset yang sedang digunakan",
        data=dataset.to_csv(index=False).encode("utf-8-sig"),
        file_name="dataset_pengiriman.csv",
        mime="text/csv",
    )

with tab_optimization:
    st.markdown("### Hasil optimasi Dynamic Programming")
    st.caption("Algoritma menggunakan keputusan biner: setiap barang dipilih (1) atau tidak dipilih (0).")
    render_result_summary(result)

    selected_df = pd.DataFrame(result["selected"])
    pending_df = pd.DataFrame(result["pending"])
    selected_weight = result["total_weight"]
    pending_weight = sum(int(row["berat"]) for row in result["pending"])
    selected_profit = result["max_profit"]
    pending_profit = sum(int(row["profit"]) for row in result["pending"])

    selected_tab, pending_tab = st.tabs([
        f"Barang terpilih ({len(selected_df)})",
        f"Tidak terpilih ({len(pending_df)})",
    ])
    with selected_tab:
        if not selected_df.empty:
            selected_view = selected_df[["no", "tujuan", "berat", "profit"]].rename(columns={
                "no": "Nomor barang", "tujuan": "Tujuan", "berat": "Berat (kg)", "profit": "Keuntungan (Rp)"
            })
            st.dataframe(selected_view, use_container_width=True, hide_index=True)
            st.caption(
                f"Total barang terpilih: {len(selected_df)} • Berat: {selected_weight} kg • "
                f"Keuntungan: {format_rupiah(selected_profit)}"
            )
        else:
            st.info("Tidak ada barang yang dapat dipilih pada kapasitas ini.")
    with pending_tab:
        if not pending_df.empty:
            pending_view = pending_df[["no", "tujuan", "berat", "profit"]].rename(columns={
                "no": "Nomor barang", "tujuan": "Tujuan", "berat": "Berat (kg)", "profit": "Keuntungan (Rp)"
            })
            st.dataframe(pending_view, use_container_width=True, hide_index=True)
            st.caption(
                f"Total barang tidak terpilih: {len(pending_df)} • Berat: {pending_weight} kg • "
                f"Keuntungan: {format_rupiah(pending_profit)}"
            )
        else:
            st.success("Semua barang berhasil dimuat tanpa melebihi kapasitas.")

    st.download_button(
        "Unduh hasil keputusan (CSV)",
        data=make_result_csv(result),
        file_name="hasil_optimasi_knapsack.csv",
        mime="text/csv",
        type="primary",
    )

    st.markdown("#### Interpretasi hasil")
    st.write(
        f"Dari {len(dataset)} barang yang tersedia, algoritma memilih {len(result['selected'])} barang "
        f"dengan total berat {selected_weight} kg dan keuntungan maksimum {format_rupiah(selected_profit)}. "
        f"Total berat tersebut tidak melebihi kapasitas kendaraan {int(capacity)} kg."
    )

with tab_validation:
    st.markdown("### Validasi terhadap penelitian utama")
    st.caption("Acuan validasi: Puspitasari, Sugandha, dan Nurshiami (2025), hasil tanggal 1 Juli 2025.")

    if not source_is_paper:
        st.warning("Dataset yang diunggah merupakan data uji pengguna, sehingga tidak dibandingkan dengan angka paper.")
    elif int(capacity) != PAPER_CAPACITY:
        st.warning("Untuk mereplikasi hasil paper, atur kapasitas kendaraan menjadi 700 kg.")
    else:
        selected_ids = {int(row["no"]) for row in result["selected"]}
        items_match = selected_ids == PAPER_SELECTED_IDS
        profit_match = result["max_profit"] == PAPER_PROFIT
        weight_match = result["total_weight"] == PAPER_WEIGHT

        validation_df = pd.DataFrame([
            {"Indikator": "Keuntungan maksimum", "Hasil paper": format_rupiah(PAPER_PROFIT), "Hasil aplikasi": format_rupiah(result["max_profit"]), "Sesuai": "Ya" if profit_match else "Tidak"},
            {"Indikator": "Total berat terpilih", "Hasil paper": f"{PAPER_WEIGHT} kg", "Hasil aplikasi": f"{result['total_weight']} kg", "Sesuai": "Ya" if weight_match else "Tidak"},
            {"Indikator": "Nomor barang terpilih", "Hasil paper": "1–10 dan 13–34", "Hasil aplikasi": ", ".join(map(str, sorted(selected_ids))), "Sesuai": "Ya" if items_match else "Tidak"},
        ])
        st.dataframe(validation_df, use_container_width=True, hide_index=True)

        if profit_match and weight_match and items_match:
            st.success("Hasil aplikasi sesuai dengan hasil paper untuk keuntungan, berat, dan nomor barang terpilih.")
        elif profit_match and weight_match:
            st.success("Keuntungan maksimum dan total berat sesuai dengan paper.")
            st.info(
                "Daftar barang yang dipilih dapat berbeda apabila terdapat lebih dari satu kombinasi optimal. "
                "Pada dataset paper, barang nomor 11 dan 25 memiliki berat serta keuntungan yang sama; "
                "karena itu keduanya dapat saling menggantikan tanpa mengubah nilai optimum."
            )
        else:
            st.error("Hasil belum sama dengan angka acuan paper. Periksa kembali dataset dan kapasitas.")

        st.markdown("#### Acuan hasil penelitian")
        st.write(f"- Keuntungan maksimum: **{format_rupiah(PAPER_PROFIT)}**")
        st.write(f"- Total berat: **{PAPER_WEIGHT} kg**")
        st.write("- Barang terpilih: **1–10 dan 13–34**")
        st.caption("Angka acuan di atas merupakan hasil yang dilaporkan penulis paper, bukan hasil hitung baru dari aplikasi.")

with tab_method:
    st.markdown("### Metode yang digunakan")
    st.markdown("**Integer Knapsack Problem (0/1)**")
    st.write("Setiap barang hanya memiliki dua keputusan: diambil (1) atau tidak diambil (0). Tujuannya memaksimalkan keuntungan tanpa melampaui kapasitas kendaraan.")
    st.latex(r"\max Z = \sum_{k=1}^{n} p_k x_k")
    st.latex(r"\sum_{k=1}^{n} w_k x_k \leq M, \qquad x_k \in \{0,1\}")

    st.markdown("**Forward Recursive Dynamic Programming**")
    st.write("Nilai optimal dihitung bertahap berdasarkan jumlah barang yang dipertimbangkan dan kapasitas yang tersedia.")
    st.latex(r"f_i(y)=\begin{cases}f_{i-1}(y), & y < w_i\\\max\{f_{i-1}(y),\ p_i+f_{i-1}(y-w_i)\}, & y\geq w_i\end{cases}")
    st.caption("fᵢ(y): keuntungan maksimum pada tahap i dengan kapasitas y; pᵢ: keuntungan barang i; wᵢ: berat barang i.")

    st.markdown("#### Cuplikan tabel perhitungan DP")
    dp = result["dp_table"]
    stage_indices = sorted(set([0, 1, 2, 3, 10, 20, len(dataset)]))
    stage_indices = [i for i in stage_indices if i <= len(dataset)]
    capacity_points = sorted(set([0, 11, 22, 50, 100, 300, 500, int(capacity)]))
    capacity_points = [y for y in capacity_points if y <= int(capacity)]
    trace_rows = []
    for i in stage_indices:
        row = {"Tahap (i)": i}
        for y in capacity_points:
            row[f"Kapasitas {y} kg"] = dp[i][y]
        trace_rows.append(row)
    trace_df = pd.DataFrame(trace_rows)
    st.dataframe(
        trace_df,
        use_container_width=True,
        hide_index=True,
        column_config={col: st.column_config.NumberColumn(format="%d") for col in trace_df.columns if col != "Tahap (i)"},
    )
    st.caption("Tabel menampilkan cuplikan nilai fᵢ(y), bukan seluruh matriks perhitungan.")

st.markdown(
    "<div class='footer'>Project Riset Operasi • Implementasi 0/1 Knapsack dengan Forward Recursive Dynamic Programming. "
    "Dataset penelitian: Puspitasari et al. (2025), Tabel 1, 1 Juli 2025.</div>",
    unsafe_allow_html=True,
)
