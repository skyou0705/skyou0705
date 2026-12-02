import streamlit as st

st.set_page_config(page_title="Captain Meow 計算機與雷達", page_icon="⚔️", layout="wide")
st.sidebar.title("⚔️ Captain Meow")
page = st.sidebar.radio("選擇功能", ["計算機", "動能雷達"])
if "target_ticker" not in st.session_state:
    st.session_state.target_ticker = ""
st.sidebar.text_input("共用股票代碼", key="target_ticker")

if page == "計算機":
    import datetime
    import streamlit as st
    import yfinance as yf

    # ==================== 基本設定 ====================

    # ==================== 多語言 ====================
    if "language" not in st.session_state:
        st.session_state.language = "zh-tw"

    trans = {
        "zh-tw": {
            "title": "⚔️ 風險執行計算器",
            "caption": "版本：雙雷達 (股價 + 實時外匯) 連動版 | 包含 Moomoo 雙向手續費核算",
            "funds_title": "💰 資金與標的",
            "exchange_label": "🔄 美金/馬幣 即時匯率",
            "system_fetch": " (系統抓取: {})",
            "watchlist_label": "📋 專屬軍火庫 (可打字搜尋)",
            "manual_input": "手動輸入",
            "ticker_label": "標的代號 (Ticker)",
            "platform_label": "交易平台",
            "moomoo_option": "Moomoo (MY)",
            "usd_budget_label": "投入總預算 (USD)",
            "myr_budget_label": "投入總預算 (MYR)",
            "buy_price_label": "打算進場的價格 (USD)",
            "quantity_label": "最終確認購買股數",
            "percent_title": "🎯 戰術百分比 (%) 設定",
            "profit_slider": "📈 基準獲利目標 (%)",
            "stoploss_slider": "📉 基準停損底線 (%)",
            "cents_toggle": "仙位顯示",
            "take_profit_header": "獲利劇本 (Take Profit)",
            "stop_loss_header": "防禦劇本 (Stop Loss)",
            "scheme_a": "A 方案: 保守",
            "scheme_b": "B 方案: 達標",
            "scheme_c": "C 方案: 延伸",
            "stop_a": "A 方案: 撤退",
            "stop_b": "B 方案: 標準",
            "stop_c": "C 方案: 極限",
            "target_price": "目標價",
            "trigger_price": "觸發價",
            "net_profit": "實際淨賺",
            "net_loss": "實際淨虧",
            "budget_warning": "⚠️ 預算不足以購買 1 股並支付手續費。",
            "quote_time": "⏱️ 報價時間: {}",
            "execution_title": "實行數據：",
            "disclaimer": "**免責聲明**：本工具僅供參考，淨利/虧損已預扣買賣雙向預估手續費。",
        },
        "zh-cn": {
            "title": "⚔️ 风险执行计算器",
            "caption": "版本：双雷达 (股价 + 实时外汇) 联动版 | 包含 Moomoo 双向手续费核算",
            "funds_title": "💰 资金与标的",
            "exchange_label": "🔄 美元/马币 实时汇率",
            "system_fetch": " (系统抓取: {})",
            "watchlist_label": "📋 专属军火库 (可打字搜索)",
            "manual_input": "手动输入",
            "ticker_label": "标的代码 (Ticker)",
            "platform_label": "交易平台",
            "moomoo_option": "Moomoo (MY)",
            "usd_budget_label": "投入总预算 (USD)",
            "myr_budget_label": "投入总预算 (MYR)",
            "buy_price_label": "打算进场的价格 (USD)",
            "quantity_label": "最终确认购买股数",
            "percent_title": "🎯 战术百分比 (%) 设定",
            "profit_slider": "📈 基准获利目标 (%)",
            "stoploss_slider": "📉 基准止损底线 (%)",
            "cents_toggle": "仙位显示",
            "take_profit_header": "获利剧本 (Take Profit)",
            "stop_loss_header": "防御剧本 (Stop Loss)",
            "scheme_a": "A 方案: 保守",
            "scheme_b": "B 方案: 达标",
            "scheme_c": "C 方案: 延伸",
            "stop_a": "A 方案: 撤退",
            "stop_b": "B 方案: 标准",
            "stop_c": "C 方案: 极限",
            "target_price": "目标价",
            "trigger_price": "触发价",
            "net_profit": "实际净赚",
            "net_loss": "实际净亏",
            "budget_warning": "⚠️ 预算不足以购买 1 股并支付手续费。",
            "quote_time": "⏱️ 报价时间: {}",
            "execution_title": "实行数据：",
            "disclaimer": "**免责声明**：本工具仅供参考，净利/亏损已预扣买卖双向预估手续费。",
        },
        "en": {
            "title": "⚔️ Risk Execution Calculator",
            "caption": "Version: Dual Radar Linked | Incl. Moomoo 2-Way Fees",
            "funds_title": "💰 Funds & Target",
            "exchange_label": "🔄 USD/MYR Live Rate",
            "system_fetch": " (System: {})",
            "watchlist_label": "📋 Watchlist (Searchable)",
            "manual_input": "Manual Input",
            "ticker_label": "Ticker Symbol",
            "platform_label": "Trading Platform",
            "moomoo_option": "Moomoo (MY)",
            "usd_budget_label": "Total Budget (USD)",
            "myr_budget_label": "Total Budget (MYR)",
            "buy_price_label": "Planned Entry Price (USD)",
            "quantity_label": "Final Confirmed Shares",
            "percent_title": "🎯 Tactical Percentage (%) Settings",
            "profit_slider": "📈 Target Profit (%)",
            "stoploss_slider": "📉 Base Stop Loss (%)",
            "cents_toggle": "Show Cents",
            "take_profit_header": "Take Profit Plans",
            "stop_loss_header": "Stop Loss Plans",
            "scheme_a": "A: Conservative",
            "scheme_b": "B: Target",
            "scheme_c": "C: Extended",
            "stop_a": "A: Retreat",
            "stop_b": "B: Standard",
            "stop_c": "C: Extreme",
            "target_price": "Target Price",
            "trigger_price": "Trigger Price",
            "net_profit": "Net Profit",
            "net_loss": "Net Loss",
            "budget_warning": "⚠️ Budget not enough for 1 share + commission.",
            "quote_time": "⏱️ Quote Time: {}",
            "execution_title": "Execution Data:",
            "disclaimer": "**Disclaimer**: For reference only. P/L includes 2-way estimated fees.",
        },
    }

    lang = st.session_state.language

    # ==================== 核心 CSS (UI 深度優化) ====================
    st.markdown(
        """
    <style>
        .big-title { font-size: 1.8rem !important; font-weight: 600; color: #E2E8F0; text-align: center; margin-bottom: 0.3rem; letter-spacing: 1px; }
        .execution-data { font-size: 1.05rem !important; line-height: 1.8; background-color: #1E2127; padding: 15px; border-radius: 8px; border-left: 4px solid #FFD700; margin-top: 10px;}
        .stApp { background-color: #0E1117; }

        div[data-baseweb="slider"] > div > div > div {
            background-color: transparent !important;
        }

        div[data-baseweb="slider"] > div > div {
            background: 
                repeating-linear-gradient(to right, #777 0, #777 2px, transparent 2px, transparent 10%),
                repeating-linear-gradient(to right, #444 0, #444 1px, transparent 1px, transparent 2.5%);
            background-size: 100% 16px, 100% 8px;
            background-position: center center;
            background-repeat: no-repeat;
            background-color: transparent !important;
            height: 16px !important;
            border-radius: 0 !important;
        }

        div[data-baseweb="slider"] [role="slider"] {
            width: 16px !important;
            height: 28px !important;
            border-radius: 4px !important;
            background: linear-gradient(180deg, #ff5555 0%, #a80000 100%) !important;
            box-shadow: 
                inset 0px 2px 2px rgba(255,255,255,0.4),
                inset 0px -2px 2px rgba(0,0,0,0.5),
                0px 4px 6px rgba(0,0,0,0.8) !important;
            border: 1px solid #750000 !important;
            cursor: grab !important;
        }
        
        div[data-baseweb="slider"] [role="slider"]:active {
            cursor: grabbing !important;
            background: linear-gradient(180deg, #d43b3b 0%, #8a0000 100%) !important;
        }
    </style>
    """,
        unsafe_allow_html=True,
    )

    # ==================== 右上角語言按鈕 ====================
    header_cols = st.columns([6, 1, 1, 1, 1])
    with header_cols[0]:
        st.markdown(
            f'<h1 class="big-title">{trans[lang]["title"]}</h1>',
            unsafe_allow_html=True,
        )
    with header_cols[2]:
        if st.button("繁", key="btn_zhtw", use_container_width=True):
            st.session_state.language = "zh-tw"
            st.rerun()
    with header_cols[3]:
        if st.button("简", key="btn_zhcn", use_container_width=True):
            st.session_state.language = "zh-cn"
            st.rerun()
    with header_cols[4]:
        if st.button("EN", key="btn_en", use_container_width=True):
            st.session_state.language = "en"
            st.rerun()

    st.caption(trans[lang]["caption"])


    # ==================== 匯率、平台、資金 ====================
    @st.cache_data(ttl=3600)
    def get_live_exchange_rate():
        try:
            rate = yf.Ticker("USDMYR=X").fast_info.last_price
            return round(float(rate), 4)
        except Exception:
            return 3.955


    live_rate = get_live_exchange_rate()

    for k, v in [
        ("usd_budget", 0.0),
        ("exchange_rate", live_rate),
        ("myr_budget", 0.0),
        ("target_ticker", ""),
    ]:
        if k not in st.session_state:
            st.session_state[k] = v


    def update_myr():
        st.session_state.myr_budget = (
            st.session_state.usd_budget * st.session_state.exchange_rate
        )


    def update_usd():
        st.session_state.usd_budget = (
            st.session_state.myr_budget / st.session_state.exchange_rate
        )


    def update_rate():
        st.session_state.myr_budget = (
            st.session_state.usd_budget * st.session_state.exchange_rate
        )


    def sync_quick_pick():
        c_lang = st.session_state.language
        if st.session_state.quick_pick != trans[c_lang]["manual_input"]:
            st.session_state.target_ticker = st.session_state.quick_pick


    st.subheader(trans[lang]["funds_title"])
    st.number_input(
        trans[lang]["exchange_label"] + trans[lang]["system_fetch"].format(live_rate),
        min_value=3.0,
        max_value=6.0,
        step=0.01,
        key="exchange_rate",
        on_change=update_rate,
    )

    watchlist_base = [
        "TSLL",
        "MSFU",
        "METU",
        "INTC",
        "PEP",
        "SOFI",
        "CPB",
        "CAG",
        "GIS",
        "NVDL",
        "AMDL",
        "AAPU",
        "LUMN",
        "ROOT",
        "HIMS",
        "KGC",
    ]
    watchlist = [trans[lang]["manual_input"]] + watchlist_base
    st.selectbox(
        trans[lang]["watchlist_label"],
        watchlist,
        key="quick_pick",
        on_change=sync_quick_pick,
    )

    col_platform, _ = st.columns(2)
    with col_platform:
        platform_options = [trans[lang]["moomoo_option"], trans[lang]["manual_input"]]
        platform = st.selectbox(
            trans[lang]["platform_label"], platform_options, key="platform"
        )

    is_moomoo = platform == trans[lang]["moomoo_option"]

    col1, col2, col3 = st.columns(3)
    with col1:
        ticker = st.session_state.target_ticker.strip().upper()
        st.text_input(trans[lang]["ticker_label"], value=ticker, disabled=True)
    with col2:
        st.number_input(
            trans[lang]["usd_budget_label"],
            min_value=0.0,
            step=10.0,
            key="usd_budget",
            on_change=update_myr,
        )
    with col3:
        st.number_input(
            trans[lang]["myr_budget_label"],
            min_value=0.0,
            step=50.0,
            key="myr_budget",
            on_change=update_usd,
        )

    total_budget = st.session_state.usd_budget


    # ==================== 手續費動態核算模組 (Fee Calculator) ====================
    def calculate_estimated_fee(price, qty, is_moo):
        if qty <= 0 or price <= 0:
            return 0.0
        if is_moo:
            platform_f = 0.99
            settlement_f = 0.003 * qty
            commission_f = 0.0003 * price * qty
            return platform_f + settlement_f + commission_f
        return 1.0


    # ==================== 股價抓取 ====================
    current_price = 0.00
    fetch_time_str = ""
    if ticker:
        try:
            stock_info = yf.Ticker(ticker)
            current_price = float(stock_info.fast_info.last_price)
            fetch_time_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        except Exception:
            current_price = 0.00

    col4, col5 = st.columns(2)
    with col4:
        buy_price = st.number_input(
            trans[lang]["buy_price_label"],
            min_value=0.0,
            value=current_price if current_price > 0 else 0.0,
            step=0.0001,
            format="%.4f",
        )
        if fetch_time_str:
            st.caption(trans[lang]["quote_time"].format(fetch_time_str))

    # ==================== 股數自動最大化 (包含手續費屏障) ====================
    max_quantity = 0
    if buy_price > 0:
        cost_per_share = (
            buy_price
            + (0.003 if is_moomoo else 0.0)
            + (buy_price * 0.0003 if is_moomoo else 0.0)
        )
        base_fee = 0.99 if is_moomoo else 1.0
        if total_budget > base_fee:
            max_quantity = int((total_budget - base_fee) // cost_per_share)
            max_quantity = max(0, max_quantity)

    with col5:
        quantity = st.number_input(
            trans[lang]["quantity_label"], min_value=0, value=max_quantity, step=1
        )

    # ==================== 實行數據 (UI 區塊) ====================
    entry_fee = calculate_estimated_fee(buy_price, quantity, is_moomoo)
    raw_capital = buy_price * quantity
    real_capital = raw_capital + entry_fee
    remaining = total_budget - real_capital

    if quantity > 0:
        rm_value = real_capital * st.session_state.exchange_rate
        st.markdown(
            f"""
        ### {trans[lang]["execution_title"]}
        <div class="execution-data">
        📊 買入市值： <b>${raw_capital:.2f} USD</b> <br>
        💸 預估手續費 (Fee)： <span style="color:#FF4B4B;"><b>${entry_fee:.2f} USD</b></span> <br>
        🛡️ 總投入成本： <b>${real_capital:.2f} USD</b> (約 RM {rm_value:.2f})<br>
        📈 最終購買： <b>{quantity} 股</b> {ticker}<br>
        💵 剩餘資金： <b>${remaining:.2f} USD</b>
        </div>
        """,
            unsafe_allow_html=True,
        )
    elif total_budget > 0:
        st.warning(trans[lang]["budget_warning"])

    st.divider()

    # ==================== 戰術百分比設定 ====================
    st.subheader(trans[lang]["percent_title"])
    t_col1, t_col2 = st.columns(2)

    with t_col1:
        target_profit_pct = st.slider(
            trans[lang]["profit_slider"], 1.0, 200.0, 3.0, step=1.0
        )

    with t_col2:
        base_stop_loss_pct = st.slider(
            trans[lang]["stoploss_slider"], 0.5, 10.0, 2.0, step=0.5
        )

    cents_mode = st.toggle(trans[lang]["cents_toggle"], value=False, key="cents_mode")

    st.divider()


    # ==================== 價格格式化 ====================
    def format_price(price, cents_mode):
        return f"${price:.4f}" if cents_mode else f"${price:.2f}"


    # ==================== 獲利 / 停損劇本 (雙向扣費核算) ====================
    if quantity > 0:
        st.markdown(f"### 📈 {ticker} {trans[lang]['take_profit_header']}")
        p_col1, p_col2, p_col3 = st.columns(3)

        # 方案 A
        pct_a = max(1.0, target_profit_pct - 3.0)
        price_a = max(0.01, buy_price * (1 + pct_a / 100))
        exit_fee_a = calculate_estimated_fee(price_a, quantity, is_moomoo)
        profit_a = (price_a * quantity) - real_capital - exit_fee_a
        p_col1.success(
            f"**{trans[lang]['scheme_a']} (+{pct_a:.1f}%)**\n\n{trans[lang]['target_price']}: **{format_price(price_a, cents_mode)}**\n\n{trans[lang]['net_profit']}: **${profit_a:.2f}**\n\n(約 RM {profit_a * st.session_state.exchange_rate:.0f})"
        )

        # 方案 B
        pct_b = target_profit_pct
        price_b = max(0.01, buy_price * (1 + pct_b / 100))
        exit_fee_b = calculate_estimated_fee(price_b, quantity, is_moomoo)
        profit_b = (price_b * quantity) - real_capital - exit_fee_b
        p_col2.warning(
            f"**{trans[lang]['scheme_b']} (+{pct_b:.1f}%)**\n\n{trans[lang]['target_price']}: **{format_price(price_b, cents_mode)}**\n\n{trans[lang]['net_profit']}: **${profit_b:.2f}**\n\n(約 RM {profit_b * st.session_state.exchange_rate:.0f})"
        )

        # 方案 C
        pct_c = target_profit_pct + 3.0
        price_c = max(0.01, buy_price * (1 + pct_c / 100))
        exit_fee_c = calculate_estimated_fee(price_c, quantity, is_moomoo)
        profit_c = (price_c * quantity) - real_capital - exit_fee_c
        p_col3.success(
            f"**{trans[lang]['scheme_c']} (+{pct_c:.1f}%)**\n\n{trans[lang]['target_price']}: **{format_price(price_c, cents_mode)}**\n\n{trans[lang]['net_profit']}: **${profit_c:.2f}**\n\n(約 RM {profit_c * st.session_state.exchange_rate:.0f})"
        )

        st.markdown(f"### 📉 {ticker} {trans[lang]['stop_loss_header']}")
        s_col1, s_col2, s_col3 = st.columns(3)

        # 停損 A
        sl_a = max(0.5, base_stop_loss_pct - 0.5)
        sl_price_a = max(0.01, buy_price * (1 - sl_a / 100))
        sl_exit_fee_a = calculate_estimated_fee(sl_price_a, quantity, is_moomoo)
        sl_loss_a = (sl_price_a * quantity) - real_capital - sl_exit_fee_a
        s_col1.error(
            f"**{trans[lang]['stop_a']} (-{sl_a:.1f}%)**\n\n{trans[lang]['trigger_price']}: **{format_price(sl_price_a, cents_mode)}**\n\n{trans[lang]['net_loss']}: **${sl_loss_a:.2f}**\n\n(約 RM {sl_loss_a * st.session_state.exchange_rate:.0f})"
        )

        # 停損 B
        sl_price_b = max(0.01, buy_price * (1 - base_stop_loss_pct / 100))
        sl_exit_fee_b = calculate_estimated_fee(sl_price_b, quantity, is_moomoo)
        sl_loss_b = (sl_price_b * quantity) - real_capital - sl_exit_fee_b
        s_col2.error(
            f"**{trans[lang]['stop_b']} (-{base_stop_loss_pct:.1f}%)**\n\n{trans[lang]['trigger_price']}: **{format_price(sl_price_b, cents_mode)}**\n\n{trans[lang]['net_loss']}: **${sl_loss_b:.2f}**\n\n(約 RM {sl_loss_b * st.session_state.exchange_rate:.0f})"
        )

        # 停損 C
        sl_c = base_stop_loss_pct + 0.5
        sl_price_c = max(0.01, buy_price * (1 - sl_c / 100))
        sl_exit_fee_c = calculate_estimated_fee(sl_price_c, quantity, is_moomoo)
        sl_loss_c = (sl_price_c * quantity) - real_capital - sl_exit_fee_c
        s_col3.error(
            f"**{trans[lang]['stop_c']} (-{sl_c:.1f}%)**\n\n{trans[lang]['trigger_price']}: **{format_price(sl_price_c, cents_mode)}**\n\n{trans[lang]['net_loss']}: **${sl_loss_c:.2f}**\n\n(約 RM {sl_loss_c * st.session_state.exchange_rate:.0f})"
        )

        st.markdown("---")
        st.caption(trans[lang]["disclaimer"])
else:
    import streamlit as st
    import pandas as pd
    import yfinance as yf
    from datetime import datetime
    import requests
    import time
    from bs4 import BeautifulSoup

    class InsiderAgent:
        def __init__(self):
            self.headers = {"User-Agent": "Mozilla/5.0"}

        def fetch_ticker_insider(self, ticker):
            url = f"http://openinsider.com/screener?s={ticker}"
            try:
                resp = requests.get(url, headers=self.headers, timeout=10)
                if resp.status_code != 200:
                    return "⚠️ 無法連線 OpenInsider"
                soup = BeautifulSoup(resp.text, 'html.parser')
                table = soup.find('table', {'class': 'tinytable'})
                if not table:
                    return "🧊 流動性池水面平靜，近期無核心高管大額增減持。"
                return "🧊 流動性池水面平靜，近期無核心高管大額增減持。"
            except:
                return "⚠️ 高管數據掃描異常"

    def detect_whale_footprints(df, multiplier=3.0):
        if len(df) < 21: return df, False
        df['Vol_MA20'] = df['Volume'].shift(1).rolling(20).mean()
        is_green = df['Close'].iloc[-1] > df['Open'].iloc[-1]
        is_spike = df['Volume'].iloc[-1] >= (df['Vol_MA20'].iloc[-1] * multiplier)
        return df, (is_green and is_spike)


def get_top_call_oi(ticker_obj, top_n=5, max_expirations=3, retries=3):
    """
    期權抓取強化版：
    1. 最多重試3次
    2. 第一個到期日沒有資料時，繼續檢查下一個
    3. 顯示真正的錯誤原因
    """
    last_error = "未知錯誤"

    for attempt in range(retries):
        try:
            expirations = ticker_obj.options

            if not expirations:
                raise RuntimeError("Yahoo Finance 沒有回傳到期日")

            errors = []

            for exp in expirations[:max_expirations]:
                try:
                    chain = ticker_obj.option_chain(exp)
                    calls = chain.calls

                    if calls is None or calls.empty:
                        continue

                    if "openInterest" not in calls.columns:
                        errors.append(f"{exp}: 缺少 openInterest 欄位")
                        continue

                    calls = calls.copy()

                    calls["openInterest"] = pd.to_numeric(
                        calls["openInterest"], errors="coerce"
                    ).fillna(0)

                    calls = calls.sort_values(
                        "openInterest", ascending=False
                    ).head(top_n)

                    if calls.empty:
                        continue

                    calls = calls[
                        ["strike", "lastPrice", "volume", "openInterest"]
                    ].fillna(0).copy()

                    calls.columns = [
                        "履約價", "權利金", "成交量", "未平倉量"
                    ]

                    return calls.reset_index(drop=True), exp, "成功"

                except Exception as e:
                    errors.append(f"{exp}: {str(e)}")

            if errors:
                raise RuntimeError("；".join(errors[-3:]))

            raise RuntimeError(
                f"已檢查前 {min(max_expirations, len(expirations))} "
                "個到期日，均沒有可用的 Call 資料"
            )

        except Exception as e:
            last_error = str(e)

            if attempt < retries - 1:
                time.sleep(1.5 * (attempt + 1))

    return None, None, f"重試 {retries} 次仍失敗：{last_error}"


    def calculate_1_3_day_strength_score(info, hist_5d, days_to_earnings, short_percent, vol_ratio, is_leveraged_etf=False):
        score = 0
        reasons = []
        if not is_leveraged_etf:
            if short_percent > 0.25:
                score += 3; reasons.append("高做空比例（強軋空潛力）")
            elif short_percent > 0.15:
                score += 2; reasons.append("中高做空比例")
            elif short_percent > 0.08:
                score += 1
        else:
            reasons.append("槓桿ETF，無做空數據參考")
        
        if vol_ratio > 1.8:
            score += 2; reasons.append("量能強勁放大")
        elif vol_ratio > 1.4:
            score += 1; reasons.append("量能明顯放大")
        
        sector = info.get('sector', '')
        if sector in ['Financial Services', 'Healthcare', 'Industrials']:
            score += 2; reasons.append("宏觀資金流入板塊")
        
        if len(hist_5d) >= 5:
            chg_5d = (hist_5d['Close'].iloc[-1] / hist_5d['Close'].iloc[0] - 1) * 100
            if chg_5d > 18:
                score -= 2; reasons.append("近5日漲幅過大（追高風險高）")
            elif 10 < chg_5d <= 18:
                score -= 1; reasons.append("近5日漲幅偏大，需謹慎")
            elif 4 < chg_5d <= 10:
                score += 1; reasons.append("近5日溫和上漲")
        
        if days_to_earnings and 5 <= days_to_earnings <= 18:
            score += 1; reasons.append("財報窗口期")
        
        score = max(0, min(score, 10))
        return score, reasons

    def get_ticker_specific_macro_judgment(ticker, sector, macro_changes, is_leveraged_etf=False):
        # 提取大盤與關鍵板塊數據
        spy = macro_changes.get('SPY', 0)
        qqq = macro_changes.get('QQQ', 0)
        xlk = macro_changes.get('XLK', 0)
        xlf = macro_changes.get('XLF', 0)
        xlv = macro_changes.get('XLV', 0)
        # 提取比特幣數據
        btc = macro_changes.get('BTC-USD', macro_changes.get('BTC', 0))
        
        # ==========================================
        # 第一層：大盤 (大哥 SPY) 絕對環境判斷
        # ==========================================
        market_status = ""
        if spy <= -0.5:
            market_status = f"⚠️ **【大盤逆風】** 標普500 (SPY {spy}%) 顯著下殺，覆巢之下無完卵，系統性風險極高，個股極易受大盤拖累血洗。"
        elif spy >= 0.5:
            market_status = f"🔥 **【大盤順風】** 標普500 (SPY {spy}%) 走勢強勁，為整體股市提供正向的資金浮力。"
        else:
            market_status = f"⚖️ **【大盤中性】** 標普500 (SPY {spy}%) 處於震盪，大盤影響力有限，需依賴個股自身動能。"

        # ==========================================
        # 第二層：個股 / 專項板塊判斷
        # ==========================================
        sector_status = ""
        ticker_upper = ticker.upper()
        
        # 【特例庫 1】AI 基礎設施轉型股
        if ticker_upper == 'APLD':
            sector_status = f"🤖 **【APLD 專屬情報】** APLD 實質為 AI 與 HPC 數據中心基礎設施供應商，高度綁定納指(QQQ {qqq}%)與科技硬體(XLK {xlk}%)。"
            if xlk < 0 or qqq < 0:
                sector_status += " 目前科技板塊資金疲軟，AI 基建股估值極易面臨殺機，務必嚴控風險。"
            elif xlk > 0.5 or qqq > 0.5:
                sector_status += " 目前科技資金湧入，對 AI 基礎設施有極強的帶動效應。"
            else:
                sector_status += " 目前科技資金中立，需觀察個股自身動能與技術結構。"
                
        # 【特例庫 2】加密貨幣與比特幣連動股
        elif ticker_upper in ['MARA', 'MSTR', 'COIN', 'RIOT', 'CLSK']:
            sector_status = f"⛏️ **【加密貨幣連動股】** {ticker_upper} 實質為比特幣 (BTC) 與加密市場的槓桿代理人，傳統板塊分類對其無效。"
            if btc != 0:
                if btc < -2:
                    sector_status += f" 目前比特幣 (BTC {btc}%) 顯著回調，這類股票容易遭遇倍數級別的拋售，風險極高。"
                elif btc > 2:
                    sector_status += f" 目前比特幣 (BTC {btc}%) 強勢上漲，為本股提供極強的資金動能。"
                else:
                    sector_status += f" 目前比特幣 (BTC {btc}%) 處於震盪，需緊盯幣圈情緒變化。"
            else:
                sector_status += " 系統目前未提供 BTC 數據，但請注意其走勢高度綁定幣圈情緒，且波動率極大。"

        # 一般槓桿 ETF 邏輯
        elif is_leveraged_etf:
            if xlk < -0.3:
                sector_status = f"☢️ {ticker_upper} 為槓桿ETF，目前板塊資金明顯偏弱，宏觀環境極其不利，波動與耗損風險大，建議迴避。"
            else:
                sector_status = f"⚡ {ticker_upper} 為槓桿ETF，宏觀資金流動中性，但波動率衰減風險大，僅適合極短線快進快出。"
                
        # 一般金融板塊
        elif sector in ['Financial Services']:
            if xlf > 1:
                sector_status = f"🏦 {ticker_upper} 屬於金融板塊，當前 XLF 資金強勢流入，有強大正面支撐。"
            elif xlf > 0:
                sector_status = f"🏦 {ticker_upper} 屬於金融板塊，資金溫和流入。"
            else:
                sector_status = f"🏦 {ticker_upper} 屬於金融板塊，目前資金動能偏弱，不利於本股。"
                
        # 一般醫療板塊
        elif sector in ['Healthcare']:
            if xlv > 1.5:
                sector_status = f"🏥 {ticker_upper} 屬於醫療板塊，XLV 資金明顯流入，有不錯的資金面支持。"
            else:
                sector_status = f"🏥 {ticker_upper} 屬於醫療板塊，資金動能普通。"
                
        # 一般科技/消費板塊
        elif sector in ['Technology', 'Consumer Cyclical']:
            if xlk < -0.5:
                sector_status = f"💻 {ticker_upper} 歸類於科技/消費板塊，目前 XLK 資金明顯流出。板塊環境不利，追高風險極高。"
            elif xlk < 0:
                sector_status = f"💻 {ticker_upper} 歸類於科技/消費板塊，目前 XLK 資金偏弱，需靠個股自身強勁動能突圍。"
            else:
                sector_status = f"💻 {ticker_upper} 歸類於科技/消費板塊，宏觀資金流動中性，需觀察個股自身條件。"
                
        # 兜底邏輯
        else:
            sector_status = f"🧩 {ticker_upper} 板塊資金流動中性，需依賴技術面與自身籌碼結構。"

        # 組合並輸出兩層情報
        return f"{market_status}\n\n{sector_status}"

    def get_squeeze_potential(short_percent, days_to_cover):
        if short_percent > 0.28 and days_to_cover < 4:
            return "高（高做空 + 低天數，容易快速軋空）"
        elif short_percent > 0.22 and days_to_cover < 5:
            return "中高（做空壓力較大，具備軋空條件）"
        elif short_percent > 0.15 and days_to_cover > 5:
            return "中（有一定軋空空間）"
        else:
            return "低（軋空條件不足）"

    def get_earnings_info(ticker_obj):
        try:
            cal = ticker_obj.calendar
            if cal is not None and not cal.empty:
                ed = cal.iloc[0, 0]
                if hasattr(ed, 'date'):
                    ed_date = ed.date()
                else:
                    ed_date = ed
                days = (ed_date - datetime.now().date()).days
                return f"🟢 {ed_date}（倒數 {days} 天）", days
        except:
            pass
        return "🟢 財報資料未就緒（或無財報）", None

    def is_leveraged_etf(ticker):
        leveraged_keywords = ['TSLL', 'NVDL', 'MSFU', 'TQQQ', 'SOXL', 'UPRO', 'SSO', 'QLD']
        return any(kw in ticker.upper() for kw in leveraged_keywords)

    # ==========================================
    # Streamlit 主程式
    # ==========================================

    # Title 大小調整
    st.markdown("""
        <style>
        .big-title {
            font-size: 26px !important;
            font-weight: bold;
            margin-bottom: 5px;
        }
        </style>
    """, unsafe_allow_html=True)

    st.markdown('<h1 class="big-title">🦅 Captain Meow 戰情室 v4.9</h1>', unsafe_allow_html=True)
    st.caption("1-3日實力導向 | 開盤即時分析")



    with st.sidebar:
        st.header("⚙️ 戰術參數")
        target = st.session_state.target_ticker.upper().strip()
        total_capital = st.number_input("總突擊本金 (USD)", min_value=0.0, value=0.0, step=100.0)
        risk_tolerance = st.slider("單筆風險承受 %", 1.0, 5.0, 2.5, 0.5)
        
        # 自訂按鈕顏色
        st.markdown("""
            <style>
            div.stButton > button {
                background-color: #1E1E1E !important;
                color: white !important;
                font-weight: bold;
                font-size: 15px;
                height: 45px;
            }
            </style>
        """, unsafe_allow_html=True)
        
        # 按鈕位置調整
        col_left, col_btn = st.columns([9.9, 4.1])
        with col_btn:
            analyze_btn = st.button("🔃", type="primary", use_container_width=True)

    insider_agent = InsiderAgent()

    if target:
        with st.spinner(f"正在分析 {target}..."):
            try:
                ticker_obj = yf.Ticker(target)
                info = ticker_obj.info
                hist_3mo = ticker_obj.history(period="3mo")
                hist_5d = ticker_obj.history(period="5d", interval="1d")
                hist_5m = ticker_obj.history(period="5d", interval="5m")

                if hist_3mo.empty:
                    st.error("無法取得股價資料")
                else:
                    current_price = float(hist_3mo['Close'].iloc[-1])
                    atr_14 = float((hist_3mo['High'] - hist_3mo['Low']).rolling(14).mean().iloc[-1])
                    stop_loss_price = round(current_price * (1 - risk_tolerance / 100), 2)

                    if total_capital == 0:
                        suggested_shares = "建議使用總資金 15-18% 一次過 All-in"
                    else:
                        risk_amount = total_capital * (risk_tolerance / 100)
                        suggested_shares = int(risk_amount / (current_price - stop_loss_price)) if (current_price - stop_loss_price) > 0 else 0

                    _, whale_detected = detect_whale_footprints(hist_5m)
                    earnings_msg, days_to_earnings = get_earnings_info(ticker_obj)

                    short_percent = float(info.get('shortPercentOfFloat', 0) or 0)
                    short_ratio = info.get('shortRatio', 0) or 0
                    sector = info.get('sector', 'Unknown')
                    leveraged = is_leveraged_etf(target)

                    if len(hist_5m) >= 20:
                        vol_ma = hist_5m['Volume'].rolling(20).mean().iloc[-2]
                        vol_ratio = hist_5m['Volume'].iloc[-1] / vol_ma if vol_ma > 0 else 1.0
                    else:
                        vol_ratio = 1.0

                    strength_score, strength_reasons = calculate_1_3_day_strength_score(
                        info, hist_5d, days_to_earnings, short_percent, vol_ratio, leveraged
                    )
                    squeeze_potential = get_squeeze_potential(short_percent, short_ratio)

                    # 這裡加入了 BTC-USD，讓新函數能抓到比特幣動能
                    macro_etfs = ['SPY','QQQ','IWM','XLK','XLF','XLE','IBIT','XLV','XLP','XLU','XLI', 'BTC-USD']
                    macro_data = yf.download(macro_etfs, period="5d", progress=False)['Close']
                    macro_changes = ((macro_data.iloc[-1] / macro_data.iloc[0] - 1) * 100).round(2)

                    # ==================== 中文板塊說明 ====================
                    sector_map = {
                        'SPY': '標普500（全市場）',
                        'QQQ': '納斯達克100（科技成長）',
                        'IWM': '羅素2000（中小型股）',
                        'XLK': '科技硬核（半導體、軟體）',
                        'XLF': '金融板塊',
                        'XLE': '能源板塊',
                        'IBIT': '比特幣現貨ETF',
                        'XLV': '醫療保健',
                        'XLP': '必需消費品',
                        'XLU': '公用事業（防守）',
                        'XLI': '工業板塊',
                        'BTC-USD': '比特幣 (加密貨幣本體)'
                    }

                    macro_export_str = ""
                    for etf in macro_etfs:
                        chg = macro_changes.get(etf, 0)
                        emoji = "🔥" if chg > 2 else "🟢" if chg > 0 else "🧊" if chg > -1 else "🩸"
                        sector_name = sector_map.get(etf, etf)
                        macro_export_str += f"- **{etf}**: {chg:+.2f}% [{emoji}] **{sector_name}**\n"

                    macro_judgment = get_ticker_specific_macro_judgment(target, sector, macro_changes, leveraged)

                    top_calls, options_exp, options_status = get_top_call_oi(
    ticker_obj, top_n=5
)

                    st.markdown(f"### 📊 {target} 即時戰情")
                    c1, c2, c3 = st.columns(3)
                    c1.metric("現價", f"${current_price:.2f}")
                    c2.metric("ATR(14)", f"${atr_14:.2f}")
                    c3.metric("建議停損", f"${stop_loss_price:.2f}")

                    st.markdown(f"**建議買入股數**：{suggested_shares}")
                    st.markdown(f"**1-3日實力評分**：**{strength_score}/10**")
                    if strength_reasons:
                        st.caption("得分理由：" + "、".join(strength_reasons))

                    with st.expander("近5日宏觀資金流詳細列表"):
                        st.markdown(macro_export_str)
                        st.markdown(f"**資金輪動對 {target} 的判斷**：\n{macro_judgment}")

                  
                    top_calls, options_exp, options_status = get_top_call_oi(
                        ticker_obj, top_n=5
                    )

                    st.markdown(f"### 📊 {target} 即時戰情")

                    # 其他原本的戰情顯示程式碼保留

                    if top_calls is not None and not top_calls.empty:
                        st.markdown("**期權 Top 5 Call（最高未平倉量）**")
                        st.dataframe(
                            top_calls,
                            use_container_width=True,
                            hide_index=True
                        )
                        st.caption(
                            "未平倉量顯示尚未平倉的合約數，"
                            "單靠數據無法確定多空方向或支撐價位。"
                        )
                    else:
                        st.warning(
                            f"期權資料暫時無法取得：{options_status}"
                        )


                    st.divider()
                    st.markdown("### 📋 一鍵匯出戰報（複製給AI分析）")

                    options_str = ""
                    if top_calls is not None and not top_calls.empty:
                        try:
                            exp_date = options_exp
                            exp_date_str = f"結算日 {exp_date}"
                        except:
                            exp_date_str = "結算日 未知"
                        options_str = f"**【期權 Top 5 Call（最高未平倉量）】** ({exp_date_str})\n"
                        for _, row in top_calls.iterrows():
                            vol = int(row['成交量']) if pd.notna(row['成交量']) else 0
                            oi = int(row['未平倉量']) if pd.notna(row['未平倉量']) else 0
                            options_str += f"- 履約價 ${row['履約價']:.1f} | 權利金 ${row['權利金']:.2f} | 成交量 {vol} | 未平倉量 {oi}\n"
                    else:
                        options_str = "**【期權 Top 5 Call】**：無法取得或無資料\n"

                    if leveraged:
                        if strength_score >= 6:
                            operation_suggestion = "槓桿ETF目前條件尚可，但波動風險極高 + 衰減風險大，建議極輕倉 + 嚴格停損，適合極短線快進快出。"
                        else:
                            operation_suggestion = "槓桿ETF目前條件偏弱 + 波動風險高，建議先觀望，等待更明確的量能與紅色動力確認後再考慮極輕倉參與。"
                    else:
                        if strength_score >= 7:
                            operation_suggestion = "目前結構較佳，建議等回調至支撐區（或出現明確紅色動力 + 量能放大）再進場，勝率相對較高。"
                        elif strength_score >= 5:
                            operation_suggestion = "條件普通偏上，具備一定結構性機會，建議等待量能放大 + 紅色動力確認後再考慮輕倉參與，避免追高。"
                        else:
                            operation_suggestion = "目前條件偏弱（追高風險高或缺乏結構性動能），建議先觀望或等待更好時機。"

                    export_text = f"""[Captain Meow 終極全域戰報 - {target}]
    **【一、 基礎動能與風控】**
    - 現價: ${current_price:.2f}
    - 14日波動率(ATR): ${atr_14:.2f}
    - 系統停損價: ${stop_loss_price:.2f}
    - 5分鐘巨鯨探測: {'🔥 發現巨鯨爆量' if whale_detected else '🧊 水面平靜'}

    **【二、 籌碼與盲盒防禦】**
    - 財報核彈狀態: {earnings_msg}
    - 做空流通比例: {short_percent*100:.2f}% | 平倉天數: {short_ratio}

    {options_str}

    **【三、 宏觀資金防禦 (近5日板塊輪動)】**
    {macro_export_str}

    **資金輪動對 {target} 的判斷：** 
    {macro_judgment}

    **【四、 1-3日實力評分】**
    - 評分: **{strength_score}/10**
    - 得分理由: {', '.join(strength_reasons) if strength_reasons else '無明顯加分項'}

    **【五、 做空與軋空評估】**
    - 做空流通比例: {short_percent*100:.2f}%
    - 平倉天數: {short_ratio}
    - 軋空潛力評估: {squeeze_potential}

    **【六、 初步操作建議】**
    {operation_suggestion}

    「情報官，請直接且結構化地冷酷分析上述全域數據（拒絕任何模糊或過度樂觀的說法）：
    1. **宏觀資金流匹配度**：目前資金輪動對這檔股票是否真正有利？為什麼？
    2. **1-3日操作劇本**：給出明確的進場條件、進場區間、第一目標價、第二目標價、止損價，以及適合目前資金規模的倉位建議（總資金為0時請給出使用總資金的百分比，一次過 All-in 模式）。
    3. **最壞劇本與風險控管**：若持倉1-3日，最大的崩潰風險是什麼？如何提前發現並防範？
    4. **最終判斷**：Buy / Watch / Skip，並用一句話說明核心理由。

    請用表格呈現關鍵數據與情境，用 bullet points 列出執行步驟。重點放在『這檔股票在接下來1-3天是否有足夠實力繼續上漲』。」
    """
                    st.code(export_text, language="markdown")

            except Exception as e:
                st.error(f"分析過程發生錯誤：{e}")
    else:
        st.info("請在左側輸入股票代碼後按 Enter 開始分析。")


