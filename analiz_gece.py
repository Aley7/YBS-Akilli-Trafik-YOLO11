import cv2
from ultralytics import YOLO
import supervision as sv
import os
import time

print("🌙 GECE MODU: Profesyonel Dashboard Sürümü Başlatılıyor...")

model_name = "yolo11n.pt" 
model = YOLO(model_name)

# Yeni taze link eklendi
video_url = "https://canliyayin.bursa.bel.tr/cdnlive/stadyum_700.stream/chunklist_w1463631347.m3u8?t=9ixqLYu3Vdui_uIzcyVR1g&e=1784977073"

box_annotator = sv.BoxAnnotator(thickness=2)
label_annotator = sv.LabelAnnotator(text_thickness=2, text_scale=0.5)

cap = cv2.VideoCapture(video_url, cv2.CAP_FFMPEG)
cap.set(cv2.CAP_PROP_BUFFERSIZE, 2) 

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

frames_list = []

save_folder = "C:/YBS_Proje"
os.makedirs(save_folder, exist_ok=True)
# Çıktı dosyasının adı Gece olarak değiştirildi
output_video_path = f"{save_folder}/Video_yolo11_Gece.avi" 

start_time = time.time()

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        print("⚠️ Yayın koptu. Kaydedilen kısım işleniyor...")
        break
        
    result = model(frame, classes=[2, 3, 5, 7], conf=0.25, imgsz=800, verbose=False)[0]
    
    detections = sv.Detections.from_ultralytics(result)
    labels = [
        f"{model.names[class_id]} {confidence:0.2f}"
        for class_id, confidence in zip(detections.class_id, detections.confidence)
    ]
    
    annotated_frame = box_annotator.annotate(scene=frame.copy(), detections=detections)
    annotated_frame = label_annotator.annotate(scene=annotated_frame, detections=detections, labels=labels)
    
    arac_sayisi = len(detections)
    if arac_sayisi < 20:
        trafik_durumu = "Durum: AKICI"
        renk = (0, 255, 0)
    elif arac_sayisi < 40:
        trafik_durumu = "Durum: YOGUN"
        renk = (0, 165, 255)
    else:
        trafik_durumu = "Durum: KILIT"
        renk = (0, 0, 255)
        
    latency_ms = result.speed['inference']
        
    # Sadece profesyonel metrikler bırakıldı, GUNDUZ yazısı GECE olarak değiştirildi.
    cv2.putText(annotated_frame, f"Model: YOLO11 (GECE)", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
    cv2.putText(annotated_frame, f"Latency: {latency_ms:.1f} ms", (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
    cv2.putText(annotated_frame, f"Arac Sayisi: {arac_sayisi}", (20, 120), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    cv2.putText(annotated_frame, trafik_durumu, (20, 160), cv2.FONT_HERSHEY_SIMPLEX, 0.8, renk, 2)
    
    frames_list.append(annotated_frame)
    # Pencere başlığı güncellendi
    cv2.imshow("Stadyum Kavsagi - Gece Analizi", annotated_frame)
    
    # Ekranda süre yazmıyor, sen içinden 30'a kadar sayıp 'q' tuşuna basacaksın.
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

# GERÇEK HIZ HESAPLAMA VE VİDEO OLUŞTURMA
total_time = time.time() - start_time
if len(frames_list) > 0 and total_time > 0:
    gercek_fps = len(frames_list) / total_time
    print(f"⚙️ Analiz bitti. Hız hesaplandı: {gercek_fps:.2f} FPS")
    print("🎬 Video tam 1x hızında, tertemiz bir şekilde oluşturuluyor...")
    
    fourcc = cv2.VideoWriter_fourcc(*'XVID') 
    out = cv2.VideoWriter(output_video_path, fourcc, gercek_fps, (width, height))
    for f in frames_list:
        out.write(f)
    out.release()
    print(f"🎉 BAŞARILI! Tam {int(total_time)} saniyelik, profesyonel dashboard videosu hazır.")