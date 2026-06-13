import streamlit as st

# Sayfa Ayarları
st.set_page_config(page_title="Akıllı Trafik Karar Destek Sistemi", page_icon="🚦", layout="wide")

# Dashboard Ana Başlıkları
st.title("🚦 Akıllı Kavşak Trafik İzleme ve Karar Destek Sistemi")
st.markdown("**Bursa Stadyum Kavşağı — YOLO11 Yapay Zeka Destekli Operasyon Merkezi**")
st.markdown("---")

# Sekmeli Yapı
tab1, tab2 = st.tabs(["☀️ Gündüz Operasyonu", "🌙 Gece Operasyonu"])

# ==================== ☀️ GÜNDÜZ SEKMESİ ====================
with tab1:
    col1, col2, col3, col4 = st.columns(4)
    with col1: st.metric(label="Kavşak Doluluk Oranı", value="%92", delta="Kritik Kapasite", delta_color="inverse")
    with col2: st.metric(label="Anlık Trafik Durumu", value="YOĞUN", delta="🔴 Kilitlenme Riski", delta_color="inverse")
    with col3: st.metric(label="Model Latency", value="195.9 ms", delta="Donanım İşlem Hızı")
    with col4: st.metric(label="Sistem Sağlığı", value="%98.4", delta="Aktif")

    st.markdown("---")
    v_col, l_col = st.columns([2, 1]) 
    
    with v_col:
        st.markdown("### 📽️ Yapay Zeka Analiz Akışı")
        st.video("https://youtu.be/oBp1qUJP1d8") # YouTube linki
        st.success("✅ Gündüz analiz verisi başarıyla yüklendi.")

    with l_col:
        st.markdown("### 📜 Operasyon Logları")
        st.code("[08:12:01] 🟢 Sistem Başlatıldı.\n[08:12:05] ⚙️ YOLO11n Aktif.\n[08:15:22] 🔴 UYARI: Kavşak yoğunluğu %92.\n[08:16:10] 🚗 Durum: YOĞUN.\n[08:18:40] 🛡️ Tahliye izleniyor.\n[08:20:00] 🟢 Veri Kaydı Tamam.", language="bash")

# ==================== 🌙 GECE SEKMESİ ====================
with tab2:
    col1_g, col2_g, col3_g, col4_g = st.columns(4)
    with col1_g: st.metric(label="Kavşak Doluluk Oranı", value="%46", delta="Orta Seviye Akış")
    with col2_g: st.metric(label="Anlık Trafik Durumu", value="YOĞUN", delta="🟡 Hareketli Akış")
    with col3_g: st.metric(label="Model Latency", value="72.1 ms", delta="Donanım İşlem Hızı")
    with col4_g: st.metric(label="Analiz Durumu", value="BAŞARILI", delta="Aktif")

    st.markdown("---")
    v_col_g, l_col_g = st.columns([2, 1])

    with v_col_g:
        st.markdown("### 📽️ Gece Görüşü Analiz Akışı")
        st.video("https://youtu.be/i4pwIpgeKjQ") # YouTube linki
        st.success("✅ Gece analiz verisi başarıyla yüklendi.")

    with l_col_g:
        st.markdown("### 📜 Operasyon Logları")
        st.code("[22:05:10] 🌙 Gece Modu Aktif.\n[22:05:15] ⚙️ Düşük Işık Analizi.\n[22:08:22] 🟡 Yoğunluk %46.\n[22:12:45] 🟡 Far tespiti aktif.\n[22:15:00] 🛡️ Sistem Stabil.\n[22:18:22] 🟢 Veri senkronize edildi.", language="bash")

# Yan Menü
st.sidebar.info("**Bulut Bilişim Projesi**\n\n**Model:** YOLOv11 (Nano)\n**Analiz:** Nesne Tespiti")
st.sidebar.success("💻 Sistem Durumu: ÇEVRİMİÇİ")