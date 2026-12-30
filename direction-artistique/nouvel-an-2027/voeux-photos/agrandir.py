# agrandissement x2 fidèle (Swin2SR « lightweight », entraîné sur l'erreur pixel : pas de traits inventés), par tuiles
import cv2,numpy as np,time,sys,onnxruntime as o
f,out,test=sys.argv[1],sys.argv[2],False
so=o.SessionOptions();so.enable_cpu_mem_arena=False
n=o.InferenceSession('sw.onnx',so);I=n.get_inputs()[0].name
im=cv2.imread(f); im=cv2.fastNlMeansDenoisingColored(im,None,2,3,5,15)
im=im[:int(sys.argv[3])] if len(sys.argv)>3 else im
H,W=im.shape[:2]; T,P=224,16; R=np.zeros((2*H,2*W,3),'uint8'); t=time.time()
p=cv2.copyMakeBorder(im,P,P+T,P,P+T,cv2.BORDER_REFLECT)
for y in range(0,H,T):
    for x in range(0,W,T):
        a=p[y:y+T+2*P,x:x+T+2*P,::-1].astype('float32').transpose(2,0,1)[None]/255
        r=n.run(None,{I:a})[0][0].transpose(1,2,0)[2*P:2*P+2*T,2*P:2*P+2*T,::-1]
        r=(np.clip(r,0,1)*255+.5).astype('uint8')
        h,w=min(2*T,2*H-2*y),min(2*T,2*W-2*x); R[2*y:2*y+h,2*x:2*x+w]=r[:h,:w]
        if test: print(r.shape,time.time()-t,'s par tuile, total',(H//T+1)*(W//T+1)); sys.exit()
cv2.imwrite(out,R); print(out,time.time()-t)
