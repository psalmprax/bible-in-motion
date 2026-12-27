import cv2,numpy as np
def bleed(c,a,n=10):
    """carry edge colours outward so small sizes never pick up black"""
    c=c.astype(np.float32);w=(a>40).astype(np.float32);C=c*w[...,None];o=C.copy();W=w.copy()
    H_,W_=a.shape
    for s in(1,2,4,8,16,32,64):
        h2,w2=max(2,H_//s),max(2,W_//s);b=cv2.resize(C,(w2,h2),interpolation=cv2.INTER_AREA);k=cv2.resize(w,(w2,h2),interpolation=cv2.INTER_AREA);b=cv2.GaussianBlur(b,(0,0),1.);k=cv2.GaussianBlur(k,(0,0),1.);b=cv2.resize(b,(W_,H_),interpolation=cv2.INTER_LINEAR);k=cv2.resize(k,(W_,H_),interpolation=cv2.INTER_LINEAR);m=(W<.5)&(k>4e-3);o[m]=b[m]/k[m][:,None];W[m]=1
    return np.clip(o,0,255).astype(np.uint8)
