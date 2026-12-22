import cv2, os, time
import numpy as np

PROTO = "models/MobileNetSSD_deploy.prototxt"
MODEL = "models/MobileNetSSD_deploy.caffemodel"
CLASSES = ["background","aeroplane","bicycle","bird","boat","bottle","bus","car",
           "cat","chair","cow","diningtable","dog","horse","motorbike","person",
           "pottedplant","sheep","sofa","train","tvmonitor"]

img = cv2.imread("./img/cross.jpg")
if max(img.shape[:2]) > 640:                        # 大图先缩，单核提速
    s = 640 / max(img.shape[:2])
    img = cv2.resize(img, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)

net = cv2.dnn.readNetFromCaffe(PROTO, MODEL)
net.setPreferableBackend(cv2.dnn.DNN_BACKEND_OPENCV)
net.setPreferableTarget(cv2.dnn.DNN_TARGET_CPU)

h, w = img.shape[:2]
blob = cv2.dnn.blobFromImage(img, 0.007843, (300, 300), 127.5)   # 固定参数，别改
net.setInput(blob)

t0 = time.time()              # ← ② 计时开始
det = net.forward()
dt = (time.time() - t0) * 1000

print(f"输入 {w}x{h} | 推理 {dt:.0f} ms | 检测框 {det.shape[2]} 个")
print("-" * 56)

n = 0
#det = net.forward()

for i in range(det.shape[2]):
    conf = float(det[0, 0, i, 2])
    if conf < 0.4:
        continue
    idx = int(det[0, 0, i, 1])
    x1, y1, x2, y2 = (det[0, 0, i, 3:7] * np.array([w, h, w, h])).astype(int)
    n += 1
    print(f"{n:2d}. {CLASSES[idx]:12s} conf={conf:.3f}  "
          f"box=({x1:4d},{y1:4d},{x2:4d},{y2:4d})  "
          f"size={x2-x1}x{y2-y1}")        # ← ③ 打印每个结果
    cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
    cv2.putText(img, f"{CLASSES[idx]} {conf:.2f}", (x1, max(y1 - 6, 14)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

print("-" * 56)
print(f"有效目标 {n} 个 | 总耗时 {dt:.0f} ms | {1000/dt:.2f} FPS")

cv2.namedWindow("Object Detection", cv2.WINDOW_NORMAL)   # ← 可鼠标缩放
cv2.resizeWindow("Object Detection", 960, 540)
cv2.imshow("Object Detection", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
