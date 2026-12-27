import streamlit as st
from utils import QRGenerator
import os
import base64
import io

# Helper to convert PIL image to base64 for HTML embedding
def pil_to_base64(img):
    buffered = io.BytesIO()
    img.save(buffered, format="PNG")
    return base64.b64encode(buffered.getvalue()).decode()

# --- LINK PREVIEW (SEO/OG TAGS) ---
TITLE = "BO-LAB: AI Hub | 个人智选应用空间"
DESCRIPTION = "Premium Intelligence Workspace | พื้นที่แอปพลิเคชันอัจฉริยะ"

st.set_page_config(
    page_title=TITLE,
    page_icon="🔮",
    layout="wide",
)

# Meta Tag Hack for Scrapers (LINE/FB/WeChat)
# This raw HTML is placed as early as possible in the body.
st.markdown(f"""
    <div style="display:none;">
        <title>{TITLE}</title>
        <meta name="description" content="{DESCRIPTION}">
        <meta property="og:title" content="{TITLE}">
        <meta property="og:description" content="{DESCRIPTION}">
        <meta property="og:type" content="website">
    </div>
""", unsafe_allow_html=True)

# Custom Styling (The WOW Factor)
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;700;900&display=swap');

    /* Hide Streamlit Stuff */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}
    
    /* Premium Dark Gradient Background */
    .stApp {{
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        font-family: 'Outfit', sans-serif;
    }}
    
    /* Floating Particles Effect */
    .stApp::before {{
        content: '';
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-image: 
            radial-gradient(circle at 20% 80%, rgba(233, 69, 96, 0.15) 0%, transparent 50%),
            radial-gradient(circle at 80% 20%, rgba(243, 148, 34, 0.1) 0%, transparent 40%),
            radial-gradient(circle at 40% 40%, rgba(52, 152, 219, 0.08) 0%, transparent 30%);
        pointer-events: none;
        z-index: 0;
    }}
    
    /* Responsive Hero Title - Light on Dark */
    .hero-title {{
        background: linear-gradient(90deg, #e94560, #f39422, #e94560);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 900;
        font-size: clamp(2.5rem, 8vw, 4rem);
        text-align: center;
        margin-top: 30px;
        letter-spacing: -1.5px;
        animation: shine 3s linear infinite;
    }}
    @keyframes shine {{
        to {{ background-position: 200% center; }}
    }}
    
    .hero-subtitle {{
        text-align: center; 
        color: rgba(255,255,255,0.7); 
        margin-bottom: 50px; 
        font-size: 1.1em;
        font-weight: 400;
    }}

    /* Glassmorphism Card - Normal Size */
    .html-card {{
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 22px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
        margin-bottom: 20px;
        border: 1px solid rgba(255, 255, 255, 0.2);
        position: relative;
        overflow: hidden;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }}
    .html-card:hover {{
        transform: translateY(-5px);
        box-shadow: 0 12px 40px 0 rgba(31, 38, 135, 0.12);
        background: rgba(255, 255, 255, 0.75);
    }}
    
    /* Background watermark effect */
    .bg-image-watermark {{
        position: absolute;
        top: -10px;
        right: -10px;
        width: 140px;
        opacity: 0.15;
        transform: rotate(15deg);
        pointer-events: none;
        z-index: 0;
    }}
    .bg-icon-watermark {{
        position: absolute;
        top: -10px;
        right: -10px;
        font-size: 6em;
        opacity: 0.08;
        transform: rotate(15deg);
        pointer-events: none;
    }}

    .card-header {{
        display: flex;
        flex-direction: row;
        align-items: center;
        gap: 20px;
        position: relative;
        z-index: 2;
    }}
    
    .qr-container {{
        flex: 0 0 100px; 
        width: 100px;
        background: white;
        padding: 5px;
        border-radius: 12px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.03);
    }}
    .qr-img {{ width: 100%; border-radius: 8px; }}
    
    .info-container {{ flex: 1; min-width: 0; }}
    
    .launch-btn {{
        display: block;
        padding: 12px 0;
        color: white !important;
        text-decoration: none !important;
        border-radius: 14px;
        font-weight: 700;
        text-align: center;
        width: 100%;
        margin-top: 20px;
        font-size: 1em;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        transition: all 0.2s ease;
        position: relative;
        z-index: 3;
    }}
    .launch-btn:hover {{
        opacity: 0.9;
        filter: brightness(1.05);
        box-shadow: 0 6px 20px rgba(0,0,0,0.15);
    }}

    
    .card-cat-badge {
        display: inline-block;
        font-size: 0.74em;
        padding: 2px 8px;
        border-radius: 6px;
        background: rgba(0, 0, 0, 0.05);
        color: #666;
        font-weight: 700;
        margin-top: 6px;
        letter-spacing: 0.2px;
    }

    .desc-box {{
        background-color: rgba(245, 245, 245, 0.8);
        border-radius: 12px;
        padding: 12px;
        margin-top: 12px;
        font-size: 0.85em;
        color: #444;
        line-height: 1.5;
        border-left: 3px solid #ddd;
        position: relative;
        z-index: 2;
    }}

    /* Contact Section Premium */
    .contact-card {{
        background: rgba(255, 255, 255, 0.1);
        border-radius: 24px;
        padding: 30px;
        margin-top: 40px;
        border: 1px solid rgba(255,255,255,0.15);
    }}
    
    .contact-title {{
        background: linear-gradient(90deg, #7dd3fc, #38bdf8, #7dd3fc);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 900;
        font-size: clamp(1.3rem, 4vw, 2rem); 
        margin-bottom: 5px;
        animation: shine 3s linear infinite;
    }}
    .contact-subtitle {{
        font-size: 1em;
        color: #ffffff;
        margin-bottom: 20px;
        letter-spacing: 1px;
    }}
    
    /* Section Headers on Dark BG - Vibrant Gradient */
    .section-header {{
        background: linear-gradient(90deg, #e94560, #f39422, #e94560);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 900;
        animation: shine 3s linear infinite;
    }}
    .section-subheader {{
        color: #ffffff;
        font-size: 1em;
    }}
    
    /* Contact Labels - Bright on Dark */
    .contact-label {{
        color: #fff !important;
        font-weight: bold;
        text-align: center;
        margin-bottom: 10px;
    }}
    .email-link {{
        color: #7dd3fc !important;
        text-decoration: none;
        font-weight: bold;
    }}
    .email-link:hover {{
        color: #38bdf8 !important;
        text-decoration: underline;
    }}
</style>
""", unsafe_allow_html=True)

# Hero Header
st.markdown("<h1 class='hero-title'>BO-LAB: AI HUB</h1>", unsafe_allow_html=True)
st.markdown(f"<p class='hero-subtitle'>{DESCRIPTION}</p>", unsafe_allow_html=True)

# Local Disclaimer Note
st.markdown("""
<div style="background: rgba(233,69,96,0.1); border-left: 5px solid #e94560; padding: 15px; border-radius: 10px; margin-bottom: 30px; text-align: center;">
    <p style="color: #fff; margin: 0; font-size: 0.95em;">
        🛡️ <b>NOTICE:</b> Some applications are currently running on <b>Private Local Servers</b> for demonstration only.<br>
        <b>注意：</b>部分标记为“私有运行”的应用目前仅在本地环境演示。如需使用或单独部署，请通过下方联系方式与我取得联系。<br>
        หากคุณสนใจหรือต้องการติดตั้งแอปพลิเคชันส่วนตัวเหล่านี้ กรุณาติดต่อผ่านช่องทางด้านล่าง
    </p>
</div>
""", unsafe_allow_html=True)

# Projects Data
projects = [
    {
        "cat": "quant", "t_en": "Command Center", "t_cn": "战情指挥大屏", "t_th": "แดชบอร์ดควบคุม Command Center",
        "desc_en": "Unified real-time dashboard monitoring Crypto, Forex, Precious Metals, Indices, and ETF bots. Features cyber radar charts, concentric cockpit health gauges, automated Yahoo Finance fetching, and multi-currency ledger tracking.",
        "desc_cn": "独立的智能机器人战情大屏。统一监控加密货币、外汇、贵金属、股指与 ETF 机器人，提供炫酷赛博雷达图、同心圆环健康仪表盘、自适应汇率及出入金账本管理。",
        "desc_th": "แดชบอร์ดศูนย์ควบคุมบอทเทรดรวมแบบเรียลไทม์ ติดตามพอร์ตคริปโต, Forex, โลหะมีค่า, ดัชนีหุ้น และ ETF พร้อมแสดงผลแผนภูมิต้นไม้, เกจวัดสุขภาพ 3 มิติ และระบบบันทึกบัญชีอัตโนมัติ",
        "url": "#", "is_local": True,
        "icon": "📡", "color": "#e056fd", "bg": "#FDF2F9"
    },
    {
        "cat": "quant", "t_en": "SET Grid Bot", "t_cn": "证券网格交易 Bot", "t_th": "บอทแจ้งเตือนซื้อขายแบบ Grid",
        "desc_en": "Telegram bot for grid-style price monitoring on SET securities. Auto alerts for buy/sell/take-profit with pyramid sizing. Supports custom budget, trade recording & Excel import.",
        "desc_cn": "基于 Telegram 的证券网格交易监控机器人。自动推送买入/卖出/止盈信号，支持金字塔仓位管理、自定义预算、交易记录与 Excel 导入。",
        "desc_th": "บอท Telegram สำหรับติดตามราคาหลักทรัพย์ในตลาด SET แบบ Grid แจ้งเตือนซื้อ/ขาย/ทำกำไรอัตโนมัติ พร้อมระบบจัดการกระสุน, บันทึกการซื้อขาย และนำเข้าจาก Excel",
        "url": "#", "is_local": True,
        "icon": "📈", "color": "#0984e3", "bg": "#EBF5FB"
    },
    {
        "cat": "quant", "t_en": "cTrader AI Grid Bot", "t_cn": "cTrader AI 智能外汇网格机器人", "t_th": "บอทเทรด Forex cTrader AI",
        "desc_en": "Bi-directional intelligent grid hedging for Forex (EUR/USD) with micro-lot support (0.01 lot) and leverage up to 1:500. Designed for small-capital robust arbitrage.",
        "desc_cn": "专为外汇市场（EUR/USD等）设计的智能双向对冲与轻量杠杆交易系统。支持0.01微型手起步，支持1:500高杠杆，低保证金稳健套利。",
        "desc_th": "ระบบเทรด Forex (EUR/USD) แบบ Grid อัจฉริยะสองทิศทาง รองรับ Micro-lots (0.01) เลเวอเรจสูงสุด 1:500 สำหรับทำกำไรส่วนต่างด้วยเงินทุนต่ำอย่างมั่นคง",
        "url": "#", "is_local": True,
        "icon": "💹", "color": "#2ecc71", "bg": "#EAF2F8"
    },
    {
        "cat": "quant", "t_en": "Base Flash-Strike", "t_cn": "Base 闪电对冲套利", "t_th": "บอทจำลองทำกำไร Base Flash-Strike",
        "desc_en": "High-velocity multi-DEX concentrated liquidity arbitrage engine on Base Mainnet. Integrates Aerodrome Slipstream, dynamic token discovery, and optimized smart contracts.",
        "desc_cn": "部署于 Base 主网的高性能多DEX集中流动性套利系统。支持 Aerodrome Slipstream、动态 Token 发现机制与定制的 Solidity 闪电贷智能合约。",
        "desc_th": "บอทจำลองและเทรด Arbitrage บนเครือข่าย Base ตรวจจับราคาส่วนต่างแบบ Real-time ระหว่าง Slipstream, Uniswap V3 และ V2 พร้อมยิงผ่านสัญญาอัจฉริยะ",
        "url": "#", "is_local": True,
        "icon": "🏹", "color": "#e74c3c", "bg": "#FDEDEC"
    },
    {
        "cat": "quant", "t_en": "Crypto Auto-Bot", "t_cn": "加密货币自动交易 Bot", "t_th": "บอทเทรดคริปโตอัตโนมัติ",
        "desc_en": "Automated trading engine for Binance TH (BTC/THB). Real-time price tracking via WebSockets, AI evaluation, and automated order execution. Features Telegram alerts and position management.",
        "desc_cn": "高效的加密货币自动交易引擎。通过 WebSockets 实时追踪价格，内置 AI 策略评估与订单执行，支持 Telegram 通知与仓位管理。",
        "desc_th": "เครื่องมือเทรดคริปโตอัตโนมัติสำหรับ Binance TH ติดตามราคาผ่าน WebSocket, ประเมินด้วย AI และส่งคำสั่งซื้อขายอัตโนมัติ พร้อมแจ้งเตือนผ่าน Telegram",
        "url": "#", "is_local": True,
        "icon": "⚡", "color": "#f39c12", "bg": "#FEF5E7"
    },
    {
        "cat": "quant", "t_en": "cTrader AI Indices Grid Bot", "t_cn": "cTrader AI 智能股指网格机器人", "t_th": "บอทเทรดดัชนี cTrader AI",
        "desc_en": "cTrader-based index grid trading engine targeting US and European stock indices (NAS100, SPX500, US30). Implements ATR-based dynamic spacing, asymmetric hedge ratios, and spread protection.",
        "desc_cn": "基于 cTrader 的股指网格交易系统。专门针对纳指 (NAS100)、标普 (SPX500) 等主流指数，支持自适应 ATR 间距、动态对冲机制及暴跌断路保护。",
        "desc_th": "บอทเทรดดัชนี cTrader แบบ Grid มุ่งเน้นดัชนีหุ้นหลัก (NAS100, SPX500, US30) พร้อมระบบปรับระยะกริดอัตโนมัติตามความผันผวน (ATR) และการป้องกันค่าสเปรด",
        "url": "#", "is_local": True,
        "icon": "🏛️", "color": "#0abde3", "bg": "#EAF9FD"
    },
    {
        "cat": "quant", "t_en": "cTrader AI Precious Metals Grid Bot", "t_cn": "cTrader AI 智能贵金属网格机器人", "t_th": "บอทเทรดโลหะมีค่า cTrader AI",
        "desc_en": "cTrader-based precious metals trading system optimized for XAUUSD (Gold). Employs micro-lot precision, symmetry indicators, and a counter-hedge riposte engine to withstand high volatility.",
        "desc_cn": "基于 cTrader 的贵金属网格交易系统。针对黄金 (XAUUSD) 的高波动特性进行深度优化，利用微型仓位控制与双向对冲利刃引擎进行稳健套利。",
        "desc_th": "บอทเทรดโลหะมีค่า (ทองคำ XAUUSD) บน cTrader ออกแบบมาสำหรับรับมือกับความผันผวนสูง ด้วยการจัดการความเสี่ยงแบบ Micro-lots และบอทคู่อะล็อกสองทิศทาง",
        "url": "#", "is_local": True,
        "icon": "🪙", "color": "#e1b12c", "bg": "#FCF8E9"
    },
    {
        "cat": "quant", "t_en": "DeFx-Quant Bot", "t_cn": "DeFx-Quant AI 链上量化对冲机器人", "t_th": "บอทเทรดคริปโตและ RWA DeFx-Quant",
        "desc_en": "Automated quantitative trading system on Robinhood Chain (Arbitrum L2). Features Brain-Spinal Cord-Shield architecture, AI-driven strategy switching (Gemini API), and O(1) microsecond risk protection for RWA and crypto assets.",
        "desc_cn": "运行于 Arbitrum L2/Robinhood Chain 的全自动量化套利系统。采用“大脑-脊髓-盾牌”三层架构，结合 Gemini AI 动态策略预测与微秒级风控保护。",
        "desc_th": "ระบบเทรดคริปโตและ RWA อัตโนมัติบน Robinhood Chain (Arbitrum L2) ด้วยสถาปัตยกรรม Brain-Spinal Cord-Shield พร้อม AI Gemini ประเมินกลยุทธ์และระบบป้องกันความเสี่ยง",
        "url": "#", "is_local": True,
        "icon": "🧬", "color": "#70a1ff", "bg": "#EAF2FF"
    },
    {
        "cat": "quant", "t_en": "cTrader FTMO 200K Unified", "t_cn": "FTMO 200K 三旗舰统一量化引擎", "t_th": "บอทเทรดรวม FTMO 200K (DE40/ทองคำ/EURUSD)",
        "desc_en": "Single-container unified risk and execution architecture combining DE40, XAUUSD, and EURUSD on Kernel v7.16.1. Features decoupled QuoteRouter, isolated SymbolActor plugins, SQLite WAL persistence, and read-only PWA telemetry.",
        "desc_cn": "单容器三旗舰统一风控与执行架构，整合德指 (DE40)、黄金 (XAUUSD) 与欧美 (EURUSD)。基于只读共享内核 v7.16.1、隔离插件架构、WAL 持久化及专属 PWA 只读遥测控制台。",
        "desc_th": "สถาปัตยกรรมบริหารความเสี่ยงและเทรดรวม 3 สินทรัพย์หลัก (DE40, ทองคำ XAUUSD, EURUSD) บน Kernel v7.16.1 พร้อมระบบแยกโมดูลอิสระและหน้าปัด PWA แบบอ่านอย่างเดียว",
        "url": "#", "is_local": True,
        "icon": "🏆", "color": "#b8860b", "bg": "#FDF8EC"
    },
    {
        "cat": "ai_edu", "t_en": "TalkMate (Prototype)", "t_cn": "智能外语对话 (原型半成品)", "t_th": "TalkMate (ต้นแบบ)",
        "desc_en": "[Prototype · Paused] AI-powered language learning concept for practicing Thai, Chinese, and English with an AI tutor. Kept as a marker for future development.",
        "desc_cn": "【原型半成品 · 暂存待续】基于 AI 的泰/中/英外语对话学习平台原型，当前保留作记号，后续有需求再继续完善。",
        "desc_th": "[ต้นแบบ · พักการพัฒนา] แพลตฟอร์มฝึกภาษาไทย จีน และอังกฤษด้วย AI เก็บไว้เป็นหมุดหมายสำหรับพัฒนาต่อในอนาคต",
        "url": "#", "is_local": True,
        "icon": "🗣️", "color": "#6c5ce7", "bg": "#F5F3FF"
    },
    {
        "cat": "ai_edu", "t_en": "Grade 2 Writing I", "t_cn": "二年级上册写字表", "t_th": "ฝึกเขียนไทย เทอม 1",
        "desc_en": "Supportive digital writing practice for school students.",
        "desc_cn": "小学语文二年级上册电子写字表，随时随地练习笔画与发音。",
        "desc_th": "ตารางฝึกเขียนแบบดิจิทัลสำหรับนักเรียนประถม ฝึกฝนได้ทุกที่ทุกเวลา",
        "url": "https://kelvinbo-rgb.github.io/Year2.1-Chinese/",
        "icon": "✍️", "color": "#1abc9c", "bg": "#F0FFFE"
    },
    {
        "cat": "ai_edu", "t_en": "Grade 2 Writing II", "t_cn": "二年级下册写字表", "t_th": "ฝึกเขียนไทย เทอม 2",
        "desc_en": "Digital writing practice for Grade 2 (Term 2) students. Features stroke animation, pronunciation guide, and interactive quizzes.",
        "desc_cn": "小学语文二年级下册电子生字小助手，支持动态笔顺展示、标准朗读及课后小测试。",
        "desc_th": "ตารางฝึกเขียนอักษรจีนดิจิทัลสำหรับนักเรียนประถมปีที่ 2 (เทอม 2) พร้อมตัวอย่างการขีด, การออกเสียง และแบบทดสอบ",
        "url": "https://kelvinbo-rgb.github.io/Year2.2-Chinese/",
        "icon": "📖", "color": "#10ac84", "bg": "#EBFDF9"
    },
    {
        "cat": "ai_edu", "t_en": "Read It! 200 (Book 1)", "t_cn": "Read It! 200 英语原声领读", "t_th": "ผู้ช่วยฝึกอ่านอังกฤษ Read It! 200",
        "desc_en": "Interactive English reading helper for NE Build & Grow 'Read It! 200 · Book 1' (16 units, 294 aligned sentences). Features official textbook audio, Echo Mode, tap-to-define IPA phonics cards, Chinese audio companions, and word quizzes.",
        "desc_cn": "配套《Read It! 200 · Book 1》的英语点句领读与词汇跟读小助手（全书 16 单元 294 句）。支持官方原声毫秒级对齐、跟读停顿、逐词音标拼读、中文母语伴听及单词小测验。",
        "desc_th": "ผู้ช่วยฝึกอ่านภาษาอังกฤษตามบทเรียน Read It! 200 (16 บท 294 ประโยค) พร้อมเสียงต้นฉบับ โหมดอ่านตาม แตะดูคำศัพท์พร้อมสัทศาสตร์ และแบบทดสอบคำศัพท์",
        "url": "https://kelvinbo-rgb.github.io/ReadIt200-Book1/", "is_local": False,
        "icon": "📘", "color": "#1E6091", "bg": "#EEF6FC"
    },
    {
        "cat": "ai_edu", "t_en": "Thai Literature P.4", "t_cn": "泰国小学四年级泰语课文领读", "t_th": "วรรณคดีลำนำ ป.4 (ฝึกอ่านไทย)",
        "desc_en": "Interactive Thai literature reading companion for Grade 4 (7 classic lessons & 56 key vocabulary words). Features sentence-by-sentence Thai narration, echo pauses, syllable breakdown, Chinese audio explanations, and vocab quizzes.",
        "desc_cn": "泰国教育部小学四年级泰语文学课本《วรรณคดีลำนำ ป.4》配套领读小助手（全册 7 课与 56 个核心词）。支持泰语逐句领读、跟读停顿、读音拆解、中文伴听讲解与词汇测验。",
        "desc_th": "แอปช่วยฝึกอ่านวรรณคดีลำนำ ป.4 (ครบ 7 บทเรียนและ 56 คำศัพท์) รองรับการอ่านออกเสียงทีละประโยค แยกคำอ่าน คำแปลเสียงภาษาจีน และแบบทดสอบคำศัพท์",
        "url": "https://kelvinbo-rgb.github.io/Thai-Wannakhadi-P4/", "is_local": False,
        "icon": "🇹🇭", "color": "#C05621", "bg": "#FFF5EE"
    },
    {
        "cat": "business", "t_en": "AI Store Manager", "t_cn": "AI 连锁店长 (KDS)", "t_th": "ผู้จัดการร้าน AI",
        "desc_en": "Production-ready AI shop manager with KDS tablet UI, AI polish, and real-time revenue stats, designed to pair with the QR Menu ordering system. [Showcase Only]",
        "desc_cn": "已开发完毕可实用的 AI 门店管理助手（KDS 平板看板、AI 指令润色、实时营收核算），与 QR Menu 扫码点单系统配套联用。目前仅作展示，启用后再开放入口。",
        "desc_th": "ระบบจัดการร้านค้า AI ที่พัฒนาพร้อมใช้งานจริง (หน้าจอ KDS, สรุปรายได้) ออกแบบเพื่อใช้คู่กับระบบสั่งอาหาร QR Menu [แสดงตัวอย่างเท่านั้น]",
        "url": "#", "is_local": True,
        "icon": "👨‍🍳", "color": "#6c5ce7", "bg": "#F5F3FF"
    },
    {
        "cat": "business", "t_en": "Bar-POS-Lite", "t_cn": "Bar-POS-Lite 极简酒吧收银", "t_th": "ระบบจัดการบาร์ Bar-POS-Lite",
        "desc_en": "Lightweight touch-friendly Web POS for cocktail bars and craft pubs. Features Open Tabs, EMVCo PromptPay dynamic QR, inventory risk audit, and real-time Telegram sales alerts.",
        "desc_cn": "专为鸡尾酒吧、清吧、精酿酒馆打造的轻量触屏 Web POS。支持流动桌台挂单 (Open Tabs)、PromptPay 动态码收银、员工库存盘点与 Telegram 实时风控播报。",
        "desc_th": "ระบบ POS สำหรับบาร์ค็อกเทลและผับ รองรับระบบเปิดบิลโต๊ะ (Open Tabs), รับชำระผ่าน PromptPay QR ไดนามิก, ตรวจนับสต็อก และแจ้งเตือนยอดขายผ่าน Telegram แบบเรียลไทม์",
        "url": "#", "is_local": True,
        "icon": "🍸", "color": "#fd79a8", "bg": "#FDF2F7"
    },
    {
        "cat": "business", "t_en": "BOLAB Ledger", "t_cn": "BOLAB 智能账本", "t_th": "สมุดบัญชีอัจฉริยะ BOLAB",
        "desc_en": "Smart, lightweight, multi-dimensional web accounting platform (Thai default, EN/CN supported). Features personal, shop, and shared modes, multi-currency (THB, CNY, USD), Chart.js analytics, and standalone local mode with JSON/CSV import & backup.",
        "desc_cn": "高效美观的多维度多币种记账平台（默认泰语，支持中英切换）。提供个人账本、实用小店与共享模式，支持 THB/CNY/USD 汇率核算、Chart.js 可视化报表及独立本地 JSON/CSV 导入导出备份。",
        "desc_th": "แพลตฟอร์มบันทึกรายรับ-รายจ่ายอัจฉริยะ (ค่าเริ่มต้นภาษาไทย รองรับอังกฤษ/จีน) โหมดส่วนตัว ร้านค้า และโหมดแชร์ รองรับ THB/CNY/USD กราฟ Chart.js พร้อมนำเข้าและสำรองข้อมูล JSON/CSV",
        "url": "https://ledger.bolab.online", "is_local": False,
        "icon": "📒", "color": "#00b894", "bg": "#E8F8F5"
    },
    {
        "cat": "business", "t_en": "BOLAB CRM", "t_cn": "BOLAB CRM 客户档案", "t_th": "ระบบจัดการลูกค้า BOLAB CRM",
        "desc_en": "Production-ready trilingual (ZH/EN/TH) client dossier & business interaction CRM for cross-border enterprises in Thailand. Features instant multilingual search, phone last-4 lookup, PromptPay QR, business timeline ledger, multi-tenant isolation, and offline PWA.",
        "desc_cn": "专为泰国及中泰跨境出海企业打造的实用中英泰三语客户档案与业务管理系统。支持三语姓名与手机后四位秒搜、PromptPay 收款码、全周期往来时间轴、多租户数据隔离及离线 PWA。",
        "desc_th": "ระบบจัดการฐานข้อมูลลูกค้าและประวัติธุรกิจ 3 ภาษา (ไทย/จีน/อังกฤษ) พร้อมใช้งานจริง รองรับค้นหาด่วน ค้นหาด้วยเลขท้ายเบอร์โทร PromptPay QR ไทม์ไลน์ธุรกิจ และใช้งานแบบ PWA",
        "url": "https://bolab-crm-801747964604.asia-southeast1.run.app", "is_local": False,
        "icon": "📇", "color": "#4834d4", "bg": "#F0EEFA"
    },
    {
        "cat": "business", "t_en": "BOLAB Mail Hub", "t_cn": "BOLAB 企业智能邮件中枢", "t_th": "ระบบศูนย์กลางอีเมล BOLAB Mail Hub",
        "desc_en": "Zero-cost programmable enterprise mail hub for @bolab.online built on Cloudflare Workers, Email Routing, D1, and Workers AI. Delivers instant Simplified Chinese email summaries, Telegram interactive reply drafts, and authenticated REST sending APIs. [Private Infrastructure]",
        "desc_cn": "面向 @bolab.online 的可编程企业邮箱与发信中枢（Cloudflare Workers + D1 + Workers AI）。提供多前缀分流转发、任意语种邮件简体中文 AI 摘要、Telegram 交互式回复草稿及全站统一发信 API。",
        "desc_th": "ศูนย์กลางอีเมลอัจฉริยะสำหรับ @bolab.online บน Cloudflare Workers และ D1 พร้อมสรุปอีเมลด้วย AI ร่างคำตอบผ่าน Telegram และระบบ REST API ส่งอีเมลกลาง [ระบบโครงสร้างพื้นฐานภายใน]",
        "url": "#", "is_local": True,
        "icon": "✉️", "color": "#3b82f6", "bg": "#EFF6FF"
    },
    {
        "cat": "business", "t_en": "BOLAB Market", "t_cn": "BOLAB 信任网络集市与社区团购", "t_th": "ตลาด BOLAB (ตลาดเครือข่ายความเชื่อมั่นและซื้อกลุ่ม)",
        "desc_en": "Private trust-network marketplace & community group-buy platform. Features 1-click personal store setup, custom seller pages, trust reviews, BOLAB Wallet, and optional lottery search tools.",
        "desc_cn": "基于信任网络的私域集市与社区团购平台。支持个人/微小商家一键开店、专属落地页、信用评价体系、BOLAB 钱包余额及辅助彩票搜号。",
        "desc_th": "แพลตฟอร์มตลาดเครือข่ายความเชื่อมั่นและซื้อกลุ่มชุมชน รองรับการเปิดร้านค้าส่วนตัว, หน้าเพจผู้ขายแบบกำหนดเอง, ระบบรีวิวเครดิต และเครื่องมือค้นหาเลขหวย",
        "url": "#", "is_local": True,
        "icon": "🛒", "color": "#ff7675", "bg": "#FDEDEC"
    },
    {
        "cat": "life", "t_en": "BOLAB Compare", "t_cn": "BOLAB Compare 泰国电商比价指南", "t_th": "ผู้ช่วยเปรียบเทียบราคา BOLAB Compare",
        "desc_en": "Honest dual-mode Thailand e-commerce shopping guide for Shopee, Lazada, and TikTok Shop. Offers curated 3-tier market budget anchors with buying tips, plus direct cross-platform keyword search—no fabricated live quotes. Trilingual (TH/ZH/EN).",
        "desc_cn": "面向泰国 Shopee、Lazada 与 TikTok Shop 的诚实双模式比价与购物指南。精选好物提供三档市场预算参考与选购要点，并支持跨平台一键直搜（绝不伪造实时报价），支持泰/中/英三语。",
        "desc_th": "คู่มือเปรียบเทียบราคาสินค้าแบบโปร่งใสสำหรับ Shopee, Lazada และ TikTok Shop ในไทย แสดงช่วงงบประมาณ 3 ระดับพร้อมคำแนะนำในการเลือกซื้อ และลิงก์ค้นหาข้ามแพลตฟอร์มโดยตรง (รองรับไทย/จีน/อังกฤษ)",
        "url": "https://price.bolab.online", "is_local": False,
        "icon": "🏷️", "color": "#e17055", "bg": "#FDF3F0"
    },
    {
        "cat": "life", "t_en": "BOLAB Parcel", "t_cn": "BOLAB Parcel 泰国快递智能查询", "t_th": "ศูนย์รวมเช็คพัสดุไทย BOLAB Parcel",
        "desc_en": "Smart Thai parcel tracking hub covering 11 major couriers (Flash, EMS, KEX, J&T, SPX, LEX, etc.) with phone-bound auto lookup, smart tracking number detection, and barcode scanning. Currently integrated inside the private portal pending standalone rollout.",
        "desc_cn": "泰国快递智能查询与包裹中心。覆盖 Flash、EMS、KEX、J&T、SPX、LEX 等 11 大主流快递，支持手机号免输一键查件、智能单号自动识别与面单扫码。目前整合在内部 Portal 中，待后续独立改造启用。",
        "desc_th": "ศูนย์รวมเช็คพัสดุด่วนครอบคลุม 11 ขนส่งชั้นนำในไทย (Flash, EMS, KEX, J&T, SPX ฯลฯ) ตรวจจับเลขอัตโนมัติและค้นหาพัสดุจากเบอร์โทรศัพท์ ปัจจุบันรวมอยู่ใน Portal ภายใน รอเปิดใช้งานแยกภายหลัง",
        "url": "#", "is_local": True,
        "icon": "📦", "color": "#00cec9", "bg": "#EBFBFB"
    },
    {
        "cat": "life", "t_en": "My Social QR Cards", "t_cn": "社交二维码名片墙", "t_th": "การ์ด QR โซเชียลส่วนตัว",
        "desc_en": "Lightweight standalone single-HTML social QR card wall (also integrated inside BOLAB CRM). Supports multi-platform QR cards, fullscreen zoom with 180° flip for face-to-face scanning, wake-lock, dark/light themes, PNG card export/share, and 1-click self-contained HTML export or blank template.",
        "desc_cn": "轻量级独立单页社交二维码名片墙小工具（既可独立离线使用，也已整合进 BOLAB CRM）。支持多平台二维码集中管理、全屏放大与 180° 翻转方便面对面扫码、屏幕常亮、明暗主题切换、名片 PNG 保存分享，以及一键导出独立 HTML 与空白模板。",
        "desc_th": "เครื่องมือรวมการ์ด QR โซเชียลแบบไฟล์ HTML เดี่ยว (ใช้งานแยกแบบออฟไลน์ได้ และรวมอยู่ใน BOLAB CRM) รองรับขยายเต็มจอพร้อมพลิก 180° สำหรับสแกนต่อหน้า เปิดหน้าจอค้างไว้ สลับธีมมืด/สว่าง บันทึกแชร์ภาพ PNG และส่งออกไฟล์ HTML หรือเทมเพลตเปล่าได้ในคลิกเดียว",
        "url": "#", "is_local": True,
        "icon": "🪪", "color": "#0d9488", "bg": "#F0FDFA"
    },
    {
        "cat": "culture", "t_en": "BOLAB Creator Hub", "t_cn": "BOLAB Creator Hub 创作者导航", "t_th": "ศูนย์รวมครีเอเตอร์ BOLAB Creator Hub",
        "desc_en": "Independent knowledge directory and navigation hub for creators and video makers in Thailand (distinct from BOLAB Thailand Daily; shares the creator.bolab.online showcase page with promotion application email templates, no open auto-submission API).",
        "desc_cn": "独立的在泰创作者与自媒体知识库导航中心（与 BOLAB 泰国早报各自独立；共用 creator.bolab.online 页面展示，提供推广申请邮件模板，不开放公开自动接口）。",
        "desc_th": "ศูนย์รวมครีเอเตอร์และคลังความรู้อิสระสำหรับ YouTuber และ TikToker ในไทย (แยกจาก BOLAB ข่าวเช้าไทย ใช้หน้าแสดงผล creator.bolab.online ร่วมกัน พร้อมเทมเพลตอีเมลสมัครโปรโมต ไม่มี API สาธารณะอัตโนมัติ)",
        "url": "https://creator.bolab.online", "is_local": False,
        "icon": "🎥", "color": "#d4af37", "bg": "#FBF8EC"
    },
    {
        "cat": "culture", "t_en": "BOLAB Thailand Daily", "t_cn": "BOLAB 泰国早报 (th-daily-video)", "t_th": "BOLAB ข่าวเช้าไทย",
        "desc_en": "Daily 1-minute practical brief for Thailand & Hua Hin covering visas, daily living, transit, and local updates across YouTube Shorts, Facebook, Instagram, TikTok, and Telegram in English, Thai, and Chinese.",
        "desc_cn": "全泰及华欣生活圈每日 1 分钟实用早报（项目名：th-daily-video），涵盖签证、民生、交通与本地动态，在 YouTube、Facebook、Instagram、TikTok 与 Telegram 矩阵按英/泰/中三语发布。",
        "desc_th": "สรุปข่าวเช้า 1 นาทีที่ใช้ได้จริงทั่วไทยและหัวหิน (โปรเจกต์ th-daily-video) ครอบคลุมวีซ่า ชีวิตประจำวัน การเดินทาง และอัปเดตท้องถิ่น เผยแพร่ผ่าน YouTube, Facebook, Instagram, TikTok และ Telegram ทั้งไทย/อังกฤษ/จีน",
        "url": "https://creator.bolab.online", "is_local": False,
        "icon": "📰", "color": "#e67e22", "bg": "#FEF6EE"
    },
    {
        "cat": "culture", "t_en": "Zhou Yong Poetry Anthology", "t_cn": "一个人的诗经 · 周庸诗集", "t_th": "บทกวีคลาสสิก โจวยง (Zhou Yong Poetry)",
        "desc_en": "Digital poetry collection 'The Book of Songs of One' by Mr. Zhou Yong. Features classical Chinese poems, verses on overseas travels, nostalgic memories, and friendships. Optimized for seniors with large fonts, vertical/horizontal layout, and shareable cards.",
        "desc_cn": "周庸先生毕生诗词集粹《一个人的诗经》，汇聚平生心血，收录客海萍踪、故园情愫、四时清赏与酬唱知交等数百首真迹诗篇。支持大字号适老阅读、横竖排版切换与美图雅卡分享。",
        "desc_th": "รวมบทกวีคลาสสิกอันทรงคุณค่าโดยท่านอาจารย์โจวยง (Zhou Yong) 'คัมภีร์กวีของผู้เดียวดาย' รวบรวมบทกวีจีนดั้งเดิม การเดินทาง และมิตรภาพ ออกแบบเพื่อผู้สูงวัยด้วยตัวอักษรขนาดใหญ่และสลับแนวตั้ง-แนวนอน",
        "url": "https://zhouyong-poetry.zhouyongshiji.workers.dev", "is_local": False,
        "icon": "📜", "color": "#b33939", "bg": "#FDFBF7"
    },
    {
        "cat": "culture", "t_en": "Sanya Sunshine Art Troupe", "t_cn": "三亚阳光爱心艺术团 · 琼泰候鸟", "t_th": "คณะศิลปะซานย่า แสงตะวันและไออุ่น (Sanya Art Troupe)",
        "desc_en": "Sanya Sunshine Art Troupe & Hua Hin Silver Health Club (Inaugural Issue). Celebrating the vibrant artistic spirit, lifestyle medicine practices, and dual-city retirement lifestyle between Sanya, Hainan and Hua Hin, Thailand.",
        "desc_cn": "三亚阳光爱心艺术团与华欣银发健康社（琼泰候鸟创刊号）。依托海南三亚候鸟高知圈层与泰国华欣小院慢养生活，呈现银发艺术风采、康养实践与中泰双城晚年生活纪实。",
        "desc_th": "คณะศิลปะและการแสดงผู้สูงวัยซานย่า-หัวหิน รวบรวมผลงานการแสดง สุขภาพบำบัด และเรื่องราวการใช้ชีวิตวัยเกษียณอันเปี่ยมสุขระหว่างซานย่า (ไหหลำ) และหัวหิน (ไทย)",
        "url": "https://sanya-art-troupe-801747964604.us-west1.run.app", "is_local": False,
        "icon": "🌴", "color": "#991B1B", "bg": "#FDF8F7"
    },
    {
        "cat": "culture", "t_en": "AI Music Video Studio", "t_cn": "AI 数字人演唱 MV 制作", "t_th": "สตูดิโอสร้าง MV เพลงด้วย AI",
        "desc_en": "[Active · Internal Workspace] An AI music video creation pipeline generating identity-consistent vocals and cinematic camera motion from multi-angle portrait photos, with trilingual (EN/CN/TH) social media publishing.",
        "desc_cn": "【持续更新 · 内部工作区】基于真人多角度底照的 AI 音乐 MV 创作流水线，实现锁定人脸与电影感运镜的演唱画面制作，并支持中英泰三语社媒发布。",
        "desc_th": "[กำลังดำเนินการ · เวิร์กสเปซภายใน] ไปป์ไลน์สร้าง MV เพลงด้วย AI จากภาพบุคคลหลายมุมมอง คงเอกลักษณ์ใบหน้าและการเคลื่อนไหวของกล้องอย่างเป็นธรรมชาติ พร้อมการเผยแพร่แบบ 3 ภาษา (อังกฤษ/จีน/ไทย)",
        "url": "#", "is_local": True,
        "icon": "🎬", "color": "#c026d3", "bg": "#FDF4FF"
    },
    {
        "cat": "life", "t_en": "Thai Gold", "t_cn": "泰国黄金行情监控", "t_th": "ทองคำไทย",
        "desc_en": "Real-time monitoring of the Thai gold market and FOREX exchange rates.",
        "desc_cn": "实时监控泰国金价行情与泰铢汇率走势。",
        "desc_th": "ติดตามราคาทองคำไทยและอัตราแลกเปลี่ยนแบบเรียลไทม์",
        "url": "https://gold.bolab.online", "is_local": False,
        "icon": "🥇", "color": "#f1c40f", "bg": "#FFFDF0"
    },
    {
        "cat": "life", "t_en": "Thai Lottery", "t_cn": "泰国彩票数据分析", "t_th": "หวยไทย",
        "desc_en": "AI-assisted statistical model and data dashboard for Thai lottery analysis.",
        "desc_cn": "基于历史大数据与 AI 统计模型的泰国彩票数据分析工具。",
        "desc_th": "เครื่องมือวิเคราะห์และสถิติเลขหวยไทยด้วย AI",
        "url": "https://lottery.bolab.online", "is_local": False,
        "icon": "🎰", "color": "#e74c3c", "bg": "#FFF0F0"
    },
    {
        "cat": "ai_edu", "t_en": "Tarot Spreads", "t_cn": "塔罗牌阵", "t_th": "ไพ่ยิปซี",
        "desc_en": "Spiritual guidance via card spreads with live interpretation. [Commercial Project]",
        "desc_cn": "【付费项目】每日塔罗指引，真人解析，帮助您探索内心。先免费体验吧。",
        "desc_th": "เริ่มต้นวันใหม่ด้วยคำทำนาย ไพ่ยิปซีเพื่อค้นหาคำตอบและแนวทางชีวิต",
        "url": "https://kelvinbo-rgb.github.io/hong-tarot/TAROT.html",
        "icon": "🔮", "color": "#9b59b6", "bg": "#FAF5FF"
    },
    {
        "cat": "life", "t_en": "Thai FX Assistant", "t_cn": "泰铢汇率助手", "t_th": "ผู้ช่วยอัตราแลกเปลี่ยน",
        "desc_en": "Intelligent LINE assistant for exchange rates. Command 'Rate'.",
        "desc_cn": "泰铢汇率 AI 智导。在 LINE 中发送指令“汇率”即可获取实时兑换行情。",
        "desc_th": "ผู้ช่วยอัจฉริยะด้านอัตราแลกเปลี่ยน พิมพ์คำสั่ง 'Rate' เพื่อตรวจสอบราคาแบบทันที",
        "url": "https://line.me/R/ti/p/%40282yqodu",
        "icon": "🤖", "color": "#2980b9", "bg": "#F0F8FF"
    },
    {
        "cat": "business", "t_en": "PP-Pay Business", "t_cn": "PromptPay 商业收银", "t_th": "ระบบ PromptPay รับชำระ",
        "desc_en": "Custom amount collection tool with automatic slip verification.",
        "desc_cn": "【付费项目】支持自定义金额的 PromptPay 收款工具，内置回执自动核验功能。",
        "desc_th": "เครื่องมือรับชำระเงินที่กำหนดราคาได้เอง พร้อมระบบตรวจสอบสลิปอัตโนมัติ",
        "url": "https://pay.bolab.online",
        "icon": "💳", "color": "#27ae60", "bg": "#F4FFF8",
        "local_icon": "PromptPay.png"
    },
    {
        "cat": "life", "t_en": "Visa Butler", "t_cn": "智能签证管家", "t_th": "ผู้ช่วยขอวีซ่าอัจฉริยะ",
        "desc_en": "Global visa & document manager (v12.0) with standalone PIN auth, private photo archive, custom documents, Google Docs auto-sync, 5-language UI (EN/ZH/DE/RU/JP), and Telegram alerts for passport expiry, visa renewals, and 90-day reporting.",
        "desc_cn": "全球签证与证件管家（v12.0）：支持独立 PIN 登录、私有加密照片归档、自定义证件管理、Google Docs 自动同步、5 语种切换（英/中/德/俄/日），以及护照过期、签证续签与 90 天报到 Telegram 预警。",
        "desc_th": "ผู้ช่วยจัดการวีซ่าและเอกสารเดินทางระดับโลก (v12.0) เข้าสู่ระบบด้วย PIN แยกอิสระ คลังภาพเอกสารส่วนตัว ซิงค์ Google Docs อัตโนมัติ รองรับ 5 ภาษา พร้อมแจ้งเตือนพาสปอร์ต วีซ่า และรายงานตัว 90 วันผ่าน Telegram",
        "url": "https://visa.bolab.online",
        "icon": "🛂", "color": "#8e44ad", "bg": "#F5EEF8"
    },
    {
        "cat": "life", "t_en": "Form Wizard", "t_cn": "智能表单向导 (私有)", "t_th": "ตัวช่วยสร้างแบบฟอร์ม",
        "desc_en": "Smart form generator for any purpose. [Private Only]",
        "desc_cn": "万能智能表单生成器。该项目目前仅提供私有化部署测试。",
        "desc_th": "เครื่องมือสร้างแบบฟอร์มอัจฉริยะ [สำหรับการติดตั้งส่วนตัวเท่านั้น]",
        "url": "#", "is_local": True,
        "icon": "📝", "color": "#16a085", "bg": "#E8F8F5"
    },
    {
        "cat": "ai_edu", "t_en": "Amulet Monitor Pro", "t_cn": "佛牌监控 (AI 专业版)", "t_th": "Amulet Monitor Pro (AI)",
        "desc_en": "Advanced AI tracking with Gemini Pro, personal dashboard, and Telegram alerts. [Private Only]",
        "desc_cn": "基于 Gemini Pro AI 的专业佛牌监控系统，提供专属面板与实时推送。【私有运行，暂不对外开放链接】",
        "desc_th": "ระบบติดตามพระเครื่องอัจฉริยะด้วย AI Gemini Pro พร้อมแดชบอร์ดส่วนตัวและแจ้งเตือนผ่าน Telegram [สำหรับใช้งานส่วนตัวเท่านั้น]",
        "url": "#", "is_local": True,
        "icon": "🛡️", "color": "#d35400", "bg": "#FDF2E9"
    },
    {
        "cat": "business", "t_en": "PP-Pay Global", "t_cn": "全球聚合支付 (私有)", "t_th": "ระบบรวมการชำระเงินทั่วโลก",
        "desc_en": "Enterprise payment gateway middleware. [Private Only]",
        "desc_cn": "企业级聚合支付中台。该项目目前暂停公共访问，仅供私有测试。",
        "desc_th": "ระบบรวมการชำระเงินระดับองค์กร [สำหรับการติดตั้งส่วนตัวเท่านั้น]",
        "url": "#", "is_local": True,
        "icon": "🌐", "color": "#2c3e50", "bg": "#ECF0F1"
    },
    {
        "cat": "ai_edu", "t_en": "MyAI Local Chat", "t_cn": "本地 AI 聊天机器人", "t_th": "แชทบอท AI ท้องถิ่น",
        "desc_en": "Private AI assistant using LM Studio models and local Whisper voice transcription.",
        "desc_cn": "私有化 AI 助手，基于 LM Studio 本地模型，支持语音转文字与多语种交互。",
        "desc_th": "ผู้ช่วย AI ส่วนตัวโดยใช้โมเดล LM Studio และการถอดเสียง Whisper ท้องถิ่น",
        "url": "#", "is_local": True,
        "icon": "🛸", "color": "#6c5ce7", "bg": "#EBEDEF"
    },
    {
        "cat": "life", "t_en": "LINE Accounting Bot", "t_cn": "LINE 记账机器人 (私有)", "t_th": "บอทบัญชี LINE",
        "desc_en": "Private accounting bot for groups with Google Sheets sync. [Private Only]",
        "desc_cn": "基于 LINE 群组的私有记账机器人。该项目目前仅供私有化演示。",
        "desc_th": "บอทบัญชีส่วนตัวในกลุ่ม LINE [สำหรับการติดตั้งส่วนตัวเท่านั้น]",
        "url": "#", "is_local": True,
        "icon": "📊", "color": "#00b900", "bg": "#ECF0F1"
    },
    {
        "cat": "business", "t_en": "QR Menu", "t_cn": "扫码点单系统 (私有)", "t_th": "ระบบสั่งอาหาร QR",
        "desc_en": "Digital QR code menu and ordering system for restaurants. [Private Only]",
        "desc_cn": "专业餐饮扫码点单系统。目前仅供私有化部署演示。",
        "desc_th": "ระบบสั่งอาหารผ่าน QR Code สำหรับร้านอาหาร รองรับหลายสาขา พร้อมระบบจัดการออเดอร์",
        "url": "#", "is_local": True,
        "icon": "🍴", "color": "#e67e22", "bg": "#FBEEE6"
    }
]

# --- CATEGORY & SEARCH CONTROLS ---
cat_labels = {
    "all": ("🌟 All · 全部应用 · ทั้งหมด", len(projects)),
    "quant": ("📈 Quant · 量化交易 · บอทเทรด", len([p for p in projects if p.get("cat") == "quant"])),
    "business": ("💼 Business · 商业收银 · ธุรกิจ & POS", len([p for p in projects if p.get("cat") == "business"])),
    "life": ("🇹🇭 Life · 生活实用 · ใช้ชีวิตในไทย", len([p for p in projects if p.get("cat") == "life"])),
    "culture": ("📜 Culture · 文化展馆 · วัฒนธรรม", len([p for p in projects if p.get("cat") == "culture"])),
    "ai_edu": ("🤖 AI & Edu · AI 与智趣 · AI & เรียนรู้", len([p for p in projects if p.get("cat") == "ai_edu"]))
}

cat_col, search_col, live_col = st.columns([2.5, 2.5, 1.4])

with cat_col:
    selected_cat = st.selectbox(
        "Category · 分类导航 · หมวดหมู่",
        options=list(cat_labels.keys()),
        format_func=lambda k: f"{cat_labels[k][0]} ({cat_labels[k][1]})"
    )

with search_col:
    search_query = st.text_input(
        "Search · 搜索项目 · ค้นหา",
        placeholder="Search / 搜索关键词 / ค้นหา (Read It, POS, Quant...)"
    ).strip().lower()

with live_col:
    st.write("") # vertical spacing
    live_only = st.checkbox("🌐 Live Only · 仅看公开 · ออนไลน์", value=False)

# Filtering logic
filtered_projects = []
for p in projects:
    if selected_cat != "all" and p.get("cat") != selected_cat:
        continue
    if live_only and p.get("is_local", False):
        continue
    if search_query:
        match_str = f"{p['t_en']} {p['t_cn']} {p['t_th']} {p['desc_en']} {p['desc_cn']} {p['desc_th']}".lower()
        if search_query not in match_str:
            continue
    filtered_projects.append(p)

st.markdown(
    f"<div style='color: rgba(255,255,255,0.7); margin-bottom: 25px; font-size: 0.9em;'>"
    f"Showing <b>{len(filtered_projects)}</b> / <b>{len(projects)}</b> · 当前展示 <b>{len(filtered_projects)}</b> / <b>{len(projects)}</b> · แสดง <b>{len(filtered_projects)}</b> / <b>{len(projects)}</b>"
    f"</div>",
    unsafe_allow_html=True
)

if not filtered_projects:
    st.info("No matching projects found. / 未找到匹配的项目，请尝试切换分类或关闭“仅看公开”。 / ไม่พบโปรเจกต์ที่ตรงกัน")

# Grid Layout
cols = st.columns(2)

for i, p in enumerate(filtered_projects):
    col = cols[i % 2]
    with col:
        qr_b64 = pil_to_base64(QRGenerator.generate(p['url']))
        
        # Watermark logic - Use local image if available
        watermark_html = f'<div class="bg-icon-watermark">{p["icon"]}</div>'
        if "local_icon" in p and os.path.exists(p["local_icon"]):
            with open(p["local_icon"], "rb") as img_file:
                icon_b64 = base64.b64encode(img_file.read()).decode()
            watermark_html = f'<img src="data:image/png;base64,{icon_b64}" class="bg-image-watermark">'

        # Status Badge logic
        is_local = p.get("is_local", False)
        status_html = ""
        btn_text = "LAUNCH / 立即启动 / เริ่มต้น"
        btn_link = p['url']
        btn_style = f"background-color: {p['color']};"
        
        if is_local:
            status_html = '<div style="background: #e94560; color: white; padding: 2px 10px; border-radius: 20px; font-size: 0.7em; font-weight: 700; position: absolute; top: 20px; right: 20px; z-index: 10;">LOCAL ONLY / 私有运行</div>'
            btn_text = "CONTACT TO DEPLOY / 联系部署 / ติดต่อเรา"
            btn_link = "#contact-footer"
            btn_style = "background-color: #555; cursor: default;"

        cat_title = cat_labels.get(p.get("cat", ""), ("", 0))[0]
        cat_badge = f'<div class="card-cat-badge">{cat_title}</div>' if cat_title else ""

        html_content = (
            f'<div class="html-card" style="background: rgba(255,255,255,0.82);">{watermark_html}{status_html}'
            f'<div class="card-header">'
            f'<div class="qr-container"><img src="data:image/png;base64,{qr_b64}" class="qr-img"></div>'
            f'<div class="info-container">'
            f'<div style="font-size: 1.8em; margin-bottom: 2px;">{p["icon"]}</div>'
            f'<div style="color:{p["color"]}; font-weight:900; font-size:1.4em; line-height:1.2;">{p["t_en"]}</div>'
            f'<div style="color:#222; font-weight:700; font-size:1.1em; line-height:1.3;">{p["t_cn"]}</div>'
            f'<div style="color:#666; font-weight:400; font-size:0.9em;">{p["t_th"]}</div>'
            f'{cat_badge}'
            f'</div></div>'
            f'<a href="{btn_link}" target="_blank" class="launch-btn" style="{btn_style}">'
            f'{btn_text}</a>'
            f'<div class="desc-box" style="border-left-color: {p["color"]};">'
            f'<b>{p["desc_en"]}</b><br>'
            f'<span style="font-size:0.95em; opacity:0.9;">{p["desc_cn"]}</span><br>'
            f'<span style="font-size:0.9em; opacity:0.8;">{p["desc_th"]}</span>'
            f'</div></div>'
        )
        st.markdown(html_content, unsafe_allow_html=True)

st.divider()

# --- SPONSORSHIP SECTION ---
st.markdown("""
<div style="text-align: center; margin-bottom: 30px; padding: 20px;">
    <h1 class="section-header">☕ BUY ME A COFFEE</h1>
    <p class="section-subheader" style="max-width: 600px; margin: 0 auto; line-height: 1.8;">
        <b>All projects here are open-source and free.</b> If they've helped you, consider buying me a coffee!<br>
        <b>本站所有工具均为开源免费。</b>如果对您有帮助，请赞赏一杯咖啡，支持我的创作！<br>
        <b>โปรเจกต์ทั้งหมดเป็น Open-Source ฟรี</b> หากชอบใจ ช่วยสนับสนุนผมสักแก้วกาแฟได้เลยครับ!
    </p>
</div>
""", unsafe_allow_html=True)

s1, s2 = st.columns(2)
with s1:
    st.markdown("<div style='text-align: center; font-weight: bold; color: #ffffff; margin-bottom: 15px;'>Alipay (支付宝)</div>", unsafe_allow_html=True)
    if os.path.exists("qr_alipay.jpg"):
        st.image("qr_alipay.jpg", width=200, use_container_width=False)
    else:
        st.image("https://via.placeholder.com/200?text=Alipay", width=200)

with s2:
    st.markdown("<div style='text-align: center; font-weight: bold; color: #ffffff; margin-bottom: 15px;'>PromptPay (Thailand)</div>", unsafe_allow_html=True)
    if os.path.exists("qr_promptpay.jpg"):
        st.image("qr_promptpay.jpg", width=200, use_container_width=False)
    else:
        st.image("https://via.placeholder.com/200?text=PromptPay", width=200)

# --- CONTACT FOOTER ---
st.markdown('<div id="contact-footer"></div>', unsafe_allow_html=True)
st.markdown("""
<div class="contact-card">
    <div style="text-align: center; line-height: 1.5;">
        <h2 class="contact-title">READY TO CONNECT?</h2>
        <p class="contact-subtitle">联系方式 / ติดต่อเรา</p>
    </div>
</div>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns([1.2, 1.2, 1])

with c1:
    st.markdown("<div class='contact-label'>💬 WeChat</div>", unsafe_allow_html=True)
    if os.path.exists("WeChat.jpg"):
        st.image("WeChat.jpg", width=180, use_container_width=False)
    else:
        st.markdown("<div style='text-align: center; color:#fff; font-size:0.9em;'>ID: kelvinbo</div>", unsafe_allow_html=True)

with c2:
    st.markdown("<div class='contact-label'>💚 Line</div>", unsafe_allow_html=True)
    if os.path.exists("Line.jpg"):
        st.image("Line.jpg", width=180, use_container_width=False)
    else:
        st.markdown("<div style='text-align: center; color:#fff; font-size:0.9em;'>ID: kelvinbo</div>", unsafe_allow_html=True)

with c3:
    st.markdown("<div class='contact-label'>📧 Email</div>", unsafe_allow_html=True)
    st.markdown(
        "<div style='text-align: center; margin-top: 20px; line-height: 1.7;'>"
        "<div style='font-size: 0.8em; color: rgba(255,255,255,0.65);'>Technical Support / 技术支持 / ฝ่ายเทคนิค</div>"
        "<a href='mailto:support@bolab.online' class='email-link'>support@bolab.online</a><br>"
        "<div style='font-size: 0.8em; color: rgba(255,255,255,0.65); margin-top: 8px;'>Business Inquiries / 商务合作 / ติดต่องาน</div>"
        "<a href='mailto:business@bolab.online' class='email-link'>business@bolab.online</a>"
        "</div>",
        unsafe_allow_html=True
    )

st.markdown("""
<br><br>
<div style="text-align: center; color: rgba(255,255,255,0.5); font-size: 0.8em; font-weight: 400; letter-spacing: 1px;">
    DESIGNED WITH AI BY BO LAB © 2025<br>
    MAY YOUR DREAMS COME TRUE.
</div>
""", unsafe_allow_html=True)
