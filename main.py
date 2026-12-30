import argparse,time
import cv2, mediapipe as mp, pyautogui as mouse
from gestures import classify,target,swipe_direction

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--camera',type=int,default=0); parser.add_argument('--preview',action='store_true'); args=parser.parse_args()
    mouse.FAILSAFE=True; mouse.PAUSE=.01
    cap=cv2.VideoCapture(args.camera)
    if not cap.isOpened(): raise RuntimeError('Camera unavailable. Check permissions or try --camera 1.')
    active=False; held=False; candidate='idle'; stable='idle'; since=time.monotonic(); last_scroll=None; cursor=None; swipe_start=None; swipe_fired=False; last_swipe=-10; swipe_label=""
    w,h=mouse.size()
    try:
        with mp.solutions.hands.Hands(max_num_hands=1,min_detection_confidence=.7,min_tracking_confidence=.7) as hands:
            while True:
                ok,frame=cap.read()
                if not ok: break
                frame=cv2.flip(frame,1); result=hands.process(cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)); now=time.monotonic(); gesture='idle'; p=None
                if result.multi_hand_landmarks:
                    hand=result.multi_hand_landmarks[0]; mp.solutions.drawing_utils.draw_landmarks(frame,hand,mp.solutions.hands.HAND_CONNECTIONS)
                    p=[(v.x,v.y) for v in hand.landmark]; gesture=classify(p)
                if gesture!=candidate: candidate=gesture; since=now
                if gesture!='swipe' or not active:
                    swipe_start=None; swipe_fired=False
                if p is None or gesture=='idle' or not active:
                    if held: mouse.mouseUp(); held=False
                    stable='idle'; cursor=None; last_scroll=None
                elif now-since>=.12:
                    previous=stable; stable=gesture
                    if stable!='left' and held: mouse.mouseUp(); held=False
                    if stable in ('move','left'):
                        if cursor is None: cursor=mouse.position()
                        tx,ty=target(p,w,h); cursor=(cursor[0]+.25*(tx-cursor[0]),cursor[1]+.25*(ty-cursor[1]))
                        # Freeze the pointer briefly on initial pinch to avoid click displacement.
                        if not args.preview and (stable=='move' or held): mouse.moveTo(*map(int,cursor))
                        if stable=='left' and not held and not args.preview: mouse.mouseDown(); held=True
                    if stable=='right' and previous!='right' and not args.preview: mouse.click(button='right')
                    if stable=='swipe':
                        point=p[9]
                        if swipe_start is None: swipe_start=point
                        direction=swipe_direction(swipe_start,point)
                        if direction and not swipe_fired and now-last_swipe>=.8:
                            swipe_fired=True; last_swipe=now; swipe_label=direction
                            if not args.preview:
                                keys={'left':('ctrl','shift','tab'),'right':('ctrl','tab'),'up':('alt','tab'),'down':('alt','shift','tab')}
                                mouse.hotkey(*keys[direction])
                    if stable=='scroll':
                        y=(p[8][1]+p[12][1])/2
                        if last_scroll is None: last_scroll=y
                        delta=int((last_scroll-y)*35)
                        if delta:
                            if not args.preview: mouse.scroll(max(-4,min(4,delta)))
                            last_scroll=y
                    else: last_scroll=None
                cv2.putText(frame,('ACTIVE' if active else 'PAUSED')+' | '+gesture+(' | PREVIEW' if args.preview else ''),(10,30),cv2.FONT_HERSHEY_SIMPLEX,.7,(0,255,0),2)
                cv2.putText(frame,'M: toggle  Q: quit',(10,60),cv2.FONT_HERSHEY_SIMPLEX,.6,(255,255,255),2)
                cv2.putText(frame,'Last swipe: '+swipe_label,(10,90),cv2.FONT_HERSHEY_SIMPLEX,.6,(255,255,255),2)
                cv2.imshow('Gesture V0',frame); key=cv2.waitKey(1)&255
                if key==ord('q'): break
                if key==ord('m'):
                    active=not active; stable='idle'; candidate='idle'; cursor=None; last_scroll=None
                    if held: mouse.mouseUp(); held=False
    finally:
        if held:
            mouse.FAILSAFE=False; mouse.mouseUp()
        cap.release(); cv2.destroyAllWindows()
if __name__=='__main__': main()
