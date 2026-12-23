import cv2, numpy as np, sys, json
def detect(path, min_area_frac=0.006):
    img = cv2.imread(path); h, w = img.shape[:2]
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # "content" pixels: not near-white and not pale panel colour
    light = (hsv[...,2] > 215) & (hsv[...,1] < 70)
    mask = (~light).astype(np.uint8)*255
    # remove thin text strokes: open then close
    k = cv2.getStructuringElement(cv2.MORPH_RECT,(5,5))
    m = cv2.morphologyEx(mask, cv2.MORPH_OPEN, k)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_RECT,(9,9)))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m)
    boxes=[]
    for i in range(1,n):
        x,y,bw,bh,a = stats[i]
        if bw*bh < min_area_frac*w*h: continue
        if y < 0.07*h: continue  # header band
        fill = a/(bw*bh)
        if fill < 0.55: continue
        if bw > 0.9*w: continue
        # photo-ish: texture variance
        roi = gray[y:y+bh, x:x+bw]
        if roi.std() < 18: continue
        boxes.append([int(x),int(y),int(bw),int(bh)])
    boxes.sort(key=lambda b:(b[1]//40, -b[0]))
    return boxes, (w,h)
if __name__=='__main__':
    p=sys.argv[1]; out=sys.argv[2]
    boxes,_=detect(p)
    img=cv2.imread(p)
    for i,(x,y,bw,bh) in enumerate(boxes):
        cv2.rectangle(img,(x,y),(x+bw,y+bh),(0,0,255),3)
        cv2.putText(img,str(i),(x+5,y+30),cv2.FONT_HERSHEY_SIMPLEX,1.1,(0,0,255),3)
    cv2.imwrite(out,img); print(json.dumps(boxes))
