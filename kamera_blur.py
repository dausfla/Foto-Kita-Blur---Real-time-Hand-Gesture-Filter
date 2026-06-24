import cv2
from cvzone.HandTrackingModule import HandDetector

# 1. Inisialisasi Kamera
cap = cv2.VideoCapture(0)

# 2. Inisialisasi Detektor Tangan
detector = HandDetector(maxHands=1, detectionCon=0.8)

print("Program berjalan... Tekan 'q' untuk keluar.")

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("Gagal mengakses kamera.")
        break

    frame = cv2.flip(frame, 1)

    # Deteksi tangan
    hands, frame = detector.findHands(frame)

    is_blur_condition = False
    total_fingers = 0

    if hands:
        hand1 = hands[0]
        # fingers akan mengembalikan list berisi 5 elemen [Jempol, Telunjuk, Tengah, Manis, Kelingking]
        # Nilai 1 berarti berdiri, 0 berarti ditekuk
        fingers = detector.fingersUp(hand1)
        
        total_fingers = fingers.count(1)

        # LOGIKA PERBAIKAN:
        # Kita cek spesifik: Telunjuk (fingers[1]) HARUS BERDIRI (== 1)
        # DAN Jari Tengah (fingers[2]) HARUS BERDIRI (== 1)
        # DAN Jari Manis (fingers[3]) HARUS DITEKUK (== 0)
        # DAN Jari Kelingking (fingers[4]) HARUS DITEKUK (== 0)
        # Kita abaikan Jempol (fingers[0]) agar mau jempolnya kebuka atau ketutup, kamera tetap blur!
        if fingers[1] == 1 and fingers[2] == 1 and fingers[3] == 0 and fingers[4] == 0:
            is_blur_condition = True

    # 3. Efek Blur & Teks Info
    cv2.putText(frame, f"Jari Aktif: {total_fingers}", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    if is_blur_condition:

        frame = cv2.GaussianBlur(frame, (51, 51), 0)
        cv2.putText(frame, "FOTO KITA : BLUR", (20, 90), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    else:
        cv2.putText(frame, "FOTO KITA : BLUR", (20, 90), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)


    cv2.imshow("Projek Deteksi 2 Jari (cvzone)", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()